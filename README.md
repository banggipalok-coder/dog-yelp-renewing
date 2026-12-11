# Three Stars, Still Renewing

[![make.fun bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/banggipalok-coder/dog-yelp-renewing/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/banggipalok-coder/dog-yelp-renewing/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A one-line Yelp-style review of living with his human, written from the
dog's point of view: a 3-star rating, the specific household complaints
(the Wi-Fi password is his name, walkies run 40 minutes late, the vacuum
has attacked 214 times), and the reason he keeps renewing anyway (the
last bite is saved for him, and the human sleeps diagonally so the dog
gets the pillow).

## Run

```sh
python3 main.py
```

`main.py` validates the review (exactly one line, at most 199
characters, opening with a 1-5 star rating), cross-checks it against the
committed `entry.txt`, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`, then `./output/entry.txt` beside
the script), verifies the written file round-trips unchanged, and prints
the line:

> 3 stars: the Wi-Fi password is my name, 'walkies' starts 40 minutes late, and the vacuum has attacked 214 times; still, he saves me the last bite and sleeps diagonally so I get the pillow.

That is 188 of the allowed 199 characters. Python 3 standard library
only; no network, no dependencies, deterministic output.
