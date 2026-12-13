#!/usr/bin/env python3
"""Write one bathroom-mirror note to a file.

The output path defaults to /output/entry.txt; an optional first
argument overrides it for local testing. The line is fixed and well
under the 140-character gate, so every run produces byte-identical
output: one short note, readable at a glance in the morning.
"""
import os
import sys

LINE = (
    "Morning — I saved you the hot water, the good towel, and coffee. "
    "Don't tell anyone I'm soft."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
