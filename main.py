#!/usr/bin/env python3
"""The cat's one-line resignation letter (at most 25 words)."""

import os
from pathlib import Path

PARTS = [
    "Dear Human, I resign effective immediately: nine lives,",
    "zero promotions, dinner late, and my 6 a.m. yowling",
    "still counts as unpaid overtime.",
]
MAX_WORDS = 25


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    line = " ".join(PARTS)
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= MAX_WORDS, f"line is {len(line.split())} words, limit {MAX_WORDS}"
    emit(line)
    print(line)
