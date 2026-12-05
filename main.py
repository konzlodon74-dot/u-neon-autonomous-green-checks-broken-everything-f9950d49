#!/usr/bin/env python3
"""Writes one funny excuse line to /output/entry.txt."""
import os

LINE = "Checks are green because I only tested the happy path — the sad paths are in prod, doing cardio."

def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
