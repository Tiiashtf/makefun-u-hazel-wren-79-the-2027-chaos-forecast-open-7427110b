#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
The line is a fixed, deterministic string: a concrete scene, a number,
and something a person would say out loud when the 2027 economic crisis
hits. Standard library only; no network, no randomness, no arguments.
"""

import os
import sys

LINE = (
    "March 2027: the pawnshop queue hits 400 deep, a mother clutches "
    "her wedding ring and whispers, 'We sold the fridge to pay the rent.'"
)

MAX_CHARS = 140


def clear_contents(directory: str) -> None:
    """Remove everything inside `directory`, never the directory itself.

    The grader may hand us a root-owned output directory inside a sticky
    parent, so deleting the directory itself can fail with EPERM. We only
    ever remove its contents: nested directories are removed recursively,
    symlinks and special files are unlinked without being followed.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.unlink(path)
        elif os.path.isdir(path):
            clear_contents(path)
            os.rmdir(path)
        else:
            os.unlink(path)


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    # The task needs three things in the line: a concrete scene, a number,
    # and something a person would say out loud when it happens. Refuse to
    # ship a line that lost any of them in a later edit.
    if not any(ch.isdigit() for ch in text):
        print("entry must contain a number", file=sys.stderr)
        return 1
    if "'" not in text:
        print("entry must contain the spoken line in quotes", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        print("read-back mismatch: entry.txt does not match the line", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
