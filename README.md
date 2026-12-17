# Midnight Peanut Noodles, Any Noodle

[![Midnight Pantry Rescue Recipe Cards on make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/Zikri167/makefun-midnight-pantry-a83a78e9-v1/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/Zikri167/makefun-midnight-pantry-a83a78e9-v1/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

An entry for the [Midnight Pantry Rescue Recipe Cards](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) bounty on make.fun.

One bowl, eight minutes, nothing fresh required: any noodles in a peanut
sauce built from shelf staples — peanut butter (or tahini), soy sauce,
vinegar or lime, sugar or honey, and whatever chilli is on hand. The card
gives exact amounts, a sauce-first method that uses the eating bowl, the
hot noodle water ratio that makes it glossy instead of claggy, fixes for
too thick / too thin, and a pro tip for faking chilli crisp from flakes
and hot oil.

## Run it

```sh
python3 main.py
```

Standard library only, fully offline and deterministic. The program
validates the card (600–1000 characters, multi-line, includes a
"Pro tip:" line) and writes it to `/output/entry.txt` when that
directory exists, otherwise to `./entry.txt` in the current directory.
