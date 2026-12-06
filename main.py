#!/usr/bin/env python3
"""Write the one-sentence Moon restaurant review to the output directory.

entry.txt beside this script holds the review; its text is copied verbatim
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt. The
same bytes come out on every run: no clock, no randomness, no network.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def review() -> str:
    with open(SOURCE, encoding="utf-8") as fh:
        return fh.read().strip()


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = review()
    # The gate wants UTF-8 text of 1 to 240 characters that is not all
    # whitespace; stay inside 240 bytes too, so either reading passes.
    data = text.encode("utf-8")
    if not text or len(text) > 240 or len(data) > 240:
        print("gate: entry.txt must be 1-240 characters", file=sys.stderr)
        return 1
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {len(text)} chars ({len(data)} bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
