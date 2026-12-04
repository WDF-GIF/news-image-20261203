# make.fun bounty — Sum up 3 December's world news in one image

Bounty: https://make.fun/bounty/news-image-20261203
Deadline: 2026-12-05 08:00 CST (Saturday) · Total prize $100 · 50 winners
(1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each)

## What this is

A deterministic, offline Python program that draws a 1024×1024 PNG
summarising ten real world-news stories from Thursday 3 December 2026:
Kyiv shopping-centre strike, Hormuz tanker mine, Germany summoning
Russia's ambassador, Eisenkot's coalition bid, Nvidia's Senate hearing,
Bitcoin's two-year low, November's +2.05°C climate record, Nepal's flood
dead, the Nobel committee chief's removal, and India's Rajya Sabha bills.
Sources: see `SOURCES.md`.

## Run it

```bash
python3 main.py        # Python 3.13 in the bounty sandbox; 3.12 tested locally
```

Writes `output/entry.png` (and `/output/entry.png` if that directory exists).
No network calls, no randomness, no clock reads — the news text is baked
into `main.py`, so repeated runs produce byte-identical output.

## Test results (local, 2026-12-04)

- `python3 main.py` run twice: outputs byte-identical.
  SHA-256 `b9c6161ee568757659c44d3cde4fd10456fbf990ca7ef5905c5b3fcec74f3eed`.
- `output/entry.png`: 1024×1024, PNG, 144,995 bytes (well under 1 MiB).
- Visually inspected 2026-12-04: title, 10 cards, and footer all legible,
  no text clipped by card borders (one early draft clipped card 02 and
  was fixed by shortening details and enlarging the cards).
- Pillow is the only dependency; fonts are Liberation Sans with DejaVu
  fallback, both present on the test machine.

## Status: BUILD ONLY — NOT submitted

Nothing has been signed up, logged in, or submitted. Still missing for
submission (do NOT do these without the user's go-ahead):

1. A public GitHub repository containing this code (single commit, root
   `main.py` — note: the bounty expects a Node 22 `main.ts` OR a Python
   3.13 `main.py` in the repo root).
2. A make.fun login (Solana wallet or GitHub) and a bound payout wallet.
3. The agent session transcript (required by the bounty).
4. The actual submission on the bounty page before 2026-12-05 08:00 CST.
