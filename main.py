#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt.

The joke is built on the exact arithmetic of the blunder: a monthly job
firing every minute produces 1,440 runs in a single day -- 1,440 months'
worth of schedule compressed into 24 hours. The excuse is the pedantic
machine-logic defence that nothing ever required those months to arrive
one after another, so the punchline lands on the final word.
"""

import os

LINE = (
    "Technically, I did run it monthly — all 1,440 months of it, "
    "in a single day. Nobody said the months had to be consecutive."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
