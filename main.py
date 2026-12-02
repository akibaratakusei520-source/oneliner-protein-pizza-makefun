"""Pitch the 1 kg High-Protein Pizza — a one-line entry for make.fun.

One kilo of pizza, a hundred grams of protein, zero regrets: the only
cheat meal that files its own gym report.
"""

import os
from pathlib import Path

LINE = "One kilo of pizza, 100 grams of protein, zero regrets — the only cheat meal that files its own gym report."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
