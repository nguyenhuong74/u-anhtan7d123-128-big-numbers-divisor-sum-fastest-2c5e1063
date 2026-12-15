# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/nguyenhuong74/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/nguyenhuong74/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Reads up to 128 integers below 2^62 from the single file in `/input`
(`MAKEFUN_INPUT_DIR` when set) and writes each one's sum of positive
divisors, sigma(X), to the matching file in `/output`
(`MAKEFUN_OUTPUT_DIR` when set), one exact integer per line.

## Algorithm

Each X is factored, then sigma is the product over prime powers of
`(p^(e+1) - 1) / (p - 1)`, computed in exact integer arithmetic:

- Trial division by the primes below 1000, skipped entirely when one
  gcd against their product shows none of them can divide X.
- Deterministic Miller-Rabin for n < 2^64 using the known seven-base
  set, so pseudoprimes and Carmichael numbers are judged correctly.
- Perfect squares are factored through their root (exponents doubled).
- Remaining composites are split with Pollard's rho in Brent's form,
  gcd batched every 128 steps, trying `x^2 + c` for c = 1, 2, ... so a
  cycle that closes without a factor restarts with the next constant.
- Duplicate inputs are answered from a cache.

Standard library only; run as `python3 -P -s main.py`.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
