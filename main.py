#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — entry generator.

Writes one single sentence, from the housecat's point of view, apologising
for knocking a full cup of coffee onto a keyboard — with zero sincere
remorse — to /output/entry.txt. The cat takes no blame, offers no repair,
and treats the spill as the human's fault (cup in the sunbeam) and an
improvement (the too-loud keys finally type quietly). One sentence of
125 characters — inside the gate of 1 to 200 characters.

Python 3.13, standard library only, no network, no randomness, no clock:
two runs write identical bytes.
"""

import os

LINE = (
    "Sorry about the keyboard \u2014 the cup was in my sunbeam, the keys "
    "were far too loud for dawn, and now they finally type quietly."
)


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert ". " not in LINE.replace("a.m.", ""), "entry must be one single sentence"
    assert LINE.endswith("."), "entry must end with a full stop"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
