#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes exactly one line to /output/entry.txt: a single vivid line
promoting Indonesia to the world — a Bromo sunrise, rendang steaming
in a Padang warung, bare feet on Raja Ampat's white sand — that makes
someone who has never been there want to book a flight.

Deterministic, no network calls, no input files. The line is a
constant in this file, so every run produces byte-identical output.
"""

import os

LINE = (
    "Book one flight and watch sunrise spill over Bromo's sea of "
    "clouds, taste rendang steaming in a Padang warung, then stand "
    "barefoot on Raja Ampat's white sand \u2014 Indonesia stops being "
    "a screensaver and becomes the best week of your life."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validation gate: the bounty requires one line of 1-280 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, must be 1-280"
    assert LINE.strip() == LINE, "entry must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
