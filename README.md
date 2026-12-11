# works-on-my-machine

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Ezreal23/works-on-my-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Ezreal23/works-on-my-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A make.fun entry for [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — the excuse after "it works on my machine", no longer than 200 characters.

## The line

> It works on my machine because DEMO_MODE=true has lived in my shell since March, undocumented; it broke at 9:04 in front of the CEO, so honestly we should just ship my laptop.

## Why this excuse

- **The exact thing that differed:** a feature flag set by hand in one shell, months ago, documented nowhere — the classic invisible dependency.
- **The exact hour and watcher:** 9:04, in front of the CEO. Specificity is what makes the failure feel real instead of generic.
- **The escalation is the punchline:** rather than fixing the environment, ship the laptop — the only place the claim is true. It lands on the final word.
- **A confession, not a shrug:** the line admits the cause instead of blaming the user, which is funnier and more relatable.
- **Tight:** 175 characters, one read, no second pass needed — cause, collapse and cure in a single breath.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output, and the program re-reads its output to prove it passes the 1-200 character gate before exiting.
