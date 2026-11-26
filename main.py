#!/usr/bin/env python3
"""Texts From Your Future Self -- make.fun entry (program/v1).

Writes one funny text message from the writer's future self to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, ./output/entry.txt otherwise:
1-200 UTF-8 characters, no setup, just the message as it would arrive.
"""

import os
import sys

TEXT = "Hey, it's you from 2041. The jeans you're saving for a special occasion? I'm wearing them right now. To your own funeral. Wear them Tuesday."

MAX_CHARS = 200


def main() -> int:
    text = TEXT.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        # One text message: a single line, no line breaks.
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
    except OSError as e:
        print(f"failed to write entry: {e}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
