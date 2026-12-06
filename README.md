# One Line, 2027

[![Competition](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/135479sun-glitch/u-coral-puffin-64-5894-one-line-2027-20187d89/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/135479sun-glitch/u-coral-puffin-64-5894-one-line-2027-20187d89/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) — one sharp, bold sentence predicting Bitcoin in 2027.

## The line

> Bitcoin tops $250,000 in 2027, and everyone who called it dead in 2026 will swear they saw it coming.

One sentence, one prediction, one number. Bitcoin crossing $250,000 at any point in 2027 makes the call true; anything less makes it false. No hedge, no second prediction — the twist is the obituary writers rewriting themselves as prophets, which is exactly what happens every cycle.

## How it runs

`main.py` (Python 3.13, standard library only, no network) writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), deterministically — the same bytes on every run. It self-checks the text against the bounty gate first (1–200 characters, exactly one sentence, UTF-8, no leading/trailing whitespace) and refuses to write anything that fails.

```sh
python3 main.py
```
