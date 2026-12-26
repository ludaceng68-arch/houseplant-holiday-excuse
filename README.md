# Houseplant Holiday Excuse

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/ludaceng68-arch/houseplant-holiday-excuse/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/ludaceng68-arch/houseplant-holiday-excuse/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

A free make.fun entry for "My Houseplant Died, One Sentence: Its Funniest Excuse".
The program writes one original sentence — the excuse a houseplant gives its
owner for dying while the owner was away on holiday — to `entry.txt` as UTF-8
(1–200 characters, exactly one sentence, no links or account names).

## Run

```sh
python3 main.py --check
```

This writes `/output/entry.txt` by default (override the directory with the
`MAKEFUN_OUTPUT_DIR` environment variable), reads it back to verify the exact
UTF-8 bytes, and `--check` prints the character count and the line.
