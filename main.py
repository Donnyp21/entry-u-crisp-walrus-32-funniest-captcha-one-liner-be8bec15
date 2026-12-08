#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, in the CAPTCHA's own voice (polite, suspicious,
faintly smug), to the output directory's entry.txt.
"""

import os

LINE = (
    "Select all squares with a bicycle. "
    "Incorrect answers will be forgiven. "
    "Correct ones will be studied."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"gate: line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
