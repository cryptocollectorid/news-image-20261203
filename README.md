# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/cryptocollectorid/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/cryptocollectorid/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up the world news of Thursday 3 December 2026 in a single 1024×1024 image: Kim Jong Un's first state visit to China in 15 years, the deaths of Warren Buffett (96) and Michael Caine (93), the Alaska 7.5 quake, the UN war-crimes findings on Lebanon, the US immigration suspension, and Brent crude above $96 — plus a ticker of five more stories from the day. All news text is embedded in the repo, the image is rendered deterministically, and the program runs with no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This copies `entry.png` to `out/entry.png`. To re-render the image from its embedded news data, run `python3 render.py` (requires Pillow and the DejaVu fonts; it writes `entry.png` deterministically).

---

<sub>Entered on [make.fun](https://make.fun/?ref=1mxzsqmr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
