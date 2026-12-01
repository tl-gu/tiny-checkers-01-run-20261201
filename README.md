[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tl-gu/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tl-gu/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — 4KB English checkers engine

A deterministic 8×8 English checkers (draughts) engine in a single 4,064-byte
`main.py`, Python 3.13 standard library only, for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- Bitboard move generation with compulsory captures and multi-jumps
- Negamax alpha-beta with iterative deepening to a fixed 16,000-node budget,
  transposition table (with ply-correct mate scores), killer moves, late-move
  reductions on late quiet moves, and quiescence that also searches crowning
  quiet moves
- Evaluation: material (man 100, king 130), piece-square tables, trade term
- Knows the 40-ply no-capture draw rule; fully deterministic (no clock, no
  unseeded randomness); no model calls

It talks to the trial env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and plays
each game to the end.
