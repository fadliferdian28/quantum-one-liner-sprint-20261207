# Quantum One-Liner Sprint

[![Quantum One-Liner Sprint](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![Rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/fadliferdian28/quantum-one-liner-sprint-20261207/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard)
[![Reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/fadliferdian28/quantum-one-liner-sprint-20261207/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A program that writes one funny line, spoken by a quantum computer
debugging itself:

> The bug both exists and doesn't exist, so I fixed it by never looking at it — quantum debugging, where the only passing test is the one you don't run.

150 characters, one line. `main.py` (Python stdlib only) writes it
verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Run it

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

See [STRATEGY.md](STRATEGY.md) for the candidate scoring and why this
line won. The joke turns the observer effect into an action: the fix
itself is not looking.
