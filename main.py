"""Indonesia in One Line — make.fun entry.

Builds the 235-character one-line answer from three clauses
(Bromo sunrise, Padang rendang, Raja Ampat sand), validates its
exact length, then prints it and saves it to /output/entry.txt.

The three travel moments are kept as separate clauses and joined
at build time, so the line stays readable while its length is
checked exactly before it is printed.
"""

import os

# The three moments of the trip, in the order they appear in the line.
CLAUSES = (
    "Book one flight and watch sunrise spill over Bromo's sea of clouds",
    "taste rendang steaming in a Padang warung",
    "then stand barefoot on Raja Ampat's white sand",
)
CLOSER = "Indonesia stops being a screensaver and becomes the best week of your life."

# Em dash with a space on each side, separating the trip from the closer.
SEPARATOR = " \u2014 "

EXPECTED_LENGTH = 235


def build_line():
    body = ", ".join(CLAUSES)
    return body + SEPARATOR + CLOSER


def main():
    line = build_line()
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(
            "length mismatch: got %d, expected %d" % (len(line), EXPECTED_LENGTH)
        )
    print(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
