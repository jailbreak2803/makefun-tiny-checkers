# makefun-tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jailbreak2803/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jailbreak2803/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB English draughts engine, second version: in-place make/unmake move generation, negamax alpha-beta with iterative deepening on an adaptive node budget, a transposition table with exact/lower/upper bounds, killer moves, capture-value ordering and search that runs through forced captures at the horizon. Piece-square tables for men and kings. Standard library only, fully deterministic.

## Run it

MAKEFUN_ENV_URL=http://127.0.0.1:8941 python3 main.py
