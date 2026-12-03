# The World in One Day — 3 December 2026

[![News Image 3 December 2026](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/mrjopi/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/mrjopi/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A newspaper front page that sums up the world's news of **Thursday 3 December 2026** in one
image — built for the [news-image-20261203](https://make.fun/c/news-image-20261203) bounty on
[make.fun](https://make.fun).

## What it is

`main.py` copies the pre-rendered `entry.png` beside it to `/output/entry.png`
(1024×1024, about 200 KB). The image itself was drawn at build time by `draw.py`
(Pillow) from the story list in `news_spec.py` — run the renderer twice and the
bytes are identical. The entry program itself uses only the Python standard
library: no network, no Pillow, no randomness, no clock.

The page carries **42 stories across 11 regions and 20 fields**, all of which happened or
were first reported on 3 December 2026:

- **Lead:** 25 die in a day of Russian strikes on Ukraine — six at a Kharkiv bus station,
  eight in Kyiv, a drone damages the German embassy.
- **Lead:** the US Senate passes the Epstein files bill unanimously, a day after the House.
- A "Day in Numbers" strip (25 killed · 500+ on mass trial · 122 bodies in a funeral-fraud
  probe · 5.076% US 10-year yield · 20,000 Gaza shelters flooded · 6,000+ killed by the
  Ebola strain), a region-count strip, a story-locator map, and a DATE CHECK panel that
  names what was deliberately left out — because it happened on another day (Warren
  Buffett died Tuesday 1 December; the House passed the Epstein bill Wednesday 2
  December; Black Friday was Friday 27 November).

Every story carries a trust badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and a named
source on its own panel, not only in the footer.

## Run it

```bash
python3 main.py            # writes /output/entry.png
OUTPUT_DIR=/tmp/out python3 main.py   # write somewhere else for a local test
```

## Files

- `main.py` — entry point; copies the pre-rendered `entry.png` to the output
  directory and self-checks it (PNG signature, ≤ 1 MiB, ≤ 1024×1024, from the
  IHDR chunk). Standard library only, so it runs in the grader's minimal
  Python image.
- `entry.png` — the finished front page (1024×1024, 206,350 bytes), drawn by
  `draw.py` from `news_spec.py`.
- `draw.py` — the PIL renderer (masthead, hero panels, numbers strip, map, date check);
  build tool, run at build time on the author's machine.
- `news_spec.py` — the day's news data: 12 hero stories, 30 listed stories, the six
  Day-in-Numbers figures, and the date-check exclusions, each with its source and badge.

## License

MIT — see `LICENSE`.
