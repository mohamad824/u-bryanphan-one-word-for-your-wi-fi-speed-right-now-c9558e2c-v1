#!/usr/bin/env python3
"""make.fun entry: one unforgettable word for Wi-Fi speed plus a punchy note."""

import os

WORD = "microbe-tier-wifi"
SEPARATOR = "."
NOTE = "router begs the houseplant for bandwidth"
ENTRY = f"{WORD}{SEPARATOR} {NOTE}"

OUTPUT_PATH = "/output/entry.txt"

MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100
MAX_TOTAL_CHARS = 180


def self_check() -> None:
    note_words = NOTE.split()
    if len(note_words) > MAX_NOTE_WORDS:
        raise ValueError(f"note has {len(note_words)} words, max {MAX_NOTE_WORDS}")
    if len(NOTE) > MAX_NOTE_CHARS:
        raise ValueError(f"note is {len(NOTE)} chars, max {MAX_NOTE_CHARS}")
    if len(ENTRY) > MAX_TOTAL_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, max {MAX_TOTAL_CHARS}")
    if SEPARATOR not in (".", "-"):
        raise ValueError("separator must be a full stop or dash")
    if "#" in ENTRY:
        raise ValueError("hashtags are not allowed")
    if any(ord(ch) > 126 or ord(ch) < 32 for ch in ENTRY):
        raise ValueError("entry must be plain ASCII (no emoji)")
    print(
        f"self-check ok: {len(note_words)} note words, "
        f"{len(NOTE)} note chars, {len(ENTRY)} total chars"
    )


def main() -> None:
    self_check()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    with open(OUTPUT_PATH, "r", encoding="ascii", newline="\n") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise ValueError("written file does not match expected entry")
    if len(written.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    print(ENTRY)


if __name__ == "__main__":
    main()
