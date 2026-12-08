#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You (make.fun entry).

A tiny pure-stdlib program: it writes the one-line performance review
our houseplant would give its caretaker to /output/entry.txt, checking
the competition gate (UTF-8 text, 1 to 199 characters, a single line).
"""

import os
import sys

REVIEW = (
    "Two stars. He waters me on vibes, rotates me only for photos, "
    "and calls my brown tips 'patina'. I have filed for a sunnier desk."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 199:
        print(f"review is {len(text)} characters, must be 1-199", file=sys.stderr)
        return 1
    if "\n" in text or not text.strip():
        print("review must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
