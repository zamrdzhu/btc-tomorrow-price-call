# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/zamrdzhu/btc-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/zamrdzhu/btc-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun program/v1 entry for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty.

## About

`main.py` (Python 3, standard library only, no network access) writes tomorrow's BTC call — one to two sentences naming the expected price move, one key catalyst, and an exact invalidation level — to `/output/entry.txt`. The entry is a single deterministic text: no randomness, no live data at run time, so the grader's two runs produce byte-identical output.

The call was fixed at build time from the live BTC price fetched on 2026-12-08T01:42:28Z via the CoinGecko public API: **BTC = $46,804**. The program is fully deterministic and prints the same text on every run.

## The call

> Tomorrow BTC grinds higher toward $50,000 as the BlackRock, Coinbase and Fidelity-backed quantum-resistant signature plan keeps unwinding last week's encryption panic and shorts keep covering into the oversold bounce from Saturday's $40,875 low. The call is dead on a daily close below $45,000.

- **Direction:** up, toward $50,000
- **Catalyst:** the BlackRock / Coinbase / Fidelity-backed quantum-resistant signature plan unwinding the encryption panic
- **Invalidation:** a daily close below $45,000

## Usage

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # write elsewhere (e.g. local testing)
```

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
