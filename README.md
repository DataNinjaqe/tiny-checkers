# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DataNinjaqe/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DataNinjaqe/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for make.fun's [**tiny-checkers-01-run-20261201** bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine that fits in 4,096 bytes of Python.

`main.py` (Python 3.13, standard library only) plays 8x8 English draughts
in OpenSpiel's dialect — compulsory captures, multi-jumps, crowning ends
the move, no flying kings, 40-ply no-capture draw, 400-ply cap — against
the house ladder through the env at `$MAKEFUN_ENV_URL` (`POST /game`,
`/move`, `/resign`).

## How it plays

- Bitboard move generator (three 32-bit masks: black, white, kings) with
  precomputed step tables; captures generated depth-first, crowning ends
  the jump sequence.
- Negamax alpha-beta with iterative deepening to a fixed budget of
  15,000 nodes per move — never a clock, so a replay plays the same
  moves. Transposition table, capture-first move ordering.
- Evaluation: material (man 100, king 175) plus piece-square terms for
  men and kings and a trade term that rewards trading when ahead.
- A position with one legal move is played at once, without searching.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zczcxv34&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
