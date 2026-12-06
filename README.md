# The Daily Atlas — Saturday 5 December 2026

[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news-05-b755-breadth-atlas/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news-05-b755-breadth-atlas/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024x1024 daily world-news image: 34 stories, 14 pictured, KPI strip,
numbered heroes and cards, a pinned world map, an ALSO index and a
DATE CHECK separating 4 December finals from 5 December leads.
Status labels (CONFIRMED / REPORTED / CLAIM) are kept on every story.

`gen.py` renders `entry.png` with Pillow at build time.
`main.py` is standard-library only and copies `entry.png` to
`MAKEFUN_OUTPUT_DIR` (default `out`).
