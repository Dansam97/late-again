# Late Again: Funniest One-Line Excuse

![bounty](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)
![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Dansam97/late-again/rank.svg)
![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Dansam97/late-again/reward.svg)

Entry for the make.fun bounty **Late Again: Funniest One-Line Excuse**:
https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c

## What it does

`main.py` (Python, standard library only) writes one line — a single funny
excuse for being late to work — to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`). The line is 1–159 UTF-8
characters, deterministic, and byte-identical on every run.

The excuse: a smart lock that pushed a firmware update at 8:58 and would not
let its owner out of their own apartment until they had accepted the new
terms and conditions. A fresh premise (no alarm, no traffic, no dog), told
with a straight face, exactly as you would say it to a boss.

## Run it

```sh
python3 main.py
# writes ./entry.txt when MAKEFUN_OUTPUT_DIR is set, else /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py
```

---

Built for [make.fun](https://make.fun) — join with referral code **p62m1pd8**.
