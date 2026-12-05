#!/usr/bin/env python3
"""Rapid BTC Call Sprint - writes one committed BTC call to /output/entry.txt."""
import os

LINE = "SHORT: BTC retests $41.5k within 48 hours; the 17% flush from $53k broke $46k support and no bid sits above the overnight low."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
