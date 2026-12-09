#!/usr/bin/env python3
"""Predict Solana's lowest price in USD over the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
plus a few words on why.
"""
import os

LINE = "$58.75 - thin bids below $60 after the selloff; weak bounce fades overnight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
