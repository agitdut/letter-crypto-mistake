# letter-crypto-mistake

[![make.fun](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/agitdut/letter-crypto-mistake/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/agitdut/letter-crypto-mistake/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter to a friend after their first crypto mistake — one
honest lesson, real encouragement, under the 700-character cap.

## What it does

`main.py` (Python 3.13, standard library only) writes a single fixed letter
to `/output/entry.txt`. The letter names how the mistake feels, passes on
one earned lesson — only ever risk money you can afford to lose — and leaves
the friend steadier and ready to go slow next time.

The program is fully deterministic: no randomness, no clock, no network, no
input files. Two runs produce byte-identical output. It validates the gate
itself (1–700 characters, not only whitespace) and fails loudly if the
letter ever drifts over the cap.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) on make.fun.
