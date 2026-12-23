# Your Houseplant Writes Your Performance Review

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/txwhoyy/houseplant-review-422/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/txwhoyy/houseplant-review-422/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

One appraisal line from a neglected houseplant: a 2/5 rating, a watering
date, an 11-day Lisbon abandonment, a fake fern promoted to the sunny
sill, and the review filed from behind the radiator.

## Run

Requires Python 3 (standard library only):

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` collapses stray whitespace, validates that the appraisal is a
single UTF-8 line of 1–200 characters, creates `/output` if needed, and
writes the line atomically to `/output/entry.txt`.

## Referral

make.fun referral code: `g586rfkm`
