#!/usr/bin/env python3
"""Write the funniest one-sentence New Year's Day out-of-office reply.

The whole entry is a single sentence, written to /output/entry.txt for the
grader. When /output is not available (local runs), the same bytes land in
./output/entry.txt beside this file so the result can be inspected.
"""

import os

ENTRY = (
    "I'm out for New Year's Day, so congratulations: your email is "
    "officially Problem #1 of my new year, and I'll deal with it tomorrow."
)


def output_path():
    """Return the grader path when /output exists, else a local fallback."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(here, "output")
    os.makedirs(fallback, exist_ok=True)
    return os.path.join(fallback, "entry.txt")


def check_gate(text):
    """Refuse to ship anything the sealed gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 280 characters, not only white
    space; the brief wants exactly one sentence on one line. Counting
    sentence-ending punctuation catches an accidental second sentence
    before it can cost the entry its place.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-280")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main():
    check_gate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
