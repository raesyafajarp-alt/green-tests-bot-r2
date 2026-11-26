"""Green tests, nothing works: the excuse generator.

The suite is green. The app is broken. Somewhere between those two
facts there is a parallel universe where everything passes and the
product actually works, and honestly that universe is thriving.

This script records that excuse: one line, no trailing newline, and
two small guards so a bad entry can never sneak through unnoticed.
"""

import os

ENTRY = "All tests green — the suite runs in a parallel universe where the app works, and honestly that universe is thriving."

MIN_LEN = 1
MAX_LEN = 140
OUT_PATH = "/output/entry.txt"


def _check_length(text):
    """Reject entries that are empty or too long for a single line."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_LEN, MAX_LEN, len(text))
        )


def _check_single_line(text):
    """One excuse, one line: no line breaks hiding inside the entry."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def _check_clean_spacing(text):
    """No leading/trailing whitespace and no accidental double spaces."""
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def _write_entry(text, path):
    """Write the entry exactly as given, without a trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    _check_length(ENTRY)
    _check_single_line(ENTRY)
    _check_clean_spacing(ENTRY)
    _write_entry(ENTRY, OUT_PATH)


if __name__ == "__main__":
    main()
