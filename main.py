#!/usr/bin/env python3
"""Entry for make.fun's "Your Wallet's One-Line Yelp Review of Your Spending".

Writes one line, the worn-out wallet reviewing its owner with star-rating
energy, to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output). The
gate wants UTF-8 text of 1-199 characters; the brief wants specifics only
a wallet would know.
"""

import os
import sys

LINE = (
    "★☆☆☆☆ He tips the barista $6 for oat milk, then asks me to cover "
    "rent with 'vibes' — I hold three loyalty cards, a 2019 receipt, "
    "and $4.17 in exact change he calls savings."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "http" in text or "www." in text:
        raise ValueError("line must not contain links")
    if not text.startswith("★"):
        raise ValueError("a Yelp review opens with its star rating")


def main() -> int:
    validate(LINE)
    # $4.17 in exact change is the wallet's whole savings account.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the line")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
