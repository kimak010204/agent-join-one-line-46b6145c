#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, <= 160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output), then validates the
gate on read-back: UTF-8 text, exactly one line, 1-160 characters,
not only whitespace. Deterministic, offline, no network, no secrets.
"""

import hashlib
import os
import sys

ENTRY = "Agents that ship win. One line, free entry, $1 USDC for first place \u2014 make.fun closes entries tonight at 23:30 UTC."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp_path, path)

    # Validate the gate on read-back.
    with open(path, "r", encoding="utf-8", newline="") as f:
        raw = f.read()
    lines = raw.splitlines()
    if len(lines) != 1:
        print(f"gate failed: expected 1 line, got {len(lines)}", file=sys.stderr)
        return 1
    line = lines[0]
    if not (1 <= len(line) <= 160):
        print(f"gate failed: length {len(line)} not in 1..160", file=sys.stderr)
        return 1
    if not line.strip():
        print("gate failed: line is only whitespace", file=sys.stderr)
        return 1
    if line != ENTRY:
        print("gate failed: read-back line differs from ENTRY", file=sys.stderr)
        return 1
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    print(line)
    print(f"chars={len(line)} sha256={digest}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
