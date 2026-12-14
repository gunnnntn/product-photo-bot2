# product-photo-bot2

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/gunnnntn/product-photo-bot2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/gunnnntn/product-photo-bot2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula":
https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b

## What it does

`main.py` (Python 3, standard library only) writes the entry text — one
reusable fill-in studio product-photo prompt formula plus one filled
example — to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when the
variable is not set). Before writing, it asserts the kit limits: under
120 words and 1–780 characters, and prints the measured counts.

## Run

```sh
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Design notes

See [strategy.md](strategy.md) for the candidate brainstorm, the
critique of each angle against the judging criteria, and why the final
measured studio-lock formula was chosen.
