<!-- generated from README.in.md by pipeline/build_site.py; edit that file, not this one -->
# Headroom

An evidence-first NEAR investment thesis about blockspace: how much of NEAR's capacity is used, what gas
burns, and how much paid demand NEAR needs before gas burn cancels new NEAR. Built at NEAR HACKATHON 2026,
track `thesis`. Research, not financial advice.

- **Thesis:** [THESIS.md](THESIS.md): the claim, the model, evidence for, evidence against, and what would change our mind
- **Live dashboard:** https://julianf6at.github.io/headroom/ (the same page as [site/index.html](site/index.html), rebuilt and checked by GitHub Actions on every push): every chart with its query and one plain sentence, plus live tools
- **One command:** `python rebuild.py` rebuilds every number and chart from the raw data and ends with `ALL CHECKS PASS`

![How much paid gas NEAR needs, Tgas per day, log scale](docs/media/ladder.svg)

Demo video: [docs/media/demo.mp4](docs/media/demo.mp4) (about two minutes: the real dashboard with one live read of NEAR mainnet, narrated by an AI voice).

## The problem

NEAR is judged on accounts, transactions and token price. All three are easy to inflate, or they move for
reasons unrelated to use. What makes NEAR's supply sustainable is paid gas: every Tgas burns NEAR. Nobody
had put NEAR's capacity, its paid demand and its issuance on one scale. So nobody could say how much demand
NEAR needs, or whether it can take that demand at today's fees.

## What we found (data to 2026-11-12)

| Finding | Number |
|---|---|
| Share of capacity used, last 30 days | **0.72%** (10.5M of 1.49B Tgas a day) |
| Paid demand NEAR can take before fees start to rise | **70x** today's |
| Blocks priced at the gas floor since launch | **99.89%**; 54 above it since May 2024 |
| New NEAR offset by gas burn, last 30 days | **0.93%** (832 burned vs 89,536 minted a day) |
| Paid gas needed for break-even at the approved 1.6% issuance | **61x** today's, 43% of capacity, under the 50% fee line |
| The same at today's 2.5% | 96x, 67% of capacity, above the fee line |
| Paid gas, change over one year | **-70%** |
| Developer gas rebate ended | block **223,012,337**; burned share of the gas bill 76% to 89% |
| One app's exit, 2 April 2026 (Kaiching) | gas 71% lower, transactions 76% lower, active accounts only 4% |
| Blockspace per $1M swapped on NEAR Intents | 9,350 Tgas (0.83 NEAR burned) |
| Gas of a near.social post (median of 5) | 1.428 Tgas; about 12,097 posts a second would fill NEAR |

**In one line:** capacity is not NEAR's constraint, demand is. At 1.6% issuance NEAR can become
supply-neutral from usage alone, at flat fees, if paid gas grows about 61x. Today
paid gas is shrinking, so the dashboard tracks the one number that would show the thesis starting to work.

## Try it: do X, see Y

Needs Python 3.10+ and nothing else for steps 1 to 6. No keys.

| # | Do | See |
|---|---|---|
| 1 | `git clone https://github.com/Julianf6at/headroom && cd headroom` | `data/raw` already holds every query result, so nothing needs downloading |
| 2 | `python rebuild.py` | Each step printed, then the unit tests, 15 independent checks (`pipeline/verify.py`) and a SHA-256 check of every data file against `data/MANIFEST.json`. It ends with `ALL CHECKS PASS` |
| 3 | Open `site/index.html` in a browser (or `python -m http.server -d site 8000`, then `http://localhost:8000`) | The headline "NEAR is 99.3% empty", four numbers, then the evidence |
| 4 | On the page, press **Read the chain now** | Your browser reads the newest blocks from public NEAR nodes. Shards, live % used, NEAR burned per hour and the gas price appear, with no server of ours involved |
| 5 | Click **The query** under any chart | The exact SQL behind it, and the processing step in `pipeline/analyze.py` |
| 6 | In **The break-even model**, drag "Paid gas, times today" to the right | Capacity used, NEAR burned and the share of new NEAR offset change. Near 61x the verdict reads "Break-even" |
| 7 | In **Will it fit?**, pick the preset "A near.social post" or paste any transaction hash and its signer, then press **Measure it** | Its real gas, read live from a NEAR node, and your load as a share of NEAR, of one shard, and in NEAR burned a day |
| 8 | In the same section, press **Copy post** | A `#headroom` post with your load, ready to publish on near.social from your own account |
| 9 | Scroll to **Declared demand, from near.social** | Every `#headroom` post read live from near.social, each author checked on chain, and the declared loads added up |
| 10 | `python -m pipeline.social report` | Today's reading as a near.social post with a hash of the data, plus the NEAR CLI command to publish it. Nothing is sent |
| 11 | `python rebuild.py --fresh` | Downloads the keyless data again (RPC, prices, Intents volume, near.social). With `BQ_PROJECT` in `.env` it also re-runs the BigQuery SQL (about 98 GB, inside the free tier) |

## How it works

```
sql/*.sql ──BigQuery──▶ data/raw/bigquery/*.csv ─┐
NEAR RPC (protocol rules, example tx) ─▶ data/raw/rpc/ ─┤
DefiLlama (price, Intents volume) ──▶ data/raw/prices, intents ─┼─▶ pipeline/analyze.py ─▶ data/derived/numbers.json
near.social indexer (#headroom) ──▶ data/raw/social/ ─┘                                      │
                                                     pipeline/build_site.py ◀────────────────┘
                                                       ├─▶ site/index.html (charts + queries + live tools)
                                                       └─▶ THESIS.md, README.md (numbers filled in)
pipeline/verify.py recomputes the headline numbers from the raw CSVs with separate code.
```

- **Blockspace** comes from every chunk since July 2020 (`chunks.gas_used`, `chunks.gas_limit`).
- **Burn and mint** come from the change in `blocks.total_supply` between consecutive blocks. Falls are
  burns; rises at the first block of an epoch are new NEAR. Nothing is computed from a fee formula.
- **Rules** (developer rebate, issuance cap) are read from NEAR's protocol config at specific blocks on an
  archival node, so the date of each change is a block height, not a news report.
- **Live tools** call public RPC endpoints, `api2.near.social` and DefiLlama from the reader's browser.

## near.social

near.social is used two ways, and both are optional for the reader:

1. **Reading:** the dashboard lists every post tagged `#headroom`. It parses lines like
   `load: 500,000 tx/day x 8 Tgas`, checks each author's account on a NEAR node (contract deployed,
   balance), and adds the declared loads up against the break-even target. Declared demand is shown next to
   measured demand and never mixed into it.
2. **Writing:** the calculator drafts the post, and `python -m pipeline.social report|pledge` prints the post
   and the FastData command (`__fastdata_kv` on the account `social`) to publish it from your own account.
   This project never signs or sends anything.

## Repository map

| Path | What it is |
|---|---|
| `THESIS.md` | The thesis (generated from `THESIS.in.md`) |
| `site/index.html` | The dashboard, one self-contained file |
| `sql/` | Every BigQuery query (01 to 07), each filtered on `block_date` |
| `pipeline/run_bigquery.py` | Runs the SQL with a byte cap per query; `--dry-run` prints the cost first |
| `pipeline/fetch_rpc.py` | Protocol rules at chosen blocks, with a binary search for the rebate's last block; live burn sample |
| `pipeline/fetch_examples.py` | Measures the calculator presets from real transactions |
| `pipeline/fetch_prices.py`, `pipeline/fetch_intents.py` | DefiLlama price and NEAR Intents volume; optional Intents Explorer API cross-check |
| `pipeline/social.py` | near.social: fetch `#headroom`, parse loads, draft posts |
| `pipeline/analyze.py` | Every published number (`data/derived/numbers.json`) |
| `pipeline/verify.py` | Independent recalculation |
| `data/labels.json` | How accounts are grouped into apps |
| `data/MANIFEST.json` | SHA-256 of every raw and derived file, checked by `rebuild.py` |
| `deployment.json` | The public repository and dashboard links, shown on the dashboard once filled in |
| `tests/` | Unit tests (standard library `unittest`) |
| `video/` | How the demo video was made: `script.py` (lines from the numbers), `make_voice.py`, `make_film.py` |
| `docs/media/demo.mp4` | The demo video (real dashboard, one real live click, AI voice narration with Kokoro, disclosed on the end card) |

## Limits

Everything the data cannot say is listed in [THESIS.md](THESIS.md#what-the-data-cannot-tell-us). In short,
the project does not separate people from bots, does not measure NEAR Intents fees or buybacks, cannot see
private activity, and takes capacity as it is today.

## Built with

Python standard library. `google-cloud-bigquery` is used only for re-running SQL. The demo video uses `imageio-ffmpeg`
and Kokoro (`kokoro-onnx`, an open-weights text-to-speech model that runs locally) for the narration. Fonts are Inter and JetBrains Mono from Google Fonts. The code was written with an AI
coding assistant (Claude Code) during the hackathon window. All code is new; there is no pre-hackathon
baseline. MIT licence.
