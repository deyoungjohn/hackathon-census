# Statistical Arbitrage / Pair Trading Screener

An end-to-end quant project that identifies pairs of stocks whose prices
historically move together, statistically validates whether that relationship
is meaningful (correlation vs. cointegration), and builds a screener that
ranks candidate pairs for a mean-reversion trading strategy — with a
walk-forward backtest to evaluate the resulting strategy.

Built incrementally as a learning project. Status: **in progress**.

## Project Status

- [x] Part 1 — Market data pipeline (`python/data_loader.py`)
- [ ] Part 2 — Database schema (MySQL)
- [ ] Part 3 — Data preprocessing
- [ ] Part 4 — Returns & distribution analysis
- [ ] Part 5 — Correlation matrix
- [ ] Part 6 — C++ acceleration + benchmarking
- [ ] Part 7 — DSA/OOP structuring
- [ ] Part 8 — Cointegration / stationarity testing (ADF, Engle-Granger)
- [ ] Part 9 — Spread & hedge ratio estimation
- [ ] Part 10 — Trading signals (z-score mean reversion)
- [ ] Part 11 — Walk-forward backtesting
- [ ] Part 12 — Backtest performance metrics
- [ ] Part 13 — Pair scoring / ranking screener
- [ ] Part 14 — Visualizations

## Tech Stack

Python, C++ (via pybind11), Pandas, NumPy, SciPy, statsmodels, scikit-learn,
MySQL, yfinance, Matplotlib.

## Known Limitations (documented deliberately, not oversights)

- **Survivorship bias**: the stock universe (`TICKER_UNIVERSE` in
  `data_loader.py`) is a static, hardcoded list of ~70 large-cap, liquid US
  stocks chosen *today*. Any company that was in this size/liquidity range
  historically but has since been delisted, acquired, or gone bankrupt is
  excluded. This biases backtest results upward. A production system would
  use a point-in-time constituent list; that data is generally paywalled.
- **Adjusted Close** is used throughout for return calculations (not raw
  Close) to avoid fake return spikes from stock splits and dividends.
- **Transaction costs / slippage**: backtest results (once built) will
  clearly label whatever cost assumptions are used rather than presenting
  raw returns as executable.

## Setup

```bash
pip install -r requirements.txt
```

## Usage (so far)

```bash
python python/data_loader.py
```

Runs a smoke test fetching OHLCV data for `AAPL, MSFT, KO, PEP` (2020–2025)
via `yfinance` and prints shape / head / tail / null counts to verify the
pipeline before scaling to the full ~70-ticker universe.

## Repository Structure

```
statistical-arbitrage-pair-trading/
├── data/           # local data cache (gitignored)
├── sql/            # schema + queries
├── python/         # core pipeline modules
│   └── data_loader.py
├── cpp/            # C++ correlation acceleration (pybind11)
├── notebooks/       # exploratory analysis
├── tests/
├── requirements.txt
└── README.md
```
