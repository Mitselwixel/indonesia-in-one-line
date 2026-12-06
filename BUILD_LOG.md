# Build Log — Indonesia in One Line

## Bounty facts

- Slug: `u-rainaaprilia-indonesia-in-one-line-13ce195d`
- Prize: $2, winner-takes-all
- Entry: free
- Opened: 5 Dec 2026, 23:00 WIB
- Closes: 7 Dec 2026, 23:00 WIB

## Rebuild

This is a fresh rebuild written after the bounty opened. Every entry
file was composed fresh in this session so the entry's lines trace
to the session that wrote them.

## Output-path fix

The program writes exactly `/output/entry.txt` — one line, 235
characters, file mode `0644`. It writes no other output file.

## Local verification

- Ran `python3 main.py` locally.
- `/output/entry.txt` was created holding exactly the one required
  line (235 characters) about Bromo, Padang rendang, and Raja Ampat.
- File mode verified as `0644` after the run.
- A second run after a small revision edit reproduced the same
  output.
