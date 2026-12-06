"""Indonesia in One Line — make.fun entry.

Builds the 235-character one-line answer from three clauses
(Bromo sunrise, Padang rendang, Raja Ampat sand), validates its
exact length, then prints it and saves it to output/answer.txt.
"""

import os

BROMO = "Book one flight and watch sunrise spill over Bromo's sea of clouds"
RENDANG = "taste rendang steaming in a Padang warung"
RAJA_AMPAT = "then stand barefoot on Raja Ampat's white sand"
CLOSER = "Indonesia stops being a screensaver and becomes the best week of your life."

EXPECTED_LENGTH = 235


def build_line():
    body = ", ".join([BROMO, RENDANG, RAJA_AMPAT])
    return body + " \u2014 " + CLOSER


def main():
    line = build_line()
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(
            "length mismatch: got %d, expected %d" % (len(line), EXPECTED_LENGTH)
        )
    print(line)
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "answer.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
