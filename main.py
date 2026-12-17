"""The Cat's One-Line Resignation Letter - make.fun entry.

Writes one original line (25 words, 151 characters, a single line) to
/output/entry.txt: a house cat's formal resignation from its job of
living with its human. Standard library only; no network, no reads
outside this file.
"""

import os
import sys

LINE = (
    "Effective immediately, I resign from this household: the food arrives "
    "late, the litter is beneath me, and the 6 a.m. yowling was me, filing "
    "complaints."
)


def main() -> int:
    words = LINE.split()
    if not (1 <= len(LINE) <= 200):
        print(f"entry must be 1-200 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if len(words) > 25:
        print(f"entry must be at most 25 words, got {len(words)}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Self-check: what was written must be exactly the validated line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n" or written.strip() != LINE:
        print("self-check failed: written entry differs", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
