# The World in One Day — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vickyair1/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Sum up 3 December's world news in one image — a broadsheet front page
for Thursday 3 December 2026 built the way a picture editor reads a
day: three lead stories told big and in pictures (Kyiv's daylight
strikes hit the German embassy, 25 dead; 224 die in a boat off
Mauritania, 171 saved; Kim ends his Beijing visit), each with a
"why it matters" line, then ten more pictured stories — the UN on
Lebanon, Hormuz and $96 oil, Nvidia's 12 hours before Congress,
Niger State, South Kivu, Zaporizhzhia, Israel's coalition race,
Rassvet, Clipper's flyby tonight, and the Supreme Court on rifle
bans. A numbers strip, the day's timeline, a world map pinned to
the pictured stories, and 31 further dated stories complete the
page: 44 stories, 10 regions, every one sourced and dated to
3 December, with earlier news fenced off in the DATE CHECK box.

Bounty: [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203)

## The entry

- `entry.png` — the front page, 1024×1024, drawn in code (no photos, no network)
- `main.py` — the program: copies `entry.png` to `/output/entry.png` (Python 3.13, standard library only)
- `draw_v2.py` + `data_v2.py` — the generator: the 44 stories, the 13 drawn scenes, the map, and the layout

Run it locally: `python3 draw_v2.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
