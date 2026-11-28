# Usage Before Price? An evidence-first NEAR investment thesis

**NEAR HACKATHON 2026 · Track: Investment Thesis (`thesis`) · Team size: 1 · License: MIT**

This repository tests one claim with reproducible public data: *does cross-chain volume through **NEAR Intents** lead real NEAR network usage better than the NEAR token price does?* It rebuilds every number and chart with one command and reports the result even when it is a null.

**Result (snapshot 2026-11-01): not supported.**
- Intents volume grew about 600× since January 2025, and its fees are now about 32× NEAR's base-layer gas fees.
- Over the same period, daily active accounts fell 92% and transactions fell 90%.
- At weekly frequency, neither Intents volume nor price leads usage (all Bonferroni p ≥ 0.65), and Intents volume does not lead BTC-adjusted NEAR returns.
- Full reasoning: **[THESIS.md](THESIS.md)**. Dashboard: **`site/index.html`**.

## Try it (do X → see Y)
| Step | Do | You should see |
|---|---|---|
| 1 | `git clone <repo> && cd near-usage-before-price` | The files listed below |
| 2 | `./run.sh` (needs Python ≥ 3.11; creates `.venv` from `requirements-lock.txt`; offline after install) | `snapshot OK: 6 files…`, then `done -> open site/index.html` |
| 3 | Open `site/index.html` in a browser | 6 charts, each with the query behind it and one sentence taken from `results/results.json` |
| 4 | `cat results/results.json \| python3 -m json.tool \| grep -A3 verdict` | `"H1_intents_leads_usage_better_than_price": false` in both windows |
| 5 | Optional: `./run.sh --refresh` | Fresh API pulls (no keys needed); every number is recomputed on the new data |

Running `./run.sh` twice on the committed snapshot gives byte-identical `results/results.json`. A `Makefile` with the same targets (`make all`, `make refresh`) is included for systems that have `make`.

## Method
1. **Data** (`src/fetch.py`): raw API responses are saved as JSON under `data/raw/`, with sha256 hashes in `MANIFEST.json`. `src/verify_snapshot.py` checks them before every run.
2. **Daily panel** (`src/build_dataset.py`, output `data/processed/daily.csv`): the most recent day of each source is dropped, because the APIs publish partial days.
3. **Tests** (`src/analysis.py`):
   - All on weekly (W-SUN) log-changes, complete weeks only.
   - Main window: 2025-01-19 → 2026-10-25 (93 weeks). Robustness window: from 2025-06-15 (72 weeks).
   - Cross-correlation at lags −4…+4, with Fisher-z 95% confidence intervals.
   - Granger causality (F-test, lags 1–4, Bonferroni ×4).
   - Expanding-window one-step-ahead out-of-sample forecasts with a Diebold–Mariano test.
   - NEAR returns adjusted for BTC beta.
   - Decision rules are written in the code (`RULES`) and in THESIS.md §1.
4. **Charts and dashboard** (`src/charts.py`, `src/site.py`): chart titles and captions are generated from the results, so they can't drift from the numbers.

## Data sources (free, no API keys)
| Source | Endpoint | Used for |
|---|---|---|
| NearBlocks | `https://api.nearblocks.io/v1/charts` | Daily txns, active/new accounts, gas fees (USD), NEAR price, market cap (since 2020-07-21) |
| DefiLlama | `https://api.llama.fi/summary/dexs/near-intents` | NEAR Intents daily volume (since 2024-12-10) |
| DefiLlama | `https://api.llama.fi/summary/fees/near-intents?dataType=dailyFees` | NEAR Intents daily fees |
| DefiLlama | `https://api.llama.fi/v2/historicalChainTvl/Near` | NEAR chain TVL (context) |
| DefiLlama coins | `https://coins.llama.fi/chart/coingecko:bitcoin` | BTC daily price (market-beta control) |
| CoinGecko | `/api/v3/coins/near/market_chart?days=365` | Cross-check of NearBlocks' NEAR price |

## How NEAR fits
The project is an analysis of NEAR itself. It measures **NEAR Intents**, NEAR's cross-chain settlement layer and its fastest-growing product, against NEAR mainnet activity and the NEAR token. It asks whether Intents can anchor a long-term, data-backed investment case. No contract is deployed and no transactions are signed. The track asks for on-chain analytics, dashboards and reproducible models, and the rules state that no particular integration is required (HACKATHON.md Q-011).

## Results and limitations
See [THESIS.md](THESIS.md) §2–§6.
- **Short history:** 93 weeks.
- **Chain-wide proxies:** the account and transaction counts are chain-wide, not per user.
- **Structural break:** NEAR's transaction series has a step change in April 2026.
- **No per-user Intents data:** that needs BigQuery or an Intents Explorer JWT.

## Repository layout
```
run.sh / Makefile         one-command rebuild
src/fetch.py              public API downloads -> data/raw/ + MANIFEST.json
src/verify_snapshot.py    sha256 check of the raw snapshot
src/build_dataset.py      -> data/processed/daily.csv
src/analysis.py           tests + pre-registered decision rules -> results/results.json, results/monthly.csv
src/charts.py             -> site/charts/*.png
src/site.py               -> site/index.html (static dashboard)
THESIS.md                 claim, evidence for/against, what would change my mind, limitations
demo/SCRIPT.md            84 s demo narration script (timed to the video)
demo/make_video.py        rebuilds demo/build/demo.mp4 from the charts (needs ffmpeg; output is gitignored)
```

## Hackathon disclosures
- **Built during the hackathon window.** All code was written on/after 2026-11-01 for NEAR HACKATHON. There is no pre-hackathon baseline (Q-001, Q-004).
- **AI assistance and libraries (Q-005):**
  - The code and text were drafted with an AI coding assistant and reviewed by the team lead.
  - Libraries: pandas, numpy, scipy, statsmodels, matplotlib, requests (versions pinned in `requirements.txt` / `requirements-lock.txt`).
  - Data: NearBlocks, DefiLlama, CoinGecko.
- **Other projects (Q-015):** none. This is the only project submitted by this team.
- **Secrets:** no keys or secrets are used or committed.
- **Not investment advice.**
