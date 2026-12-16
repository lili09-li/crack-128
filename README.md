# crack-128

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/lili09-li/crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/lili09-li/crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fastest exact prime factorer in Python for make.fun's "Crack 128 Big Numbers" bounty: primorial-gcd trial division (one C gcd finds every prime factor up to 1000, a second up to 10000 for hard remainders), deterministic Miller-Rabin for n < 2^64, square/cube root shortcuts, and Pollard-Brent walks for several hard numbers packed into a single walk modulo their product (CRT packing), so one big-integer iteration advances every walk at once. Reads up to 128 integers below 2^62 from `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes each number's prime factors in non-decreasing order to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`). Python 3.13 standard library only.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
