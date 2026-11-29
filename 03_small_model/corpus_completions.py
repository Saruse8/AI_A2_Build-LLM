#!/usr/bin/env python3
"""
Pick a short sentence that appears exactly in fineweb_corpus.txt (preferring a
common sentence opening), use its first few words as the beginning, check that
every o200k_base token of that beginning exists in the trained model's saved
vocabulary (otherwise try the next sentence), then generate 100 completions and
save everything to corpus_completions.txt.

Usage (default: newest run in ./runs):
    python corpus_completions.py
    python corpus_completions.py --checkpoint runs/run_YYYYMMDD_HHMMSS/checkpoint.pt --words 3
"""
import argparse
import io
import re
import sys
from collections import Counter
from pathlib import Path

import torch

from prepare_data import get_encoding, read_corpus
from train import TinyGPT, generate_stream

# A "clean" short sentence: starts with a capital letter, plain words/punctuation, ends with . ! or ?
CLEAN_SENTENCE = re.compile(r"[A-Z][A-Za-z0-9 ,;:'’\-]*[.!?]")


def newest_checkpoint(runs_dir="runs"):
    ckpts = sorted(Path(runs_dir).glob("run_*/checkpoint.pt"))
    if not ckpts:
        raise SystemExit(f"No checkpoint found under {runs_dir}/run_*/checkpoint.pt - run train.py first.")
    return ckpts[-1]


def candidate_sentences(corpus, min_words, max_words):
    """Return short clean sentences (in corpus order) and a Counter of sentence openings."""
    pieces = [s.strip() for s in re.split(r"(?<=[.!?])\s+", corpus)]
    openers = Counter(s.split()[0] for s in pieces if s and s[0].isupper())
    cands, seen = [], set()
    for pos, s in enumerate(pieces):
        n_words = len(s.split())
        if not (min_words <= n_words <= max_words):
            continue
        if not CLEAN_SENTENCE.fullmatch(s) or s in seen:
            continue
        if s not in corpus:  # must appear verbatim in the corpus
            continue
        seen.add(s)
        cands.append((pos, s))
    return cands, openers


def beginning_of(sentence, k):
    """Exact text of the first k words of the sentence (original spacing kept)."""
    m = re.match(r"\S+(?:\s+\S+){%d}" % (k - 1), sentence)
    return m.group(0) if m else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--checkpoint", default=None, help="default: newest runs/run_*/checkpoint.pt")
    p.add_argument("--corpus", default="fineweb_corpus.txt")
    p.add_argument("--words", type=int, default=3, help="number of words used as the beginning")
    p.add_argument("--min-words", type=int, default=5, help="shortest sentence considered")
    p.add_argument("--max-words", type=int, default=15, help="longest sentence considered")
    p.add_argument("--n", type=int, default=100, help="number of completions")
    p.add_argument("--max-new-tokens", type=int, default=30)
    p.add_argument("--temperature", type=float, default=0.8)
    p.add_argument("--top-k", type=int, default=40)
    p.add_argument("--seed", type=int, default=1234, help="completion i uses seed + i")
    p.add_argument("--out", default="corpus_completions.txt")
    args = p.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    # ---- model + saved vocabulary
    ckpt_path = Path(args.checkpoint) if args.checkpoint else newest_checkpoint()
    ckpt = torch.load(ckpt_path, map_location="cpu")
    model = TinyGPT(**ckpt["config"])
    model.load_state_dict(ckpt["model_state"])
    model.eval()
    itos = ckpt["itos"]                        # compact id -> o200k id
    stoi = {t: i for i, t in enumerate(itos)}  # o200k id -> compact id
    enc = get_encoding()
    print(f"[load] {ckpt_path} (step {ckpt.get('step')}, vocab {len(itos):,})")

    # ---- choose a sentence: most common opening first, then shorter, then earlier in corpus
    corpus = read_corpus(args.corpus)
    cands, openers = candidate_sentences(corpus, max(args.min_words, args.words + 1), args.max_words)
    if not cands:
        raise SystemExit("No suitable short sentences found; try changing --min-words/--max-words.")
    cands.sort(key=lambda c: (-openers[c[1].split()[0]], len(c[1].split()), c[0]))

    chosen = None
    for pos, sentence in cands:
        beginning = beginning_of(sentence, args.words)
        if beginning is None:
            continue
        ids = enc.encode_ordinary(beginning)
        missing = [t for t in ids if t not in stoi]
        if missing:
            print(f"[skip] {sentence!r}: beginning tokens {[enc.decode([t]) for t in missing]} "
                  f"not in model vocabulary")
            continue
        chosen = (sentence, beginning, ids)
        break
    if chosen is None:
        raise SystemExit("No candidate sentence has a beginning fully covered by the model vocabulary.")

    sentence, beginning, ids = chosen
    opener = sentence.split()[0]
    print(f"[chosen] sentence : {sentence!r}")
    print(f"[chosen] opening '{opener}' starts {openers[opener]} sentences in the corpus")
    print(f"[chosen] beginning: {beginning!r} -> o200k ids {ids}")

    # ---- generate
    prompt_internal = [stoi[t] for t in ids]
    completions = []
    for i in range(args.n):
        new_ids = generate_stream(model, prompt_internal, itos, enc, args.max_new_tokens,
                                  args.temperature, args.top_k, args.seed + i, io.StringIO())
        completions.append(enc.decode(new_ids).replace("\n", " "))
        print(f"{i + 1:3d}. {beginning}{completions[-1]}")

    counts = Counter(completions)
    exact = sum((beginning + c).startswith(sentence) for c in completions)

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(f"# checkpoint: {ckpt_path}\n")
        f.write(f"# chosen sentence (appears verbatim in {args.corpus}): {sentence}\n")
        f.write(f"# opening word '{opener}' starts {openers[opener]} sentences in the corpus\n")
        f.write(f"# beginning ({args.words} words): {beginning}\n")
        f.write(f"# beginning o200k token ids: {ids} (all present in model vocabulary)\n")
        f.write(f"# n={args.n} | max_new_tokens={args.max_new_tokens} | temperature={args.temperature} | "
                f"top_k={args.top_k} | seeds {args.seed}..{args.seed + args.n - 1}\n")
        f.write(f"# unique completions: {len(counts)} of {args.n}\n")
        f.write(f"# completions that reproduce the original sentence exactly: {exact} of {args.n}\n\n")
        for i, c in enumerate(completions, 1):
            f.write(f"{i:3d}. {beginning}{c}\n")

    print(f"\n[saved] {args.out} | unique: {len(counts)}/{args.n} | "
          f"reproduce original sentence: {exact}/{args.n}")


if __name__ == "__main__":
    main()
