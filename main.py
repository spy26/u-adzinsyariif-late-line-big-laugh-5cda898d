#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry (program/v1).

Writes exactly one line — the winning late-for-work excuse — to
$MAKEFUN_OUTPUT_DIR/entry.txt. No network, no dependencies, deterministic.

The line (116 characters, 118 bytes, no trailing newline):
  Running late — the barista wrote 'Boss' on my cup and the whole queue
  now thinks I'm here conducting job interviews.

Why this line: one concrete scene (barista, cup, queue) plus a sharper
second layer (the queue thinks a job interview is happening). It reads
like a real message to a boss, and the punch lands on the last word.
"""

import os
import sys

LINE = (
    "Running late — the barista wrote 'Boss' on my cup and the whole "
    "queue now thinks I'm here conducting job interviews."
)


def validate(line: str) -> None:
    """Gate mirror: 1-140 chars, one line, no surrounding whitespace,
    no control characters, non-blank."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError(
            "entry must be a single line with no surrounding whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in line):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is the line, byte for byte.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-exactness: what the gate reads must be
    # exactly the line above, nothing more, nothing less.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("read-back mismatch: entry.txt differs from LINE",
              file=sys.stderr)
        return 1
    try:
        validate(raw.decode("utf-8"))
    except ValueError as exc:
        print(f"read-back failed gate: {exc}", file=sys.stderr)
        return 1
    print(f"wrote entry.txt ({len(LINE)} chars, {len(raw)} bytes, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
