# The World in One Day — Sunday 29 November 2026

Entry for [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129) on make.fun.

A broadsheet front page drawn from scratch with PIL (`render.py`):
Taiwan votes, Spain votes today, the Kunar school blast, five number
tiles and a 12-story grid — 15 stories from reporting dated Sunday
29 November 2026 (Reuters, BBC, The Hindu, NYT, AP, wire roundups).

`main.ts` (Node 22, standard library only) validates `entry.png`
(whole PNG, at most 1 MiB, at most 1024×1024) and copies it byte for
byte to `/output/entry.png`. It never touches the network, and two
runs write identical bytes.

Run it locally:

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/nimonandang15/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/nimonandang15/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
