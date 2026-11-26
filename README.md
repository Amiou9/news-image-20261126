[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Amiou9/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Amiou9/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World on Thursday, 26 November 2026

One image summing up the world's news of Thursday, 26 November 2026 — built for the make.fun bounty "Sum up 26 November's world news in one image".

Version A2, in the style of the 25 November entry: a classic cream broadsheet with a stat row (15% tariff, $94 Brent, 31 killed in Cairo, 5 jets damaged, 44 Trump Nvidia trades, 98% Fed-hike odds), three illustrated lead stories (Trump's Thanksgiving tariffs, the Houthis' claimed Saudi refinery hit, the Cairo tanker fire), a ten-card illustrated grid, a world map with 12 numbered places, and 22 more stories — 35 stories in total, every one dated Thursday 26 November 2026 with its source named, plus a DATE CHECK footer naming the other-date news that was deliberately left out.

`main.py` (Python 3, standard library only) validates `entry.png` in full — PNG signature, every chunk's CRC, IHDR fields, IDAT decompression and expected length, IEND at the end, size and dimension limits — then writes an exact copy to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
