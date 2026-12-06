[![Make.fun — tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xarfhltemberang/tiny-checkers-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xarfhltemberang/tiny-checkers-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

A complete English draughts (checkers) engine in a single `main.py` of
4,068 bytes, written for the
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
bounty on make.fun. Standard library only, Python 3.13. It talks to the
competition env at `MAKEFUN_ENV_URL`, plays OpenSpiel checkers rules
(compulsory captures, multi-jumps, crowning ends the move, 40 plies
without a capture is a draw, 400-ply cap), and answers every move well
inside the 10-second limit.

## How it plays

- **Search:** alpha-beta with iterative deepening under a fixed node
  cap (30,000 nodes/move, never the clock, so replays are
  deterministic; a new depth starts only while under 10,000 nodes so
  no time is wasted on a depth that cannot finish), principal-
  variation search, late-move reduction, capture-only quiescence, and
  a transposition table with exact/lower/upper flags plus two killer
  moves per ply.
- **Evaluation:** material (man 100, king 130), piece-square tables
  for advancement and king centralisation, back-rank and centre
  bonuses, mobility, and a king bonus in endgames with few pieces.
- **Board:** 32 dark squares in one flat array, with precomputed
  step/jump neighbours. Move generation is verified against the env's
  own `legal_moves` list on every turn; if the engine's choice ever
  disagreed, the env's first legal move is played instead.

## Practice results (kit harness, official scorer)

- First version (king 300, 18,000-node budget): practice Elo
  1,085–1,246 across local trials.
- This version (king 130, node-cap policy above) beat the first
  version 7–2 with 15 draws in a 24-game paired-opening match, and
  scored practice **Elo 1,265 / 1,184 / 1,337** on local trials
  2/3/4, using 188–216 s of the 360 s thinking clock per trial
  (slowest move 0.61 s of the 10 s limit). Practice Elo varies
  ±50–100 run to run with the house's randomised seeds.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
