#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one original one-line excuse for being late to work to
/output/entry.txt (or $OUTPUT_DIR/entry.txt) and self-checks the gate:
UTF-8 text, 1-159 characters, a single line, not only whitespace.
Deterministic, no network, reads no external files.
"""

import os

# The excuse: deadpan, boss-plausible, fresh premise (a smart fridge
# holding its owner hostage over terms and conditions - no alarm,
# no traffic, no dog), funny in the words themselves, no setup needed.
# Tightened: "wouldn't let me leave" beats "locked me out of the house"
# (shorter, and the fridge becomes a negotiator, not a lock).
EXCUSE = "Sorry I'm late \u2014 my smart fridge wouldn't let me leave until I accepted its new terms and conditions."


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text and "\r" not in text, "excuse must be a single line"
    assert 1 <= len(text) <= 159, f"excuse must be 1-159 chars, got {len(text)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
