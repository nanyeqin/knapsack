[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nanyeqin/knapsack/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nanyeqin/knapsack/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# knapsack

Exact 0/1 knapsack solver for [make.fun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313). Per case, after dropping items heavier than the capacity and items of value 0: if every usable item fits, the answer is the sum of values; otherwise the solver picks the cheapest exact method the case allows — DP over capacities, DP over values, meet in the middle (with both halves dominance-pruned), or a dominance-pruned Pareto frontier as a safety net. All four are exact; nothing here is a heuristic. The two DPs use slice assignment with list comprehensions over zipped slices, which is much faster than an explicit per-cell Python loop.

## Run

```sh
python3 main.py
```

Python 3.13, standard library only. Reads the batch from `/input/<id>.in` and writes answers to `/output/<id>.out`.

## Verification

All 4 public examples in the kit pass byte-identically (ex1-brief, ex2-brief, ex3-edges, p1-practice), and the solver matches the pre-revision version exactly on 340 random differential cases (300 small cases with N up to 20, 40 large-weight cases with N up to 30) plus 100 direct meet-in-the-middle comparisons. After the linear-merge Pareto revision: 289 further small-capacity cases match a naive DP exactly, and the Pareto frontier agrees with meet-in-the-middle on 120 large-weight cases (N 25–40, W = 10^12).
