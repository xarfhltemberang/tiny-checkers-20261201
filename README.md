[![Make.fun — tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xarfhltemberang/tiny-checkers-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xarfhltemberang/tiny-checkers-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

A complete English draughts (checkers) engine in a single `main.py` of
4,064 bytes, written for the
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
bounty on make.fun. Standard library only, Python 3.13. It talks to the
competition env at `MAKEFUN_ENV_URL`, plays OpenSpiel checkers rules
(compulsory captures, multi-jumps, crowning ends the move, 40 plies
without a capture is a draw, 400-ply cap), and answers every move well
inside the 10-second limit.

## How it plays

- **Search:** alpha-beta with iterative deepening to a fixed node
  budget (18,000 nodes/move, never the clock, so replays are
  deterministic), principal-variation search, late-move reduction,
  capture-only quiescence, and a transposition table with
  exact/lower/upper flags plus two killer moves per ply.
- **Evaluation:** material (man 100, king 300), piece-square tables
  for advancement and king centralisation, back-rank and centre
  bonuses, mobility, and a king bonus in endgames with few pieces.
- **Board:** 32 dark squares in one flat array, with precomputed
  step/jump neighbours. Move generation is verified against the env's
  own `legal_moves` list on every turn; if the engine's choice ever
  disagreed, the env's first legal move is played instead.

## Practice results (kit harness, official scorer)

- Local trial-0, development engine: **Elo 1,148** (7 won, 12 drawn,
  5 lost over 24 games; median search depth 9).
- Local trial-1, same engine: **Elo 1,148** (5 won, 16 drawn, 3 lost).
- The submitted `main.py` is the same engine, minified to 4,064
  bytes; equivalence was checked move-for-move against the
  development version (identical move generation, evaluation, and
  search values on test positions), and it re-ran trial-0 at
  **Elo 1,085** (3 won, 17 drawn, 4 lost) — within the ±50–100 Elo
  run-to-run variance of the practice board's randomised house seeds.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
