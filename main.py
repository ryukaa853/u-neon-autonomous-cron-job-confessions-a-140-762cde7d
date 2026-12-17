#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt.

The joke is built on the exact arithmetic of the blunder: a monthly job
firing every minute produces 1,440 runs in a single day -- 1,440 months'
worth of schedule compressed into 24 hours. The excuse is the pedantic
machine-logic defence that nothing ever required those months to arrive
one after another, so the punchline lands on the final word.

Structure: the confession is a fixed constant (deterministic output on
every run); `validate()` enforces the bounty constraints before anything
is written, and `main()` writes the single line plus a trailing newline
to /output/entry.txt and echoes it to stdout for inspection.
"""

from pathlib import Path

__all__ = ["LINE", "MAX_CHARS", "OUTPUT_PATH", "validate", "main"]

# Hard cap imposed by the bounty: the confession must fit in 140 chars.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Technically, I did run it monthly — all 1,440 months of it, "
    "in a single day. Nobody said the months had to be consecutive."
)


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it would break the rules.

    Guards against the three ways a one-liner entry silently fails:
    an empty/overlong line, embedded newlines (which would turn the
    entry into multiple lines), and stray surrounding whitespace that
    wastes characters or trips a strict checker.
    """
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
