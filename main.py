"""Refactor at 3 AM, in one commit message.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure standard library.
"""

import os
import sys

ENTRY = (
    "fix: my 1:58 AM refactor deleted the rate limiter; "
    "my 3:04 AM self added it back twice, "
    "so every request waits 37 seconds for permission to fail."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} out of range 1-160", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("entry contains control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify the round-trip: what landed on disk must be the sentence,
    # byte for byte, with no trailing newline added by the writer.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt does not match the entry byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
