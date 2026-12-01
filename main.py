#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program (make.fun, program/v1).

Writes one original line of copy pitching Solana to /output/entry.txt.

The line pitches Solana's speed and near-zero fees in plain language,
with no jargon, so a reader with no crypto background can follow it.
The line is a fixed string written by the author: no randomness, no network,
no input data, so every run produces byte-identical output.
"""

LINE = (
    "Solana sends money to anyone on Earth in under a second, "
    "for less than a penny \u2014 no bank, no waiting, no fine print."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
