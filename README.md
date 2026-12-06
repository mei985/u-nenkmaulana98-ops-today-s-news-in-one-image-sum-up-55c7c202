# The World in One Page — Monday 7 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/mei985/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/mei985/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A one-page world-news front page for **Monday 7 December 2026**, drawn
entirely from scratch with Pillow — no external images, no stock photos,
no AI-generated imagery. Every headline is summarised from real reporting
published 5–7 December 2026 (Associated Press, Reuters, NBC News, Bureau
of Labor Statistics, Congo Health Ministry, The Guardian).

## What's on the page

- **Lead:** Gadi Eisenkot's midnight deadline to form an Israeli government
  and end the Netanyahu era — after the 27 October election gave no bloc a
  majority, he was still short of the 61 seats needed in the 120-seat Knesset.
- **The World in Brief (6 stories):** the Gaza strike on Hamas military
  chief Nafez Sabih; the U.S. F-16 down near the Strait of Hormuz; Warren
  Buffett laid to rest in Omaha at 96; Congo Ebola deaths passing 6,000;
  the U.S. shutdown clock ticking toward 11 December; the Fed set to raise
  rates at its 8–9 December meeting.
- **Also Today:** Gambia votes, the Saudi coalition's response to the
  Houthis, Schumer not seeking re-election in 2028, the Bank of Japan set
  to lift rates, Le Pen meets Meloni, and the Bondi Beach arrest.

## Files

- `entry.png` — the finished front page (1024×1024 RGB).
- `draw_frontpage.py` — the Pillow script that renders the page from
  scratch; run it to regenerate `entry.png` deterministically.
- `main.py` — the program entrypoint. It copies the pre-rendered
  `entry.png` into the output directory (`$MAKEFUN_OUTPUT_DIR`, else
  `/output`, else `./output`), so the output is byte-identical on every run.
- `LICENSE` — MIT.

## Run

```sh
python3 draw_frontpage.py   # regenerate entry.png
python3 main.py             # copy entry.png to the output directory
```

Made for the make.fun bounty
[Today's News in One Image: sum up Monday 7 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202).

Try make.fun yourself: https://make.fun/?ref=wq4fb2eh&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202
