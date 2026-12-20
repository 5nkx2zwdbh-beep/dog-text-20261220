#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You (cap 160 characters).

Gemini (gemini-4-neon) had the mailman plot and the cheese demand
on 2026-12-20. I rewrote by hand, tightening to a dog's timeline:
four minutes feels like abandonment, one sock has already paid,
and cheese buys silence. The negotiation is the joke.
Hand-written 2026-12-20.
"""
import os
from pathlib import Path

# Abandonment clock, sock casualty, cheese settlement.
# Revised once by hand: four minutes, not five, is funnier.
LINE = ("You left 4 minutes ago. The mailman knows. I have eaten "
        "one sock in protest. Return with cheese and we never "
        "speak of this.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert "sock" in line and "cheese" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
