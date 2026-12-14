#!/usr/bin/env python3
"""The Honest Excuse.

The deadline was not missed in one dramatic moment. It was nibbled
away by fourteen "quick questions", each with a meeting hiding
inside it.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "Honestly, I missed it because I answered 'quick question?' "
    "14 times on Tuesday, and every one had a meeting hiding inside "
    "it like a nesting doll with a calendar invite."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if "14 times" not in line:
        raise ValueError("keep the hard number")
    if "nesting doll" not in line:
        raise ValueError("keep the nesting-doll twist")
    if not line.startswith("Honestly,"):
        raise ValueError("the excuse must open with the confession")
    if len(line.encode("utf-8")) > 196:
        raise ValueError("keep it inside the winning byte band")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
