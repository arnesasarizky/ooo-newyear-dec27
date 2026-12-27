#!/usr/bin/env python3
"""Emit one New Year out-of-office sentence to the entry output file."""

from pathlib import Path

REPLY = "I'm out for New Year's Day, so congratulations: your email is officially Problem #1 of my new year, and I'll deal with it tomorrow."


def check_gate(text: str) -> None:
    """Enforce the contest gate: 1-280 chars, one line, one sentence."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"reply length {len(text)} is outside 1..280")
    if "\n" in text or "\r" in text:
        raise ValueError("reply must stay on a single line")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("reply must be exactly one sentence")


def destination() -> Path:
    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    check_gate(REPLY)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REPLY + "\n", encoding="utf-8")
    print(f"wrote {len(REPLY)} characters to {target}")


if __name__ == "__main__":
    main()
