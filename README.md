# The Sunday Globe — Sunday 6 December 2026 in One Image

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dian566/news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dian566/news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) on make.fun.

A newspaper front page summing up the world news of Sunday 6 December 2026:
one clear lead story plus five smaller stories, each with its own drawn scene,
a short headline, a sentence or two of sourced fact, and its source and date.

**Stories on the page**

| Story | Source |
| --- | --- |
| F-16 down near the Strait of Hormuz — pilot saved by drone boat | CBS News · The Wall Street Journal · U.S. Central Command |
| Gambia votes as Barrow seeks a third term | Reuters · AP |
| Gunmen seize hostages at the Reko Diq mine, Pakistan | AP · Reuters |
| Tunnel fire in China kills 26 | CCTV · Xinhua |
| Trump names Mike Waltz press secretary | CNN · USA Today |
| John Bolton gets six months in prison | WSJ · CNN |

**How it works**

- `render.py` draws the 1024×1024 front page with Pillow (system Liberation
  fonts only) and writes `entry.png`. All news is embedded in the script; the
  program never fetches anything.
- `main.ts` (Node 22, TypeScript run as-is) checks `entry.png` is a whole PNG
  inside the gate (≤ 1024×1024, ≤ 1 MiB, IEND present) and writes it to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
