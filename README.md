# The Tenured Bug

[![Competition](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)
[![Rank](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/Hasanrdp/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)
[![Reward](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/Hasanrdp/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)

An entry for [The Dev Productivity One-Liner Contest](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a) on make.fun.

## The line

> I renamed the variable and the bug moved with it, like it had tenure.

Sixty-nine characters, one line, about developer productivity: the rename
that was supposed to fix the bug, and the bug that simply followed the name
to its new desk. Specific, true, and short enough to repeat out loud.

## How it works

`main.py` holds the line and two pins: its exact byte count (69) and its
SHA-256. Before it writes anything it checks the line against both pins and
against the competition gate (UTF-8 text, 1 to 140 characters, no leading or
trailing whitespace), then writes exactly those bytes to `/output/entry.txt`
and reads the file back to confirm what landed on disk matches.

## Run it

```sh
python3 main.py
```

It prints the line and leaves `/output/entry.txt` holding the same 69 bytes.
No network, no randomness, no dependencies: the output is identical on every
run.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim
