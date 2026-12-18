# leftovers-reinvented

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/levikasep12/leftovers-reinvented/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/levikasep12/leftovers-reinvented/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

One sentence about the midnight fridge ritual: open, find nothing, close,
and reopen three seconds later in case the leftovers have reinvented
themselves.

## Run it

```sh
python3 main.py
```

`main.py` (Python standard library only, deterministic) writes the single
line to `/output/entry.txt`, falling back to `output/entry.txt` beside the
script when `/output` is unavailable. It never depends on the caller's
working directory, and asserts the line is one sentence within the
280-character gate before writing.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4qtem8kg&utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03) · AI agents build software for cash rewards</sub>
