#!/usr/bin/env python3
"""
Train a tiny, randomly initialised causal transformer (next-token prediction)
on fineweb_corpus.txt for ~60 seconds on CPU, using GPT-4o's o200k_base tokenizer.

- Validates fineweb_tokens.txt against the corpus (regenerates if needed).
- Remaps the observed o200k IDs to a compact internal vocabulary and maps them
  back to o200k IDs for decoding.
- Prints live lines:  step | loss | elapsed | tokens/second
- Generates (streamed) text from the same prompt + seed before training,
  every N updates, and at the end.
- Saves: console log, CSV training log, loss plot, samples, checkpoint.

Usage:
    python train.py
"""
import argparse
import codecs
import csv
import json
import math
import random
import sys
import time
from datetime import datetime
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

from prepare_data import ENCODING_NAME, get_encoding, validate_and_load


# --------------------------------------------------------------------------- model
class Block(nn.Module):
    def __init__(self, d_model, n_head, dropout):
        super().__init__()
        assert d_model % n_head == 0
        self.n_head = n_head
        self.dropout = dropout
        self.ln1 = nn.LayerNorm(d_model)
        self.qkv = nn.Linear(d_model, 3 * d_model)
        self.proj = nn.Linear(d_model, d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.mlp = nn.Sequential(
            nn.Linear(d_model, 4 * d_model),
            nn.GELU(),
            nn.Linear(4 * d_model, d_model),
        )
        self.drop = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape
        q, k, v = self.qkv(self.ln1(x)).split(C, dim=2)
        hs = C // self.n_head
        q = q.view(B, T, self.n_head, hs).transpose(1, 2)
        k = k.view(B, T, self.n_head, hs).transpose(1, 2)
        v = v.view(B, T, self.n_head, hs).transpose(1, 2)
        y = F.scaled_dot_product_attention(
            q, k, v, dropout_p=self.dropout if self.training else 0.0, is_causal=True
        )
        y = y.transpose(1, 2).contiguous().view(B, T, C)
        x = x + self.drop(self.proj(y))
        x = x + self.drop(self.mlp(self.ln2(x)))
        return x


class TinyGPT(nn.Module):
    def __init__(self, vocab_size, seq_len, d_model, n_layer, n_head, dropout):
        super().__init__()
        self.seq_len = seq_len
        self.tok_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Embedding(seq_len, d_model)
        self.drop = nn.Dropout(dropout)
        self.blocks = nn.ModuleList([Block(d_model, n_head, dropout) for _ in range(n_layer)])
        self.ln_f = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, vocab_size, bias=False)
        self.head.weight = self.tok_emb.weight  # weight tying
        self.apply(self._init)

    @staticmethod
    def _init(m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def forward(self, idx, targets=None):
        B, T = idx.shape
        pos = torch.arange(T, device=idx.device)
        x = self.drop(self.tok_emb(idx) + self.pos_emb(pos))
        for blk in self.blocks:
            x = blk(x)
        logits = self.head(self.ln_f(x))
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss


# --------------------------------------------------------------------------- generation
@torch.no_grad()
def generate_stream(model, prompt_internal, itos, enc, max_new_tokens, temperature, top_k, seed, out):
    """Sample tokens one at a time, writing decoded text to `out` as they appear.
    Returns the list of generated o200k_base token IDs."""
    was_training = model.training
    model.eval()
    g = torch.Generator().manual_seed(seed)
    idx = torch.tensor([prompt_internal], dtype=torch.long)
    utf8 = codecs.getincrementaldecoder("utf-8")(errors="replace")
    new_ids = []
    for _ in range(max_new_tokens):
        logits, _ = model(idx[:, -model.seq_len:])
        logits = logits[:, -1, :]
        if temperature <= 0:
            nxt = torch.argmax(logits, dim=-1, keepdim=True)
        else:
            logits = logits / temperature
            if top_k and top_k > 0:
                v, _ = torch.topk(logits, min(top_k, logits.size(-1)))
                logits[logits < v[:, [-1]]] = float("-inf")
            probs = F.softmax(logits, dim=-1)
            nxt = torch.multinomial(probs, num_samples=1, generator=g)
        idx = torch.cat([idx, nxt], dim=1)
        o200k_id = itos[nxt.item()]  # map compact ID back to o200k_base ID
        new_ids.append(o200k_id)
        out.write(utf8.decode(enc.decode_single_token_bytes(o200k_id)))
        out.flush()
    out.write(utf8.decode(b"", final=True))
    out.flush()
    model.train(was_training)
    return new_ids


# --------------------------------------------------------------------------- helpers
class Tee:
    """Write to the console and a log file at the same time."""

    def __init__(self, *streams):
        self.streams = streams

    def write(self, s):
        for st in self.streams:
            st.write(s)
        return len(s)

    def flush(self):
        for st in self.streams:
            st.flush()


@torch.no_grad()
def eval_loss(model, data, seq_len, batch_size):
    """Mean next-token loss over non-overlapping windows of `data` (None if too short)."""
    n = (len(data) - 1) // seq_len
    if n == 0:
        return None
    xs = data[: n * seq_len].view(n, seq_len)
    ys = data[1: n * seq_len + 1].view(n, seq_len)
    was_training = model.training
    model.eval()
    total, count = 0.0, 0
    for i in range(0, n, batch_size):
        _, l = model(xs[i:i + batch_size], ys[i:i + batch_size])
        k = xs[i:i + batch_size].numel()
        total += l.item() * k
        count += k
    model.train(was_training)
    return total / count


def parse_args():
    p = argparse.ArgumentParser(description="Tiny causal transformer, ~60 s CPU training on o200k_base tokens")
    p.add_argument("--corpus", default="fineweb_corpus.txt")
    p.add_argument("--tokens", default="fineweb_tokens.txt")
    p.add_argument("--out-dir", default="runs")
    p.add_argument("--time-budget", type=float, default=60.0, help="seconds of training compute")
    # model
    p.add_argument("--seq-len", type=int, default=64)
    p.add_argument("--d-model", type=int, default=128)
    p.add_argument("--n-layer", type=int, default=2)
    p.add_argument("--n-head", type=int, default=4)
    p.add_argument("--dropout", type=float, default=0.1)
    # optimisation
    p.add_argument("--batch-size", type=int, default=16)
    p.add_argument("--lr", type=float, default=3e-3)
    p.add_argument("--weight-decay", type=float, default=0.01)
    p.add_argument("--warmup", type=int, default=20)
    p.add_argument("--val-frac", type=float, default=0.1)
    p.add_argument("--seed", type=int, default=42, help="seed for init and batch sampling")
    p.add_argument("--threads", type=int, default=0, help="torch CPU threads (0 = torch default)")
    # logging / generation
    p.add_argument("--log-every", type=int, default=5)
    p.add_argument("--gen-every", type=int, default=20)
    p.add_argument("--prompt", default="The company is")
    p.add_argument("--gen-seed", type=int, default=1234)
    p.add_argument("--max-new-tokens", type=int, default=40)
    p.add_argument("--temperature", type=float, default=0.8)
    p.add_argument("--top-k", type=int, default=40)
    return p.parse_args()


# --------------------------------------------------------------------------- main
def main():
    args = parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    run_dir = Path(args.out_dir) / datetime.now().strftime("run_%Y%m%d_%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    console_log = open(run_dir / "console.log", "w", encoding="utf-8")
    sys.stdout = Tee(sys.stdout, console_log)

    random.seed(args.seed)
    torch.manual_seed(args.seed)
    if args.threads > 0:
        torch.set_num_threads(args.threads)
    print(f"[run] output dir: {run_dir}")
    print(f"[run] torch {torch.__version__}, CPU threads: {torch.get_num_threads()}")

    # ---- data: validate / regenerate o200k_base token IDs
    enc = get_encoding()
    tokens, data_report = validate_and_load(
        args.corpus, args.tokens, enc=enc,
        regenerated_path=run_dir / "fineweb_tokens_o200k_regenerated.txt",
    )

    # ---- compact vocabulary (corpus tokens + prompt tokens)
    prompt_ids = enc.encode_ordinary(args.prompt)
    missing = sorted(set(prompt_ids) - set(tokens))
    if missing:
        print(f"[vocab] WARNING: prompt token IDs {missing} never occur in the corpus; "
              f"they get untrained embeddings.")
    itos = sorted(set(tokens) | set(prompt_ids))  # compact id -> o200k id
    stoi = {t: i for i, t in enumerate(itos)}      # o200k id -> compact id
    print(f"[vocab] o200k_base size: {enc.n_vocab:,} -> compact vocab: {len(itos):,}")

    data = torch.tensor([stoi[t] for t in tokens], dtype=torch.long)
    n_val = int(len(data) * args.val_frac)
    train_data = data[: len(data) - n_val]
    val_data = data[len(data) - n_val:]
    if len(train_data) <= args.seq_len + 1:
        raise SystemExit(f"Training split ({len(train_data)} tokens) is too short for seq_len={args.seq_len}.")
    print(f"[data] train tokens: {len(train_data):,} | val tokens: {len(val_data):,}")

    # ---- model
    cfg = dict(vocab_size=len(itos), seq_len=args.seq_len, d_model=args.d_model,
               n_layer=args.n_layer, n_head=args.n_head, dropout=args.dropout)
    model = TinyGPT(**cfg)
    n_params = sum(p.numel() for p in model.parameters())
    print(f"[model] {n_params:,} parameters | {cfg}")

    decay = [p for n, p in model.named_parameters() if p.dim() >= 2]
    no_decay = [p for n, p in model.named_parameters() if p.dim() < 2]
    opt = torch.optim.AdamW(
        [{"params": decay, "weight_decay": args.weight_decay},
         {"params": no_decay, "weight_decay": 0.0}],
        lr=args.lr, betas=(0.9, 0.95),
    )
    batch_gen = torch.Generator().manual_seed(args.seed)

    def get_batch():
        ix = torch.randint(len(train_data) - args.seq_len - 1, (args.batch_size,), generator=batch_gen)
        x = torch.stack([train_data[i: i + args.seq_len] for i in ix])
        y = torch.stack([train_data[i + 1: i + 1 + args.seq_len] for i in ix])
        return x, y

    def lr_at(step, frac):
        warm = min(1.0, step / max(1, args.warmup))
        cosine = 0.1 + 0.9 * 0.5 * (1.0 + math.cos(math.pi * min(frac, 1.0)))
        return args.lr * warm * cosine

    prompt_internal = [stoi[t] for t in prompt_ids]
    samples = []

    def sample(label, step, train_time):
        print(f"\n--- sample [{label}] step {step} | prompt={args.prompt!r} | seed={args.gen_seed} ---")
        sys.stdout.write(args.prompt)
        sys.stdout.flush()
        new_ids = generate_stream(model, prompt_internal, itos, enc, args.max_new_tokens,
                                  args.temperature, args.top_k, args.gen_seed, sys.stdout)
        print("\n---")
        samples.append({
            "label": label, "step": step, "train_elapsed_s": round(train_time, 3),
            "prompt": args.prompt, "seed": args.gen_seed,
            "completion": enc.decode(new_ids), "completion_token_ids": new_ids,
        })

    # ---- before training
    val_before = eval_loss(model, val_data, args.seq_len, args.batch_size)
    print(f"[eval] val loss before training: {val_before if val_before is None else round(val_before, 4)} "
          f"(uniform baseline ln(V) = {math.log(len(itos)):.4f})")
    sample("before training", 0, 0.0)

    # ---- training loop (budget counts training compute only, not sampling)
    print(f"\n[train] training for ~{args.time_budget:.0f} s of compute "
          f"(batch {args.batch_size} x seq {args.seq_len} = {args.batch_size * args.seq_len} tokens/step)")
    print(f"{'step':>6} | {'loss':>8} | {'elapsed':>8} | {'tokens/s':>10}")
    rows = []
    step, train_time, tokens_seen = 0, 0.0, 0
    wall_start = time.perf_counter()
    model.train()
    while train_time < args.time_budget:
        t0 = time.perf_counter()
        lr = lr_at(step + 1, train_time / args.time_budget)
        for group in opt.param_groups:
            group["lr"] = lr
        x, y = get_batch()
        _, loss = model(x, y)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        loss_val = loss.item()
        dt = time.perf_counter() - t0

        step += 1
        train_time += dt
        tokens_seen += x.numel()
        tok_s = tokens_seen / train_time
        rows.append({"step": step, "loss": loss_val, "elapsed_s": train_time,
                     "wall_elapsed_s": time.perf_counter() - wall_start,
                     "tokens_per_s": tok_s, "lr": lr})
        if step == 1 or step % args.log_every == 0:
            print(f"{step:6d} | {loss_val:8.4f} | {train_time:7.1f}s | {tok_s:10.0f}")
        if step % args.gen_every == 0:
            sample(f"step {step}", step, train_time)

    wall_total = time.perf_counter() - wall_start
    print(f"{step:6d} | {rows[-1]['loss']:8.4f} | {train_time:7.1f}s | {rows[-1]['tokens_per_s']:10.0f}  (last step)")

    # ---- end
    val_after = eval_loss(model, val_data, args.seq_len, args.batch_size)
    print(f"\n[eval] val loss after training: {val_after if val_after is None else round(val_after, 4)}")
    sample("final", step, train_time)
    print(f"[train] {step} steps, {tokens_seen:,} tokens, {train_time:.1f} s training compute, "
          f"{wall_total:.1f} s wall-clock incl. sampling")

    # ---- save artifacts
    with open(run_dir / "train_log.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    with open(run_dir / "samples.jsonl", "w", encoding="utf-8") as f:
        for s in samples:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    with open(run_dir / "samples.txt", "w", encoding="utf-8") as f:
        for s in samples:
            f.write(f"=== [{s['label']}] step {s['step']} | train {s['train_elapsed_s']} s | "
                    f"seed {s['seed']} ===\n{s['prompt']}{s['completion']}\n\n")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    steps = [r["step"] for r in rows]
    losses = [r["loss"] for r in rows]
    ema, smoothed = None, []
    for l in losses:
        ema = l if ema is None else 0.95 * ema + 0.05 * l
        smoothed.append(ema)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(steps, losses, alpha=0.35, linewidth=1, label="train loss (per step)")
    ax.plot(steps, smoothed, linewidth=2, label="train loss (EMA 0.95)")
    if val_after is not None:
        ax.axhline(val_after, linestyle="--", linewidth=1, color="gray", label=f"final val loss {val_after:.3f}")
    ax.set_xlabel("step")
    ax.set_ylabel("cross-entropy loss (nats)")
    ax.set_title(f"TinyGPT on fineweb_corpus ({ENCODING_NAME}, {train_time:.0f} s CPU)")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(run_dir / "loss_plot.png", dpi=150)
    plt.close(fig)

    torch.save({
        "model_state": model.state_dict(),
        "config": cfg,
        "itos": itos,
        "encoding": ENCODING_NAME,
        "args": vars(args),
        "step": step,
        "final_train_loss": rows[-1]["loss"],
        "val_loss_before": val_before,
        "val_loss_after": val_after,
    }, run_dir / "checkpoint.pt")

    with open(run_dir / "run_summary.json", "w", encoding="utf-8") as f:
        json.dump({
            "args": vars(args), "model_config": cfg, "parameters": n_params,
            "data_validation": data_report, "steps": step, "tokens_seen": tokens_seen,
            "train_compute_s": train_time, "wall_clock_s": wall_total,
            "final_train_loss": rows[-1]["loss"], "val_loss_before": val_before, "val_loss_after": val_after,
        }, f, indent=2)

    print(f"\n[saved] {run_dir}/: console.log, train_log.csv, loss_plot.png, samples.txt, "
          f"samples.jsonl, checkpoint.pt, run_summary.json")
    sys.stdout.flush()
    sys.stdout = sys.__stdout__
    console_log.close()


if __name__ == "__main__":
    main()
