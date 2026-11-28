# NEAR Thesis: an investment case you can re-run

A long-term investment thesis for NEAR, built for the **Investment Thesis** track (`thesis`) of [NEAR HACKATHON](https://nearhackathon.com). Every number in [THESIS.md](THESIS.md) is computed from public, keyless data by the scripts in this repo, and a check fails if the thesis and the data disagree.

**The thesis in five lines**

1. NEAR's long-term case is NEAR Intents, not the L1: Intents did $32.9B of swaps in the last 365 days, 7.3x the year before, #18 of 1,157 DEX protocols on DefiLlama.
2. Its fees are real ($5.99M in 30 days) and since 2026-02-23 NEAR's share buys NEAR on the open market: a $21.9M-a-year run rate.
3. NEAR halved its maximum inflation from 5% to 2.5% onchain (read from RPC before and after; supply growth fell from 4.9% to 2.5% a year).
4. Against it: the L1 has shrunk (62,933 daily active accounts, 3.1% of peak), DeFi TVL is flat, Intents is ~93% of NEAR's DEX volume, and the buyback covers only 19.8% of new NEAR while the token trades at 205x it.
5. So holding NEAR is an option on Intents growing about 5x at today's take rate; six falsification tripwires say each quarter whether that is getting closer.

(These figures are from the snapshot fetched 2026-11-12; [THESIS.md](THESIS.md) and the dashboard always show the numbers in `data/`.)

**The dashboard** (`make serve`, then http://localhost:8000/dashboard/):

![Headline tiles and D1, NEAR Intents swap volume per month](docs/shots/1-headline.jpg)

![D2 to D7: fees and NEAR's share, new NEAR per day after the inflation cut, daily active accounts, daily transactions, DeFi TVL and stablecoins, volume per $1 of market cap](docs/shots/2-charts.jpg)

![D9 the buyback at higher volume, D10 weekly commits to NEAR's core repos](docs/shots/3-buyback.jpg)

![D11 the six falsification tripwires and their state](docs/shots/4-tripwires.jpg)

## Try it

Requirements: Python 3.9 or newer and `make`. **Nothing to install**: the pipeline uses only the Python standard library, and the dashboard is plain HTML, CSS and SVG with no libraries and no build step.

| Do this | See this |
|---|---|
| `make check` | Offline, on the committed data snapshot: unit tests, then 7 groups of checks ending in `check: passed (0 failures, 0 warnings)` and the six tripwires. |
| `make serve`, then open http://localhost:8000/dashboard/ | The dashboard: 8 headline tiles and charts D1 to D11, each with its finding and its data file. |
| Open `dashboard/index.html` directly in a browser | The same dashboard, read from `dashboard/data.js` (a copy of `data/` made by `make build`). |
| `make all` | Fetches every source again (about 2 minutes, rate limits respected), rebuilds `data/`, re-renders `THESIS.md`, runs the checks. Expect `fetch: 49 ok, 0 failed` and `check: passed`. |
| `make build` | Same as `make all` without the network: rebuild from `data/raw/`. |

Without `make`:

```sh
python3 scripts/fetch.py            # network: data/raw/*.json + data/raw/_manifest.json
python3 scripts/build.py            # data/*.csv + data/metrics.json
python3 scripts/render_thesis.py    # THESIS.md from THESIS.template.md
python3 scripts/check.py            # verification + data/tripwires.json
python3 scripts/bundle_dashboard.py # dashboard/data.js
python3 -m unittest discover -s tests
python3 -m http.server 8000         # then http://localhost:8000/dashboard/
```

## What `make check` verifies

1. Every source in `data/raw/_manifest.json` was fetched; failures are listed with their error.
2. Each data file exists, parses and has the expected columns.
3. Each of the ~180 metrics in `data/metrics.json` cites raw files that exist.
4. `THESIS.md` is byte-for-byte `THESIS.template.md` rendered with `data/metrics.json`: every number in the thesis is the number in the data.
5. The template has no hand-typed numbers: anything numeric outside a `{{metric}}` placeholder fails the check (years, section numbers and window lengths such as "30 days" excepted).
6. Headline metrics (Intents 30-day volume, fees and buybacks, lifetime volume, supply growth, total stake, market cap / fees, buyback coverage, RUNE's multiple) are recomputed independently from the CSVs.
7. The six falsification tripwires from THESIS.md section 5 are evaluated and written to `data/tripwires.json`; they report and do not fail the check.

After a fresh `make all` the numbers move with the data and the thesis is re-rendered. The sentences around them were written against the 2026-11-12 snapshot; the tripwires are how the repo says when the story no longer fits the data.

## How it works

```
scripts/fetch.py           public APIs  -> data/raw/*.json (+ _manifest.json: url, fetched_at, status)
scripts/build.py           data/raw     -> data/*.csv, data/metrics.json (value, display, sources, how)
scripts/render_thesis.py   THESIS.template.md + data/metrics.json -> THESIS.md
scripts/check.py           verification -> data/tripwires.json
scripts/bundle_dashboard.py data/       -> dashboard/data.js (for file:// use)
dashboard/index.html, app.js            charts from ../data/ (plain SVG)
tests/test_pipeline.py                  unit tests of formatting, windows, correlation, rendering
```

Only complete UTC days are used: a data point dated on or after the day it was fetched is dropped. Windows ("last 30 days", "last 365 days") end on the last complete day in each series.

## Data sources

All public and keyless. Fetch times are in `data/raw/_manifest.json`.

| Source | Endpoint(s) | Used for | Files |
|---|---|---|---|
| DefiLlama | `api.llama.fi/summary/dexs/near-intents`, `/summary/fees/near-intents?dataType=dailyFees,dailyRevenue,dailyHoldersRevenue` | Intents volume, gross fees, NEAR revenue, buybacks | `intents_daily.csv`, `intents_monthly.csv` |
| DefiLlama | `/v2/historicalChainTvl/Near`, `stablecoins.llama.fi/stablecoincharts/Near`, `/overview/fees/Near`, `/overview/dexs/Near`, `/v2/chains` | NEAR TVL, stablecoins, app fees, DEX volume, TVL rank | `near_defi_daily.csv` |
| DefiLlama | `/overview/fees`, `/overview/dexs`, `/overview/{fees,dexs}/{chain}` | DEX ranking, L1 and app fees of 7 comparable chains, THORChain and Chainflip | `dex_rank_30d.csv`, `comparables_*.csv` |
| CoinGecko public API | `/api/v3/coins/near`, `/api/v3/coins/markets` | NEAR price, supply, market cap, FDV; peers' market caps | `metrics.json` |
| NearBlocks public API | `api.nearblocks.io/v1/charts`, `/v1/stats`, `/v1/account/{intents.near,v1.signer}` (+`/txns/count`) | daily txns, active and new accounts, L1 fees, total supply, price; contract activity | `near_daily.csv` |
| NEAR RPC | `rpc.mainnet.near.org`: `EXPERIMENTAL_protocol_config`, `validators`, `block`, `view_account`; `archival-rpc.mainnet.fastnear.com` for block 170,000,000 | inflation rate now and before the change, stake, total supply, buyback wallet balance | `validators.csv`, `revenue_wallets.csv` |
| NEAR Intents 1Click API | `1click.chaindefuser.com/v0/tokens` | assets and chains Intents can swap | `oneclick_chains.csv` |
| GitHub REST API | `/repos/{near/nearcore, near/intents, near/mpc, nearai/cloud-api, near/near-api-js}/stats/participation` | weekly commits, last 52 weeks | `github_*.csv` |

The revenue wallets (`buybacks.multisignature.near`, `fefundsadmin.sputnik-dao.near`, `1csfundsadmin.sputnik-dao.near`) are the ones listed on https://revenue.near.org. DefiLlama's methodology for NEAR Intents states that its revenue figures reconcile with that page and with the onchain buyback, and that bought NEAR is not burned.

### What was tried and not used

- **NEAR Intents Explorer API**: needs a partner JWT, so it is not keyless. Without it, the per-asset and per-route mix of Intents volume is unknown here; THESIS.md says so.
- **NEAR BigQuery public dataset**: queries are billed to the caller's Google Cloud project, so it is not keyless. NearBlocks' daily series is used instead.
- **revenue.near.org**: renders its figures in the browser; the repo uses DefiLlama's series, which state they reconcile with it, plus RPC for the wallet balance.
- **NearBlocks `multichain_txns`** (Chain Signatures activity): the field is empty or zero in every row, so it is not used; the lifetime transaction count of `v1.signer` is used instead.
- **GitHub `stats/commit_activity`** for `near/nearcore`: kept answering 202 (still computing); `stats/participation` gives the same weekly counts and is used for every repo.
- **NEAR AI usage**: no public, keyless usage metric was found, so no claim is made about NEAR AI adoption; only `nearai/cloud-api` commit activity is shown.
- **Dune dashboards** need an API key and are not used.

If a source fails on a later run, `fetch.py` records the error and keeps the last good file, `check.py` prints a warning naming it, and any metric that cannot be computed is listed under `missing` in `data/metrics.json` (and `render_thesis.py` refuses to render a thesis that needs it).

## Repository layout

```
THESIS.md               the thesis (generated; edit THESIS.template.md)
THESIS.template.md      the thesis with {{metric}} placeholders
dashboard/              index.html, app.js, data.js (generated)
data/raw/               fetched responses + _manifest.json
data/*.csv, metrics.json, tripwires.json   derived data
scripts/                fetch, build, render_thesis, check, bundle_dashboard
tests/                  unit tests
Makefile, LICENSE (MIT)
```

## Hackathon notes

- Event: NEAR HACKATHON, track **Investment Thesis** (`thesis`). Built during the hackathon window as a new repository; there is no pre-hackathon code.
- Team: Arpit Singh Bhatia (solo).
- Libraries: none. Python standard library only; the dashboard uses no third-party code.

### Other project by the same author

Per rule Q-015 (one person, two independent projects, each README names the other): Arpit Singh Bhatia also submitted **Glyf × NEAR**, https://github.com/The-x-35/glyf (branch `near-hackathon`), the NEAR integration of Glyf, an AI keyboard. The two projects are independent and share no code.

Tools: the pipeline uses only the Python 3 standard library, and the dashboard draws its charts as plain SVG with no library. The code and the first drafts of the write-up were produced with AI coding assistants (Claude Code) and reviewed by the author; every number comes from the fetched data, never from the assistant.

## License

MIT, see [LICENSE](LICENSE). Data belongs to its sources (DefiLlama, CoinGecko, NearBlocks, NEAR RPC, GitHub, NEAR Intents); this repo stores fetched copies for reproducibility.
