# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/renprayoga/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/renprayoga/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sigma(X) for up to 128 integers below 2^62. Small factors are stripped
with primorial-chunk gcds (primes below 1000 grouped under 2^62, one gcd
per chunk), primality is the deterministic 7-base Miller-Rabin test for
numbers below 2^64, and remaining composites are split with Pollard-Brent
(batched gcd every 128 steps, a fresh polynomial constant whenever a
cycle closes without a factor). Perfect squares factor their root once,
repeated inputs are cached, and sigma is the exact product of
(p^(e+1) - 1) / (p - 1) terms in Python integers.

## Run it

```sh
python3 main.py
```

Reads the single `/input/<id>.in` (N, then N integers) and writes one
divisor sum per line to `/output/<id>.out`. With no `/input` file it
reads standard input and writes standard output for local testing.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
