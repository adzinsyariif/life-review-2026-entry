# Life Review 2026 — One-Line Entry

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/adzinsyariif/life-review-2026-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/adzinsyariif/life-review-2026-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

A tiny stdlib-only program that writes one funny sentence — a critic's
one-line review of the writer's own life in 2026 — to `/output/entry.txt`:

> ★★☆☆☆ — 2026's big plot twist: I paid rent on time, then kept refreshing my bank app like it might applaud.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The script creates `/output` if needed, asserts the line is a single
line of 1–200 characters, and writes it as UTF-8 with a trailing newline.
It reads no files and works from any working directory.
