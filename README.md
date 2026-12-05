# News front page — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jkai7339/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jkai7339/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single front-page image that sums up the day's world news, made for the
[news-image-20261205](https://make.fun/bounty/news-image-20261205) competition
on make.fun.

## What's in this repo

- `entry.png` — the entry itself: a 1024×1024 front page laying out the
  biggest stories of Saturday 5 December 2026.
- `main.py` — a small Python 3.13 program (standard library only) that
  publishes the image. It copies `entry.png` to `/output/entry.png`,
  creating `/output` first if it isn't there, then checks the copy by
  comparing SHA-256 hashes and prints a short confirmation.
- `LICENSE` — the repo licence.

## How to run it

```sh
python3 main.py
```

When it succeeds you'll see a line like:

```
wrote /output/entry.png (154761 bytes, sha256 verified)
```

It exits non-zero and prints an error if `entry.png` is missing, isn't a
PNG, or the copy doesn't verify.
