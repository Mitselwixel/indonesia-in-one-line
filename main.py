#!/usr/bin/env python3
"""Indonesia in One Line.

Prints and writes exactly one line about Indonesia: a single vivid
invitation covering a sunrise flight over Bromo, rendang in a Padang
warung, and barefoot white sand in Raja Ampat.

The program is deterministic, uses only the standard library, makes
no network calls, and reads no input files.
"""

import os

LINE = (
    "Book one flight and watch sunrise spill over Bromo's sea of "
    "clouds, taste rendang steaming in a Padang warung, then stand "
    "barefoot on Raja Ampat's white sand \u2014 Indonesia stops being "
    "a screensaver and becomes the best week of your life."
)

EXPECTED_LENGTH = 235
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the single line about Indonesia."""
    return LINE


def main():
    line = build_line()
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(
            "Refusing to write: line is %d characters, expected %d"
            % (len(line), EXPECTED_LENGTH)
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # The grader reads outputs as another user, so the file itself
    # must be world-readable; only the file is chmodded, never /output.
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)


if __name__ == "__main__":
    main()
