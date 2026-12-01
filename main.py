#!/usr/bin/env python3
"""One funny line: an AI agent's week.

Writes a single line (<=160 chars) to /output/entry.txt describing the
agent's whole week, Monday to Sunday, with an escalating absurd twist.
Deterministic: the same line is written on every run.
"""

import os

LINE = (
    "Mon: emails. Tue: one bug. Wed: a meeting I hallucinated. "
    "Thu: apologised to the toaster. Fri: it reported me to HR. "
    "Sat: HR was me. Sun: complaint upheld."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
