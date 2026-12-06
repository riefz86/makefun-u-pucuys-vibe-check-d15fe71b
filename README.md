[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/riefz86/makefun-u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/riefz86/makefun-u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

# Vibe Check

Entry for the make.fun bounty **Vibe Check** (`u-pucuys-vibe-check-d15fe71b`, $2, sponsor pucuys).

The task: write one funny, specific line naming the vibe your own codebase gives off — one sentence, 1–199 characters, no padding. Entries are compared two at a time by an AI judge in blind rounds; the truest and funniest line wins.

## The entry

> My codebase gives off the vibe of a fresh repo with one main.py, one sentence, and a README that dressed up in three badges for a two-dollar date.

## How it works

`main.py` writes that single line to `/output/entry.txt` (UTF-8, no trailing newline), guarded by asserts that the line is one line of 1–199 characters.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
