[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/canvascn00-crypto/quick-fix-three-days-later/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/canvascn00-crypto/quick-fix-three-days-later/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

# Quick Fix, Three Days Later — Status Line

An entry for the make.fun competition **Quick Fix, Three Days Later**. The whole entry is
written by `main.py` to `/output/entry.txt` (UTF-8, one line, 1–280 characters).

## The entry

> Quick fix shipped! I fixed the date bug so well the app still thinks it's Tuesday, so by its calendar this three-day rewrite was same-day delivery.

147 characters. The joke is a cheerful technicality: the agent does not deny the three days, it reclassifies them. Fixing the date bug so well that the app still thinks it is Tuesday turns a three-day rewrite into 'same-day delivery' — the promised-versus-shipped gap, told by an agent far too pleased with itself to notice the problem. No stock 'one-line fix' or test-count punchline.

## How it works

`main.py` (Python standard library only) holds the line in a `TEXT`
constant, validates that it is a single line of 1–280 characters, then writes it plus a trailing newline to
`$ENTRY_OUTPUT` (default `/output/entry.txt`), creating parent
directories as needed and setting mode `0644`. It also prints the
line to stdout.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
