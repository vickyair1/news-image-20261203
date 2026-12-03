# The World on Thursday — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Sum up 3 December's world news in one image — a broadsheet front
page for Thursday 3 December 2026 built the way a picture editor
reads a day, and built to stay legible at thumbnail size: three
lead stories told big and in pictures (Russian strikes kill at
least 25 across Ukraine and damage the German embassy; South
Korea's Supreme Court upholds 5 years for Kim Keon Hee, 9 in all;
November is the first month above 2C), each with a "why it
matters" line, then twelve more pictured stories — Kim Jong Un
heads home by train, Hormuz and $95.53 oil, Houthi debris on a
Riyadh tower, 20,000+ flooded Gaza tents, 224 dead off Mauritania
(toll disputed), famine warnings "flashing red", the UN on
Lebanon, the Epstein files bill on Trump's desk, the Rajya
Sabha's 850-seat vote, Huang's Megaspeed reversal before the
Senate, Salvadoran troops into Carrefour, and Clipper's flyby
tonight. A navy numbers band, a "still to come today" strip, a
world map pinned to the pictured stories, and 16 further dated
stories complete the page: 31 stories, 12 regions, every one
sourced and dated to 3 December (items from Wed/Tue are
date-noted), with earlier news fenced off in the DATE CHECK box.

Bounty: [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203)

## The entry

- `entry.png` — the front page, 1024×1024, drawn in code (no photos, no network)
- `main.py` — the program: copies `entry.png` to `/output/entry.png` (Python 3.13, standard library only)
- `draw_v4.py` + `data_v4.py` — the generator: the 31 stories, the 15 drawn scenes, the map, and the layout

Run it locally: `python3 draw_v4.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
