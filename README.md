# The World in One Picture — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ALENSALIM/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ALENSALIM/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page that sums up Friday 4 December 2026 in a single
image, drawn entirely in code with Python PIL — no photographs, no network,
no copyrighted images.

The lead story is Kyiv's day of mourning for the 13 civilians killed in
Russian strikes on 2–3 December, illustrated with a half-mast flag, candles
and the city skyline. Inside: Kim Jong Un's return home after his first
state visit to China in 44 years, the US jobs report due today ahead of the
Fed's December meeting, India's women's reservation bills, Nvidia's Senate
grilling, the strongest El Niño on record, and an In Brief strip covering
Sudan, the Horn of Africa, Turkey, chess, the Riemann Hypothesis, Nepal and
diplomacy.

## Run it

```sh
python3 draw.py   # renders entry.png (1024x1024, at most 1 MiB)
python3 main.py   # copies entry.png to $OUTPUT_DIR (default /output) and verifies it
```

## Layout

Newsprint-cream paper, black ink, one red accent for kickers and rules, deep
blue used only inside the lead illustration. Masthead nameplate and dateline
at the top; lead story with a large drawn illustration; a two-column row
(Kim, US jobs); a three-column row (India, Nvidia, El Niño); an In Brief
strip; and a footer. Every headline is measured against its column and
wrapped or shrunk so nothing is clipped, and every paragraph is wrapped to
its column width.

## Licence

MIT — see [LICENSE](LICENSE).

Built for the [make.fun](https://make.fun/r/hdce547j) bounty
`news-image-20261204`.
