[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dickiyudi/makefun-news-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dickiyudi/makefun-news-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Picture — 5 December 2026

A newspaper front page that sums up Saturday 5 December 2026 in one image.

`main.py` draws the front page of THE DAILY GLOBE with Pillow: a navy
masthead naming the day, six stories from five continents, and a
"The Day in Numbers" panel. It writes `entry.png` (1024x1024) next to
itself, or to `$MAKEFUN_OUTPUT_DIR` when set. The drawing is fully
deterministic: no network, no clock, no randomness. Running it twice
produces a byte-identical `entry.png`.

## The six stories

1. **Pakistan** — Gunmen seize 30 hostages at the Reko Diq copper-gold
   mine in Balochistan; five killed, two Australians among those held.
2. **Gulf of Oman** — Two tankers catch fire off the UAE coast after
   attacks near the Strait of Hormuz.
3. **China** — A lorry fire in a Fujian expressway tunnel kills 26.
4. **Russia** — An explosion at the Sarov nuclear weapons research
   centre kills five.
5. **Strait of Hormuz** — A US F-16 crashes near the strait; its pilot
   is rescued by a US drone boat off Oman.
6. **The Gambia** — Voters go to the polls as President Barrow seeks a
   third term.

## Run

```text
python3 main.py
```
