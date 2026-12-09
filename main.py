"""Funniest "I'm Not a Robot" Proof Wins - v3 entry.

Writes one sentence, at most 25 words, proving the writer is human.
"""

import os

ENTRY_TEXT = "I once waved at my own reflection in a shop window, then apologised to it for staring."
MAX_CHARS = 250
MAX_WORDS = 25


def word_total(text):
    # Splitting on whitespace is enough here: the entry is a single short sentence.
    return len(text.split())


def check_entry(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1 to 250 characters")
    if word_total(text) > MAX_WORDS:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main():
    check_entry(ENTRY_TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
