#!/usr/bin/env python3
"""Write one line answering who earns more by 2027."""

from pathlib import Path

LINE = (
    "Humans earn more by 2027 \u2014 the agent does the work, but it cannot "
    "own a bank account, sign a contract, or keep a dollar, so every "
    "agent paycheck still lands in a human wallet."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 280 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
