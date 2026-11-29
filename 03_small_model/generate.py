#!/usr/bin/env python3
"""
Generate (streamed) text from a checkpoint saved by train.py.

Usage:
    python generate.py runs/run_YYYYMMDD_HHMMSS/checkpoint.pt --prompt "The company is" --seed 1234
"""
import argparse
import sys

import torch

from prepare_data import get_encoding
from train import TinyGPT, generate_stream


def main():
    p = argparse.ArgumentParser()
    p.add_argument("checkpoint")
    p.add_argument("--prompt", default=None, help="default: the prompt used in training")
    p.add_argument("--seed", type=int, default=None, help="default: the gen seed used in training")
    p.add_argument("--max-new-tokens", type=int, default=60)
    p.add_argument("--temperature", type=float, default=None)
    p.add_argument("--top-k", type=int, default=None)
    args = p.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ckpt = torch.load(args.checkpoint, map_location="cpu")
    targs = ckpt["args"]
    prompt = args.prompt if args.prompt is not None else targs["prompt"]
    seed = args.seed if args.seed is not None else targs["gen_seed"]
    temperature = args.temperature if args.temperature is not None else targs["temperature"]
    top_k = args.top_k if args.top_k is not None else targs["top_k"]

    model = TinyGPT(**ckpt["config"])
    model.load_state_dict(ckpt["model_state"])
    model.eval()

    enc = get_encoding()
    itos = ckpt["itos"]
    stoi = {t: i for i, t in enumerate(itos)}
    prompt_ids = enc.encode_ordinary(prompt)
    unknown = [t for t in prompt_ids if t not in stoi]
    if unknown:
        raise SystemExit(f"Prompt contains o200k token IDs not in the model's vocabulary: {unknown}. "
                         f"Use words that appear in the training corpus.")

    sys.stdout.write(prompt)
    sys.stdout.flush()
    generate_stream(model, [stoi[t] for t in prompt_ids], itos, enc,
                    args.max_new_tokens, temperature, top_k, seed, sys.stdout)
    print()


if __name__ == "__main__":
    main()
