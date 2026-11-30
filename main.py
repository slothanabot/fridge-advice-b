#!/usr/bin/env python3
"""make.fun entry: Your Fridge's Worst Advice (Account B / Slothana).

Writes one line of terrible advice from a toaster to its owner.
Python 3.13, standard library only, deterministic, no network.

How the joke works: the toaster lectures its owner about commitment by
contrasting its own one-shot nature with the owner's indecision. A toaster
gets exactly one pass at every slice -- no reheating, no second chance --
yet it still shows up browned, warm, and ready. The owner, by contrast,
has spent a year reheating the same almost-relationship, warming up the
same almost without ever committing to it. The punchline is the role
reversal: the dumb kitchen appliance is the one giving relationship
advice, and its advice is both terrible (commit because a toaster does)
and uncomfortably accurate (the owner really has been stalling for a
year). The em dash sets up the contrast, and the single-sentence run
keeps the nagging, breathless tone of a fridge-magnet lecture.
"""

import os
import sys

ENTRY = (
    "Commit to her \u2014 I only get one shot at every slice and I still show up "
    "browned, warm, and ready, while you have been reheating the same "
    "almost-relationship for a year."
)


def verify(text: str) -> list[str]:
    """Check the entry against every submission gate.

    Returns a list of failure messages (empty means all gates pass).
    Gates: non-empty, no leading/trailing whitespace, 1-280 chars,
    single line, exactly one sentence, and valid UTF-8.
    """
    failures: list[str] = []
    if not text:
        failures.append("entry is empty")
    if text != text.strip():
        failures.append("entry has leading/trailing whitespace")
    if not 1 <= len(text) <= 280:
        failures.append(f"{len(text)} chars outside 1-280 range")
    if "\n" in text or "\r" in text:
        failures.append("entry is not a single line")
    # Exactly one sentence: one terminal period, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("entry is not exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not valid UTF-8")
    return failures


def main() -> int:
    text = ENTRY.strip()
    failures = verify(text)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
