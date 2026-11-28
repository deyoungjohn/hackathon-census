# NEAR Investment Thesis — a data-backed case

A reproducible, evidence-first investment thesis for **NEAR**, built for the
[NEAR HACKATHON](https://nearhackathon.com) **Investment Thesis** track.

The thesis is judged on the evidence, not the conviction. So this repo contains no opinions without a
number behind them: two small standard-library Python scripts pull public on-chain and market data, and a
generator turns those snapshots into the thesis. Every figure in the thesis is traceable to a committed
snapshot under `data/raw/`, so a judge can audit or re-run the whole chain of reasoning.

## What it does

`thesis.md` makes one falsifiable claim: **NEAR's token has de-rated against the capital actually settled
on the chain.** The token is down ~84% from its all-time high and ~28% over the last 30 days, while the
recorded deposited capital grew ~5x over the last 82 days. A falling price against rising on-chain value is
the definition of a de-rating — and historically where the asymmetry sits.

The analysis is deliberately honest about its own limits. It states which series it uses (a
bridge-scoped TVL series, not the chain's whole TVL), discloses that the official historical endpoint
returns all-zero rows, and includes a bear case that spells out what would falsify the thesis.

## How to try it

```bash
python3 scripts/fetch_data.py   # pulls fresh public snapshots into data/raw/  (no API key)
python3 scripts/analyze.py      # recomputes every number into thesis.md
```

Then open `thesis.md`. No network beyond two public endpoints (`api.llama.fi`, `api.coingecko.com`).
No install step, no dependencies — standard library only.

**Reproducibility check:** because the raw snapshots are committed, re-running `analyze.py` against the
committed data reproduces the exact numbers in `thesis.md` byte for byte, even if the live APIs change.
Re-running `fetch_data.py` first pulls fresh data and shows whether the thesis still holds.

## The evidence at a glance

| Metric | Value |
|---|---|
| NEAR price | $3.34 |
| Market cap | $4.38B (rank #22) |
| Change from ATH | -83.6% |
| 30-day price change | -28.2% |
| Total NEAR chain TVL | ~$158.8M (rank #21 of 423 chains) |
| Recorded TVL growth (82 days) | 5.12x ($8.8M → $45.2M) |
| Market cap / TVL | ~27.6x on total chain TVL |

## Repository layout

```
scripts/fetch_data.py   # pulls public snapshots into data/raw/ (DefiLlama + CoinGecko)
scripts/analyze.py      # computes every number and generates thesis.md
data/raw/               # committed snapshots — the audit trail for every figure
thesis.md               # the generated investment thesis
```

## Track & data sources

Investment Thesis track. Data: DefiLlama (`api.llama.fi`, `stablecoins.llama.fi`) and CoinGecko public
APIs. No proprietary data, no paid feeds.

## License

MIT — see [LICENSE](LICENSE).
