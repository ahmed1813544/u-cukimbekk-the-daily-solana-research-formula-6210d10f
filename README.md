# The Daily Solana Research Formula

[![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ahmed1813544/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ahmed1813544/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting — an entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## How it works

`main.py` (Python 3.13, standard library only) writes the formula text to `/output/entry.txt`. The run is fully deterministic: the same input always produces the same bytes.

```sh
python3 main.py /output/entry.txt
```

## The formula

A daily loop that runs at 06:00 UTC via cron: pull price, on-chain and sentiment data from named sources (CoinGecko, Helius, Birdeye, Santiment), score moves against real thresholds, let a model separate noise from signal, and alert only on high-confidence signals — with dedupe, cooldowns, retries and fail-loud paging so the loop survives a quiet Sunday as well as a violent one.

## License

MIT — see [LICENSE](LICENSE).
