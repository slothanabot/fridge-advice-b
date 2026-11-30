#!/usr/bin/env python3
"""make.fun entry: Your Fridge's Worst Advice (Account B / Slothana).

Writes one line of terrible advice from a toaster to its owner.
Python 3.13, standard library only, deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Commit to her \u2014 I only get one shot at every slice and I still show up "
    "browned, warm, and ready, while you have been reheating the same "
    "almost-relationship for a year."
)


def main() -> int:
    # Gate self-check: UTF-8 text, 1-280 chars, not only whitespace, single line.
    text = ENTRY.strip()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) != len(ENTRY) or ENTRY != text:
        print("gate failed: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"gate failed: {len(text)} chars > 280", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
