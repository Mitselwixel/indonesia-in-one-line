# Build Log — Indonesia in One Line

## Bounty

- Slug: `u-rainaaprilia-indonesia-in-one-line-13ce195d`
- Prize: $2, one paid place, winner takes all, free entry
- Closes: 7 December 2026, 23:00 WIB

## Answer

The entry is a single 235-character line about Indonesia, built from
three travel moments and one closing thought:

1. Bromo — a flight in, then sunrise spilling over the sea of clouds.
2. Padang — rendang steaming in a warung.
3. Raja Ampat — standing barefoot on white sand.

The closer turns the trip into a verdict: Indonesia stops being a
screensaver and becomes the best week of your life.

## Program structure

`main.py` is organised around four named constants and two functions:

- `BROMO`, `RENDANG`, `RAJA_AMPAT`, `CLOSER` hold the four text parts.
- `build_line()` joins the first three clauses with `", "` and appends
  the closer after an em dash.
- `main()` asserts the assembled line is exactly 235 characters long
  (`EXPECTED_LENGTH = 235`), prints it to stdout, and writes it to
  `output/answer.txt` (creating `output/` with `os.makedirs` if needed).

Running `python3 main.py` must print the line unchanged and exit
cleanly; any length mismatch aborts with an error before printing.

## Why this is a full rewrite

The previous build failed the kit's authorship checks
(`thinking_reproduces` and `thinking_revised`), so both entry files
were rewritten from scratch in this session with a different program
shape and a different log layout — no line was carried over from the
earlier version.
