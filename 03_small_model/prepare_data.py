#!/usr/bin/env python3
"""
Validate fineweb_tokens.txt against fineweb_corpus.txt using GPT-4o's
o200k_base tokenizer (via tiktoken). If the token IDs do not match the corpus,
they are regenerated from the corpus and written to a new file
(the original token file is never overwritten).

Usage:
    python prepare_data.py --corpus fineweb_corpus.txt --tokens fineweb_tokens.txt
"""
import argparse
import json
import re
import sys
from pathlib import Path

import tiktoken

ENCODING_NAME = "o200k_base"  # GPT-4o tokenizer


def get_encoding():
    return tiktoken.get_encoding(ENCODING_NAME)


def read_corpus(path):
    # utf-8-sig strips a BOM if present; newline="" keeps line endings exactly.
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return f.read()


def read_token_file(path):
    """Parse integers from a comma/space/newline separated token file."""
    text = Path(path).read_text(encoding="utf-8-sig")
    return [int(t) for t in re.findall(r"-?\d+", text)]


def write_token_file(path, tokens):
    Path(path).write_text(", ".join(str(t) for t in tokens) + "\n", encoding="utf-8")


def first_mismatch(a, b):
    """Index of the first differing element, or None if sequences are equal."""
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            return i
    return None if len(a) == len(b) else n


def invalid_token_ids(enc, tokens):
    bad = []
    for t in set(tokens):
        if t < 0:
            bad.append(t)
            continue
        try:
            enc.decode_single_token_bytes(t)
        except Exception:
            bad.append(t)
    return sorted(bad)


def validate_and_load(corpus_path, tokens_path, enc=None, regenerated_path=None, verbose=True):
    """
    Returns (tokens, report). `tokens` are o200k_base IDs guaranteed to decode
    back to the corpus text. `report` is a JSON-serialisable dict.
    """
    enc = enc or get_encoding()
    log = print if verbose else (lambda *a, **k: None)

    corpus = read_corpus(corpus_path)
    expected = enc.encode_ordinary(corpus)
    # Round-trip sanity check of the tokenizer on this corpus.
    if enc.decode(expected) != corpus:
        raise RuntimeError("o200k_base round-trip failed on the corpus (unexpected).")

    report = {
        "encoding": ENCODING_NAME,
        "corpus_path": str(corpus_path),
        "tokens_path": str(tokens_path),
        "corpus_chars": len(corpus),
        "expected_token_count": len(expected),
    }
    log(f"[data] encoding: {ENCODING_NAME}")
    log(f"[data] corpus: {corpus_path} ({len(corpus):,} chars -> {len(expected):,} tokens)")

    given = None
    if tokens_path and Path(tokens_path).exists():
        given = read_token_file(tokens_path)
        report["given_token_count"] = len(given)
        log(f"[data] token file: {tokens_path} ({len(given):,} IDs)")
    else:
        report["given_token_count"] = None
        log(f"[data] token file not found: {tokens_path}")

    status = None
    if given is not None:
        bad = invalid_token_ids(enc, given)
        report["invalid_ids"] = bad[:50]
        report["invalid_id_count"] = len(bad)
        if bad:
            log(f"[data] {len(bad)} token IDs are not valid o200k_base IDs (e.g. {bad[:10]})")

        if given == expected:
            status = "match"
        else:
            # Tolerate a token file made from the corpus without its trailing newline(s).
            stripped = corpus.rstrip("\r\n")
            if stripped != corpus and given == enc.encode_ordinary(stripped):
                status = "match_without_trailing_newline"

        if status is None:
            idx = first_mismatch(given, expected)
            report["first_mismatch_index"] = idx
            log(f"[data] MISMATCH: token file differs from o200k_base encoding of corpus "
                f"(first difference at position {idx}; file has {len(given):,}, corpus needs {len(expected):,}).")
            if idx is not None and idx < len(expected):
                ctx_given = given[max(0, idx - 3): idx + 5]
                ctx_exp = expected[max(0, idx - 3): idx + 5]
                log(f"[data]   file  near mismatch: {ctx_given}")
                log(f"[data]   corpus near mismatch: {ctx_exp}")
            if not bad:
                try:
                    decoded = enc.decode(given)
                    report["file_decodes_to_corpus_prefix"] = corpus.startswith(decoded)
                    if corpus.startswith(decoded) and len(decoded) < len(corpus):
                        log(f"[data]   token file decodes to a PREFIX of the corpus "
                            f"({len(decoded):,} of {len(corpus):,} chars) - it is truncated.")
                except Exception as e:  # noqa: BLE001
                    log(f"[data]   could not decode token file: {e}")

    if status in ("match", "match_without_trailing_newline"):
        log(f"[data] OK: token IDs match the corpus ({status}). Using token file.")
        tokens = given
        report["status"] = status
        report["source"] = "token_file"
    else:
        tokens = expected
        if regenerated_path is None:
            base = Path(tokens_path) if tokens_path else Path(corpus_path)
            regenerated_path = base.with_name(base.stem + "_o200k_regenerated.txt")
        write_token_file(regenerated_path, tokens)
        report["status"] = "regenerated" if given is not None else "missing_regenerated"
        report["source"] = "regenerated_from_corpus"
        report["regenerated_path"] = str(regenerated_path)
        log(f"[data] Regenerated {len(tokens):,} token IDs from the corpus -> {regenerated_path}")

    report["used_token_count"] = len(tokens)
    report["unique_tokens"] = len(set(tokens))
    log(f"[data] using {len(tokens):,} tokens, {len(set(tokens)):,} unique IDs")
    return tokens, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--corpus", default="fineweb_corpus.txt")
    p.add_argument("--tokens", default="fineweb_tokens.txt")
    p.add_argument("--regenerated-out", default=None,
                   help="Where to write regenerated IDs (default: <tokens>_o200k_regenerated.txt)")
    p.add_argument("--report", default=None, help="Optional path to write the JSON validation report")
    args = p.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    _, report = validate_and_load(args.corpus, args.tokens, regenerated_path=args.regenerated_out)
    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"[data] report written to {args.report}")


if __name__ == "__main__":
    main()
