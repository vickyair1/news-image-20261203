# The World in One Image — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Sum up 3 December's world news in one image — a broadsheet front page for
Thursday 3 December 2026: Kyiv counts its dead as heat returns, Kim heads
home from Beijing, 224 feared dead off Mauritania, missiles downed at
Riyadh, a Chinese weapon tested in orbit, the UN on Lebanon, and Europa
Clipper's Earth flyby, plus 36 briefs, drawn scenes, a numbers strip, a
region tally and the day's clock. 50 stories across 11 regions, every one
dated to 3 December; Wednesday's news is named in the DATE CHECK box
instead of being carried.

Bounty: [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203)

## The entry

- `entry.png` — the front page, 1024×1024, drawn in code (no photos, no network)
- `main.py` — the program: copies `entry.png` to `/output/entry.png` (Python 3.13, standard library only)
- `draw_frontpage.py` + `data03.py` — the generator: the 50 stories, the layout, and the drawing code

Run it locally: `python3 draw_frontpage.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
