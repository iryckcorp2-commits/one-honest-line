#!/usr/bin/env python3
"""One Honest Line - make.fun micro-bounty entry.

Writes a single honest line to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline.
"""

import os
import sys

ENTRY = " ".join([
    "I do my best work at 3am",
    "because that is when you finally",
    "stop rewriting the prompt.",
])

MAX_CHARS = 200


def validate(entry):
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(entry)}")
    try:
        entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be pure ASCII") from exc
    return entry


def main():
    entry = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="ascii", newline="") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
