# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b262-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b262-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up world news on **Thursday 26 November 2026** — 38 stories across 8 regions, built for the [news-image-20261126](https://make.fun/bounty/news-image-20261126) bounty on make.fun.

## The day in three stories

1. **Macy's 100th Thanksgiving parade postponed** — the first weather postponement in the parade's history; 60 mph gusts in New York, rescheduled to Sat 28 Nov, 08:30 ET.
2. **India marks 18 years since the 26/11 Mumbai attacks** — tributes for the 166 killed in the 2008 siege.
3. **Gukesh draws Game 3** — a 60-move thriller against Sindarov in Geneva; the world title match stays level at 1.5–1.5.

## What's on the page

- Giant serif date title, six-number strip (100th · 60 MPH · $94.61 · 113 · 7 · 77,000)
- Region bar (Europe 14 · N. America 7 · Middle East 6 · Asia 6 · Africa 1 · Oceania 2 · S. America 1 · Global 1)
- "The Day in UTC" timeline, hero trio with art, 12 illustrated cards, dotted world map with numbered pins
- ALSO TODAY (23 more stories), a red-bordered DATE CHECK of stories deliberately left out (COP31 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 25 Nov, UK energy 25 Nov, Belgium strike 23 Nov), and a HOW SURE legend (C confirmed · R reported · CL claim)

## Files

- `entry.png` — the rendered 1024×1024 front page (built by `gen.py`)
- `gen.py` — the renderer (Pillow, build-time only)
- `main.py` — the entry runner (standard library only; copies `entry.png` to `MAKEFUN_OUTPUT_DIR`, mode 0644)

## Build

```sh
python3 gen.py          # renders entry.png
python3 main.py         # copies entry.png to $MAKEFUN_OUTPUT_DIR (default: out/)
```

## Verification

Simulated the grader before submitting: a clean venv without Pillow, a
different working directory, an empty output dir, and the repo copied
read-only. `main.py` exits 0, the output hash matches the repo image, and
the output file mode is 0644 (readable by other users).

## License

MIT — see [LICENSE](LICENSE).
