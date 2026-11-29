#!/usr/bin/env python3
"""
Load the trained TinyGPT checkpoint, complete "The sky is" 100 times,
and save the results to sky_completions.txt.

Usage (default: newest run in ./runs):
    python sky_completions.py
    python sky_completions.py --checkpoint runs/run_YYYYMMDD_HHMMSS/checkpoint.pt
"""
import argparse
import io
import sys
from collections import Counter
from pathlib import Path

import torch

from prepare_data import get_encoding
from train import TinyGPT, generate_stream


def newest_checkpoint(runs_dir="runs"):
    ckpts = sorted(Path(runs_dir).glob("run_*/checkpoint.pt"))
    if not ckpts:
        raise SystemExit(f"No checkpoint found under {runs_dir}/run_*/checkpoint.pt - run train.py first.")
    return ckpts[-1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--checkpoint", default=None, help="default: newest runs/run_*/checkpoint.pt")
    p.add_argument("--prompt", default="The sky is")
    p.add_argument("--n", type=int, default=100, help="number of completions")
    p.add_argument("--max-new-tokens", type=int, default=30)
    p.add_argument("--temperature", type=float, default=0.8)
    p.add_argument("--top-k", type=int, default=40)
    p.add_argument("--seed", type=int, default=1234, help="completion i uses seed + i")
    p.add_argument("--out", default="sky_completions.txt")
    args = p.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ckpt_path = Path(args.checkpoint) if args.checkpoint else newest_checkpoint()
    ckpt = torch.load(ckpt_path, map_location="cpu")
    model = TinyGPT(**ckpt["config"])
    model.load_state_dict(ckpt["model_state"])
    model.eval()
    print(f"[load] {ckpt_path} (step {ckpt.get('step')}, {sum(x.numel() for x in model.parameters()):,} params)")

    enc = get_encoding()
    itos = ckpt["itos"]                      # compact id -> o200k id
    stoi = {t: i for i, t in enumerate(itos)}  # o200k id -> compact id

    prompt_ids = enc.encode_ordinary(args.prompt)
    known = [t for t in prompt_ids if t in stoi]
    unknown = [t for t in prompt_ids if t not in stoi]
    note = ""
    if unknown:
        pieces = [repr(enc.decode([t])) for t in unknown]
        note = (f"NOTE: prompt token(s) {', '.join(pieces)} never appeared in the training corpus, "
                f"so the model has no embedding for them. The model is conditioned only on the known "
                f"tokens: {enc.decode(known)!r}.")
        print("[warn] " + note)
    if not known:
        raise SystemExit("None of the prompt tokens are in the model's vocabulary.")
    prompt_internal = [stoi[t] for t in known]

    completions = []
    for i in range(args.n):
        new_ids = generate_stream(model, prompt_internal, itos, enc, args.max_new_tokens,
                                  args.temperature, args.top_k, args.seed + i, io.StringIO())
        text = enc.decode(new_ids).replace("\n", " ")
        completions.append(text)
        print(f"{i + 1:3d}. {args.prompt}{text}")

    counts = Counter(completions)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(f"# checkpoint: {ckpt_path}\n")
        f.write(f"# prompt: {args.prompt!r} | n={args.n} | max_new_tokens={args.max_new_tokens} | "
                f"temperature={args.temperature} | top_k={args.top_k} | seeds {args.seed}..{args.seed + args.n - 1}\n")
        if note:
            f.write(f"# {note}\n")
        f.write(f"# unique completions: {len(counts)} of {args.n}\n\n")
        for i, text in enumerate(completions, 1):
            f.write(f"{i:3d}. {args.prompt}{text}\n")
    print(f"\n[saved] {args.out} ({len(counts)} unique completions out of {args.n})")


if __name__ == "__main__":
    main()
