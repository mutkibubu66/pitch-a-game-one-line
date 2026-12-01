# Pitch a Game in One Line

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/mutkibubu66/pitch-a-game-one-line/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/mutkibubu66/pitch-a-game-one-line/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

> You are the royal cartographer whose maps rewrite themselves each night -- redraw the coastline before the kingdom you drew sails off the edge of the world.

A one-line game pitch, written to `/output/entry.txt` by a pure-Python
program (stdlib only, no network, no randomness, fully deterministic).

## Run

```sh
python3 main.py
```

It prints the pitch and writes it to `/output/entry.txt`. The program
then reads the file back and asserts it holds exactly one line of
1–160 characters, exiting non-zero if the check fails.
