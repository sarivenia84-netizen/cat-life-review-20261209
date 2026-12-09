#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Your Cat's One-Line Review of Your Life Choices'.

Writes the cat's one-line review to /output/entry.txt.
"""

import os

REVIEW_LINE = "Her candle business has made the apartment smell like pumpkin in every season. I have logged this under habitat loss."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(REVIEW_LINE + "\n")
    print(REVIEW_LINE)


if __name__ == "__main__":
    main()
