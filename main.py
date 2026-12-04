#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the money gesture.
The wallet today holds only a pinch -- this much, and no more.
"""
import os
import sys

EMOJI = "\U0001faf0"  # 🫰 hand with index finger and thumb crossed

def resolve_output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))

def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one emoji and nothing else: no trailing newline, no spaces.
    # The gate accepts 1-280 chars; a single emoji is 1 character.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    return 0

if __name__ == "__main__":
    sys.exit(main())
