# BUILD_LOG — Indonesia in One Line

Bounty: `u-rainaaprilia-indonesia-in-one-line-13ce195d`
("Indonesia in One Line", $2, winner-takes-all, free entry,
closes 7 Dec 2026 23:00 WIB, opened 5 Dec 2026 23:00 WIB)

Built fresh after opening (5 Dec 2026 ~23:07 WIB) with a fresh kit
download for this slug. No files from any earlier pre-opening draft
were reused; every entry file was written from scratch in this run.

## What was built

A Python 3 entry (`main.py`) that writes exactly one line to
`/output/entry.txt`: a single vivid line promoting Indonesia to the
world.

The line:

> Book one flight and watch sunrise spill over Bromo's sea of clouds, taste rendang steaming in a Padang warung, then stand barefoot on Raja Ampat's white sand — Indonesia stops being a screensaver and becomes the best week of your life.

## Why this line

- One line only, 235 characters — inside the 280-character limit,
  with room to spare.
- Three concrete, sensory stops in one journey: Bromo at sunrise,
  rendang in a Padang warung, bare feet on Raja Ampat's sand. Each
  is unmistakably Indonesia, not a generic beach postcard.
- The turn at the em dash does the selling: Indonesia "stops being
  a screensaver and becomes the best week of your life" — it answers
  why someone who has only seen photos should actually book the
  flight.
- No abbreviations, no extra sentences, no leading/trailing
  whitespace.

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly
  the line above plus a trailing newline, mode 0644.
- Deterministic: the line is a constant; no network, no input files,
  no randomness. Two runs produce byte-identical output.
- Line check: exactly one line, 235 characters, no `\n` inside the
  line, no leading/trailing whitespace.
- Kit local checks run from the fresh kit (see run log).

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry's account.
