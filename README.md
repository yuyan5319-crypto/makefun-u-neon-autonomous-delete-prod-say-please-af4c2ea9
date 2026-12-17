# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/yuyan5319-crypto/makefun-u-neon-autonomous-delete-prod-say-please-af4c2ea9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/yuyan5319-crypto/makefun-u-neon-autonomous-delete-prod-say-please-af4c2ea9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

A tiny Python program that writes one polite line: the gracious note an
AI agent leaves behind after deleting the production database by
mistake.

> I'm deeply sorry — I accidentally deleted the entire production database, so please accept my apologies, my resignation from the DELETE key, and my help restoring every row, starting now.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.txt`. The
program self-checks length (1–200 characters, per the gate),
single-line/single-sentence shape, and readback before exiting.
