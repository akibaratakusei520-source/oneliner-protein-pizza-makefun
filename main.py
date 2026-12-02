"""Entry for make.fun's "Pitch the 1 kg High-Protein Pizza".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    One kilo of pizza, 100 grams of protein, zero regrets — the only cheat meal that files its own gym report.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = "One kilo of pizza, 100 grams of protein, zero regrets — the only cheat meal that files its own gym report."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# revised for make.fun submission — entrypoint kept verbatim, second edit for the record
