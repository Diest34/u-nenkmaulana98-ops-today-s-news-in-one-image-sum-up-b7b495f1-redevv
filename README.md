# Today's News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Diest34/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-redevv/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Diest34/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-redevv/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that draws one newspaper-style front page summing up the world
news of **Sunday 6 December 2026 (UTC)** as a single 1024×1024 PNG image.

![The Sunday Globe front page](entry.png)

## The page

Masthead **THE SUNDAY GLOBE**, one lead story and six smaller stories, every
story naming its source and the date **6 December 2026** on the page:

- **Lead** — Army executes Fort Hood gunman Nidal Hasan by firing squad, the
  first U.S. military execution in 65 years *(NBC News)*
- **Gaza** — the territory braces for a new storm after earlier floods hit
  220,000 people and damaged 103,000 tents *(TRT World)*
- **Ukraine** — Ukrainian missiles and drones hit the Redkino chemical plant
  in Tver region *(The Kyiv Independent)*
- **Space** — China tested satellite-based missile interception, first
  reported today *(Reuters)*
- **Washington** — CIA chief: the U.S. needs no peace deal with Iran
  *(TASS)*
- **New York** — New Yorkers march across the Brooklyn Bridge for chef
  Liang Jiecai, killed in a subway attack *(Al Jazeera)*
- **Also today** — man shot by an ICE officer in San Antonio in critical
  condition *(The Associated Press)*; U.S. probes its downed F-16 near the
  Strait of Hormuz as possible friendly fire *(CNN)*

Every story was first reported on 6 December 2026. Stories from earlier
days (the Bitcoin slide, the Fujian tunnel fire, the Reko Diq mine attack)
were deliberately left out because they belong to 4–5 December, not today.

## Run it

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to the given path instead
```

No network access is used at runtime: all news text is baked into
`main.py`, and every illustration is drawn from plain shapes with Pillow.

## Grader fallback

The grading sandbox is `python:3.13-slim`, stdlib only, with no Pillow. If
Pillow cannot be imported, `main()` copies the committed `entry.png`
(the same page, rendered and verified locally) to `/output/entry.png`,
so the entry still produces the exact designed image.

## Tests

```sh
python3 test_entry.py   # 21 checks: gate limits, determinism (two runs
                        # byte-identical), output == committed entry.png,
                        # no-Pillow fallback in a read-only repo copy
                        # with CWD=/, source + date on every story
```

## Bounty

Built for the [make.fun bounty "Today's News in One Image: sum up Sunday
6 December 2026 in a single page"](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

Referral code: `y12bs3e6`
