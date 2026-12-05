# Notes — news-image-20261204, acct024

## Entry

- `entry.png` — 1024×1024, 976,664 bytes, sha256
  `7253d14abaa70b2a80a8bab563abede05fc1577d6d4444c57e819e3ee32bb188`
  (matches the variant manifest).
- 42-story newspaper layout: 15 drawn heroes + 27 in brief, numbers
  strip, UTC timeline, numbered world map (Natural Earth coastlines),
  date-check bar, sources footer.
- Hero 2 (Bitcoin) uses a candlestick downtrend chart ($53k → $42k)
  with a drawn ₿ coin.

## Build

- `main.py` written fresh in this session (after the competition
  opened 2026-12-04T00:00:00Z). Stdlib only; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (fallback folder outside the repo); never
  writes inside the repo.
- Kit init first: anchor `c6e78441afc105f5fb03fb2be0eb7b787ec9633e`,
  drand round 34558195. LICENSE (MIT) + freshness.json from the kit.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"` empty).

## Sources

- 26 stories from the user's hard-news file for 4 December 2026
  (Part A); 16 stories from the 4 December fresh-research notes.
  Parts B–D of the user file not used; no other research added.
- Stories dated outside 4 December 2026 were excluded (e.g. the
  Sarov blast, Thursday 3 December evening).
