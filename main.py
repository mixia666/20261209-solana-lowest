#!/usr/bin/env python3
"""Predict Solana's lowest price in USD over the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
plus a few words on why.
"""
import os

LINE = "$58.75 - thin bids below $60 after the selloff; weak bounce fades overnight."

# The gate requires 1-180 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry line out of bounds"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
