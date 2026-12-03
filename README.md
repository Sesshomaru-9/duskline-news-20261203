# Duskline News — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Sesshomaru-9/duskline-news-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Sesshomaru-9/duskline-news-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world news of Thursday 3 December
2026 in one image, for make.fun's `news-image-20261203` bounty.

Lead story: Congress passes the second Epstein Files Transparency Act —
the Senate by unanimous consent, a day after the House voted 419–4 —
and the bill now sits on President Trump's desk. Also: India's Lok Sabha
passes the Delimitation Bill, Russian strikes hit Kyiv and damage the
British ambassador's residence, more than 100 feared dead as a migrant
boat capsizes off Mauritania, a California storm kills at least one,
Brent crude tops $96 on Hormuz shipping fears, and Gukesh ends his
losing run in the World Chess Championship final.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG)
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to the
output directory, checking its size and sha256 on the way. The image
itself is drawn by `draw.py` (build-time only, uses Pillow) from the
day's reported news.

## License

MIT — see LICENSE.
