# FlowMap Solana

<p align="center">
  <a href="https://github.com/nazmiefearmutcu0/flowmap-solana/actions/workflows/ci.yml"><img src="https://github.com/nazmiefearmutcu0/flowmap-solana/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/orca%20·%20meteora%20·%20raydium-openbook%20%26%20pumpswap%20%26%20phoenix-6%20venue%20adapters-green.svg" alt="Six venue adapters">
  <img src="https://img.shields.io/badge/API%20key-not%20required-success.svg" alt="No API key required">
</p>

**A real-time liquidity intelligence terminal for Solana DEX pools.** FlowMap
Solana reads pool accounts straight from Solana RPC, decodes resting liquidity
tick by tick, and renders it as a live, honest stream — price, two-sided depth
bands, a Bookmap-style time × price heatmap, server-computed signals and feed
health — in a zero-build browser terminal.

**No API key, no backend service, no build step.** The default tier polls a
public RPC every few seconds; with an optional key it upgrades to a WebSocket
`accountSubscribe` stream (base64+zstd, `confirmed` commitment).

```sh
python ui/dashboard.py        # → open http://127.0.0.1:8790
```

<p align="center">
  <img src="docs/screenshots/v7/terminal-day.png" width="86%" alt="FlowMap Solana terminal, paper theme: price chart, mirrored liquidity bands, liquidity heatmap, watchlist, current-band ladder, feed metrics">
</p>

## Stocklana: the liquidity terminal for tokenized equities

Tokenized stocks (**Backed xStocks** — SPYx, NVDAx, TSLAx, AAPLx, QQQx, GLDx,
MSTRx…) trade 24/7 on the same Solana DEXes FlowMap already reads, and this
repo tracks them for real — not as a mock:

```powershell
.\demo\xstocks\run-xstocks-demo.ps1              # Raydium set (default)
.\demo\xstocks\run-xstocks-demo.ps1 -Venue orca  # Orca set
```

`demo/xstocks/xstocks.json` pins **16 verified xStock mints and 32 live
pools** (surveyed via DexPaprika, decoded against mainnet RPC). Flagship
pools: TSLAx/USDC on Raydium CLMM (~$2.1M TVL), SPYx/USDC (the S&P 500
itself), NVDAx, AAPLx, QQQx. Two things make it stock-specific rather than
generic crypto tooling:

- **Token-2022 native.** xStock mints carry extension bytes (the TSLAx mint
  is a 678-byte Token-2022 account). The SPL base-layer decoders were fixed
  and regression-tested for this — previously *every* xStock pool failed to
  decode. See [docs/STOCKLANA.md](docs/STOCKLANA.md) for the full story.
- **A live NYSE session chip.** The topbar names the current US equity
  session (pre-market / open / after-hours / closed), with rule-computed
  holidays, observed dates and 13:00 early closes — DST-aware — right next to
  the 24/7 on-chain liquidity it streams.

The one-line pitch: **what does AAPLx liquidity do at 3am while Wall Street
sleeps?** No brokerage app answers it; FlowMap answers it continuously.
Submission write-up: [SUBMISSION.md](SUBMISSION.md) ·
[docs/STOCKLANA.md](docs/STOCKLANA.md).

## Why

Solana DEX traders can see price, but not liquidity. Centralised venues ship
resting-liquidity heatmaps, DOM ladders and time & sales as standard tooling; on
Solana the pools publish tick-level data, but aggregators render it as a static
"right now" histogram with no time axis — the most informative dimension is
missing. FlowMap Solana folds on-chain liquidity into a live stream: depth you
can watch move, signals that interpret the move, and loud gap markers whenever
the data cannot be trusted.

## What you get

**The terminal** — a vanilla-JS canvas app served on `http://127.0.0.1:8790`
(no bundler, no node runtime):

- **Liquidity heatmap** — Bookmap-style time × price intensity grid built from
  the streamed samples; per-band profile columns when the profile ring covers
  the visible window, otherwise the band-aggregated fallback — the panel header
  always names the mode actually on screen. Minimap for drag-to-pan, 128 price
  bands, hue = side dominance, alpha = intensity.
- **Mirrored liquidity bands** — ask above / bid below mid with the price
  overlaid and amber gap markers where the stream had a hole.
- **Price chart** — crosshair tooltips, window selector (2M / 10M / 1H / ALL,
  keys 1–4), replay scrubber with bookmarks, window-aware H/L readout.
- **Depth views** — current-band ladder with hatched prints and a bid/ask
  imbalance gauge, cumulative depth profile, **LP WALLS** board with wall
  persistence ages, and a wall formed/broken **timeline lane** (click a tick →
  replay jumps there).
- **Flow & tape** — NET FLOW panel (per-flow bars + cumulative CVD from vault
  deltas), swap tape with side/amount/`≈$` estimate (opt-in deep tier), event
  log, session stats (peak liquidity, walls f/b, realized vol).
- **Signals & alerts** — order-flow events computed server-side: sweeps, wall
  form/break (classified *vanished* vs *consumed*), imbalance flips, absorption,
  liquidity pulls, iceberg refills, post-sweep hold/revert and z-anomalies —
  events, never intent; sortable/filterable signal table with
  distance-from-price; threshold alert rules with cooldowns; Web Audio beep and
  desktop notifications (fire while the tab is hidden); webhook fan-out and a
  Prometheus `/api/metrics` endpoint.
- **Multi-venue compare** — run Orca, Meteora and Raydium side by side and the
  VENUE COMPARE panel puts each venue's own depth, largest wall, CVD, TX/MIN
  and price in one row per venue — compared, never merged.
- **Comfort** — first-visit welcome card + 9-step spotlight tour, per-panel "i"
  help popovers, Ctrl+K/⌘K command palette, panel visibility & density menus,
  three themes (Paper / Midnight / Swiss, `T` cycles), PNG & CSV export,
  keyboard-friendly, print stylesheet.

<p align="center">
  <img src="docs/screenshots/v7/heatmap-day.png" width="49%" alt="Liquidity heatmap with per-band profiles, LP walls, venue compare, net flow">
  <img src="docs/screenshots/v7/terminal-night.png" width="49%" alt="Midnight theme: same terminal, dark">
  <img src="docs/screenshots/v7/onboarding-welcome.png" width="49%" alt="First-visit welcome card">
  <img src="docs/screenshots/v7/onboarding-tour.png" width="49%" alt="9-step spotlight tour">
</p>

**The feed** (`python -m flowmap_server.feeds.solana_feed`, headless JSON
lines) — pure-`struct` decoders for **Orca Whirlpools, Meteora DLMM, Raydium
CLMM, OpenBook v2, PumpSwap and Phoenix** (no anchorpy, no IDL codegen), a
keyless poll tier and an optional keyed WebSocket tier, health-ranked **RPC
failover**, swap-cadence counting, TVL-ranked **auto pool discovery**, and an
opt-in **deep swaps tier** that parses real swap fills from transaction deltas
(bounded, rate-limited, pausable).

**Honesty guarantees.** Numbers are never invented:

- amounts go **fail-closed `null`** when a mint fails to decode (wrong numbers
  are worse than absent numbers),
- `GapMarkerEvent` fires whenever the stream cannot honestly produce a band —
  coverage holes, tick-array discontinuities, RPC failures — and the UI paints
  the gap instead of papering over it,
- absent data renders as an em-dash, never a fabricated zero; every estimated
  value stays labelled (`≈$`, `≈POC`),
- `/api/health` derives `feed_state` (`boot/live/stale/degraded/outage`) and
  persisted tails never count as "live".

## Screenshots

All captures are from the **live mainnet dashboard** (SOL/USDC) and are
committed with the releases they illustrate. More angles live in
[`docs/screenshots/`](docs/screenshots/README.md).

The classic day/night pair (v5 captures):

<p align="center">
  <img src="docs/screenshots/v5/dashboard-day.png" width="48%" alt="Day theme (v5 capture): price chart, mirrored liquidity bands, heatmap, alerts panel">
  <img src="docs/screenshots/v5/dashboard-night.png" width="48%" alt="Night theme (v5 capture): same terminal, dark">
</p>

Latest views (2026-09-12, Orca + Meteora/Raydium peer topology):

| | |
|---|---|
| <img src="docs/screenshots/v7/heatmap-night.png" width="100%" alt="Night heatmap, walls, venue compare"/> | <img src="docs/screenshots/v7/panels-night.png" width="100%" alt="Night panels: LP walls, venue compare, net flow, event log"/> |
| <img src="docs/screenshots/v7/terminal-swiss.png" width="100%" alt="Swiss theme at 1366×768"/> | <img src="docs/screenshots/v7/tape-day.png" width="100%" alt="Event log, alerts, safety panel, swap tape"/> |

## Quickstart

```sh
git clone https://github.com/nazmiefearmutcu0/flowmap-solana
cd flowmap-solana
pip install -e .            # Python 3.12+
```

```sh
python ui/dashboard.py      # full dashboard → http://127.0.0.1:8790
```

```sh
python -m flowmap_server.feeds.solana_feed     # or: headless JSON-lines feed
```

Windows shortcuts: `ui\run-dashboard.bat` (dashboard) and `run-feed.bat`
(self-bootstrapping feed). The default pool is the SOL/USDC Orca Whirlpool; see
[Configuration](docs/CONFIG.md) for pools, venues, RPC endpoints and every
other knob.

### Venues side by side

```bat
powershell -ExecutionPolicy Bypass -File scripts\run-venues.ps1
```

Boots Orca Whirlpools (primary, :8790), Meteora DLMM (:8792) and Raydium CLMM
(:8796) on their SOL/USDC pools and wires the VENUE COMPARE panel. The launcher
is idempotent (recognizes its own instances, never touches foreign processes),
and `scripts/watchdog.ps1` can supervise the fleet (`-Install` makes it a logon
scheduled task; `-CheckOnly` previews verdicts).

| Venue | Dashboard | WebSocket | Pool (SOL/USDC) |
|---|---|---|---|
| Orca Whirlpools (primary) | `http://127.0.0.1:8790` | `8791` | `Czfq3x…44zE` |
| Meteora DLMM (peer) | `http://127.0.0.1:8792` | `8793` | `5rCf1D…HAS6` |
| Raydium CLMM (peer) | `http://127.0.0.1:8796` | `8797` | `3ucNos…msUx` |

## Architecture

```
                Solana mainnet RPC
                  │  getMultipleAccounts        (keyless poll tier)
                  │  accountSubscribe base64+zstd (keyed tick tier)
                  ▼
   feeds/solana.py ──── pure-`struct` decoders, one adapter per venue:
   (decoders)           Orca Whirlpools · Meteora DLMM · Raydium CLMM ·
                        OpenBook v2 · PumpSwap · Phoenix
                        accounts → depth (tick arrays / bins / order book)
                  ▼
   feeds/solana_feed.py ──── tier selection (poll ↔ tick), staleness watchdog,
   (feed)                    health-ranked RPC failover, swap-cadence + opt-in
                             deep-swap workers; emits:
                             DepthEvent | GapMarkerEvent | StatusEvent | swap
                  ▼
   ui/dashboard.py ──── single-process fan-out: USD enrichment (decimals from
   (dashboard)          the pool's own mint accounts — never guessed), per-pool
                        history rings, NaN quarantine, signal engine + alert
                        rules, restart-proof persistence, drop-oldest queues
                  ├──── HTTP :8790   static UI (whitelist) + REST API
                  │                  /api/pools · /api/history · /api/signals
                  │                  /api/export · /api/health · /api/alerts
                  │                  /api/metrics (Prometheus)
                  └──── WS   :8791   hello → history_chunk* → depth/gap/
                                     status/signal/swap/heartbeat
                  ▼
   browser client — vanilla JS canvas, zero build (themed through the
   canvas-palette.js shim): price · bands · heatmap + minimap · depth profile ·
   LP walls + timeline · net flow CVD · signal table · session stats · swap
   tape · watchlist · replay scrubber · command palette · onboarding
```

Design rules that fall out of this shape:

- **The feed is dumb and honest.** Decoders raise on insufficient tick coverage
  instead of silently shorting the ladder; the feed never computes opinions.
- **The dashboard is the only smart layer** — enrichment, signals, alerts,
  persistence and fan-out live in one auditable process.
- **Replay is a first-class path.** Late-connecting clients get the full
  history chunked from the same rings; every panel renders as-of under the
  replay scrub clock, and live-only readings carry a `· live` label.
- **Loopback only.** The dashboard binds `127.0.0.1`, checks `Host`/`Origin`,
  keeps keys in env vars, and can gate the API/WS behind a token. Details in
  [SECURITY.md](SECURITY.md).

The full module map, event lifecycle, wire-protocol table, persistence design,
swap-cadence bounds and theme-system rules live in
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

### The FlowMap ecosystem

FlowMap Solana is the on-chain wing of a family of tools built around one idea:
market data should be **honest, deterministic and replayable end to end**.

- **[Crocodile](https://github.com/nazmiefearmutcu/Crocodile)** — the family's
  deterministic market-data engine: 109 crypto venues and nine equity sources
  normalized into a single schema and a partitioned Parquet lake, with
  deterministic, totally-ordered replay. FlowMap Solana is designed as one more
  source into that pipeline — the same fail-closed event contract, append-only
  persistence rings and late-client full-history replay you get from Crocodile
  live here too.
- **[FlowMap](https://github.com/nazmiefearmutcu/flowmap)** — the desktop
  order-flow terminal that applies the same discipline to centralized market
  data (Bookmap-grade heatmap, footprint, indicators).

## Configuration

Everything is environment-driven; the full variable-by-variable reference (feed
tiers, RPC failover, deep-swap bounds, persistence, webhooks, digests, log
rotation, risk panel) is in **[docs/CONFIG.md](docs/CONFIG.md)**. The short
version:

| Variable | Default | Purpose |
|---|---|---|
| `SOLANA_DEX` | `orca` | Venue adapter: `orca` / `raydium` / `meteora` / `openbook` / `pumpswap` / `phoenix` |
| `SOLANA_POOLS` | SOL/USDC Whirlpool | Comma-separated pool addresses |
| `SOLANA_RPC_URL` / `SOLANA_WS_URL` | public mainnet | RPC endpoints (keyed providers embed the key in the URL) |
| `SOLANA_API_KEY` | *(unset)* | Set to upgrade to the keyed WebSocket tick tier |
| `SOLANA_RPC_URLS` | *(unset)* | Health-ranked failover endpoints (HTTP tier) |
| `SOLANA_PCT` | `0.02` | Depth band half-width (±2%) |
| `SOLANA_AUTO_POOLS` | *(off)* | TVL-ranked auto pool discovery at boot |
| `SOLANA_SWAPS_DEEP` | *(off)* | Opt-in deep swap-fill parsing tier |
| `FLOWMAP_PERSIST_DIR` | *(off)* | Restart-proof JSONL history ring |
| `DASHBOARD_PEERS` | *(off)* | Loopback peer dashboards for VENUE COMPARE |
| `DASHBOARD_TOKEN` | *(off)* | Gate the WS + REST API behind a token |
| `FLOWMAP_CONFIG` | *(off)* | JSON config file, hot-reloaded every 5 s |
| `WEBACY_API_KEY` | *(off)* | Enable the DD.xyz pool-risk panel |

## Tests

```sh
pip install -e ".[dev]"
pytest -q        # fully offline: a fixture wall blocks non-loopback sockets
npm install && npm test   # dev-only JS harness (vitest + jsdom)
```

All decoding runs on committed mainnet fixtures. This README does not hard-code
a pass count — **CI is the source of truth** (badge at the top).

## Contributing & security

See [CONTRIBUTING.md](CONTRIBUTING.md) for dev setup and the offline-test rule,
[SECURITY.md](SECURITY.md) for the security model and how to report an issue,
and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) before proposing changes.

## Packaging

`scripts/build-exe.ps1` bootstraps a venv, installs the project + PyInstaller
(pinned 6.22.2) and runs `FlowMapSolana.spec`, which now emits **two**
single-file exes: the feed (`packaging/entry_feed.py`) and the browser
dashboard (`packaging/entry_dashboard.py`, which bundles the whole `ui/` tree
and re-runs it untouched at runtime). The script copies both exes with a
bilingual `BENI-OKU.txt`, writes a sha256sum-compatible `SHA256SUMS.txt`, and
packs everything into a versioned portable ZIP
(`flowmap-solana-<version>-win64.zip`; version read from `pyproject.toml`).
`scripts/build-exe.ps1 -Check` validates the spec and artifact naming without
building. Tag pushes (`v*`) additionally run `.github/workflows/release.yml`,
which builds the same ZIP on `windows-latest` and publishes a GitHub Release
with the ZIP + checksums and notes extracted from the matching CHANGELOG
section (the tag must match the pyproject version, or the job fails). For
Linux there is `Dockerfile` / `docker-compose.yml` (the host-network profile
is the working mode; the dashboard's loopback-only bind is a documented design
guarantee, so bridge-mode port mappings stay inert until an opt-in bind env
exists) and `deploy/flowmap@.service`, a systemd template with one instance
per venue — see [deploy/README.md](deploy/README.md).

## Consumers & integrations

Everything talks to the dashboard over loopback, so each consumer runs on the
same machine (or an SSH tunnel) — see [examples/README.md](examples/README.md)
for the recipes:

- **Grafana** — [`tools/grafana-flowmap.json`](tools/grafana-flowmap.json) is
  an importable dashboard for the Prometheus exposition at `/api/metrics`
  (feed state, depth-sample coverage, signals by kind, shed counters, RPC
  failover ok/failed); scrape config included.
- **Webhooks** — set `SIGNAL_WEBHOOK_URL` and run
  [`examples/webhook_receiver.py`](examples/webhook_receiver.py), a
  stdlib-only receiver that prints and logs every signal (optional
  `X-FlowMap-Auth` token, `--self-test` included); n8n / Node-RED recipes in
  [examples/README.md](examples/README.md).
- **OBS overlay** — `?embed=1` on the dashboard URL (or `DASHBOARD_EMBED=1`)
  serves a chrome-less, browser-source-friendly view.
- **Demo replay** — `FLOWMAP_DEMO_REPLAY=<jsonl>` boots the dashboard from a
  recorded session instead of mainnet: deterministic, offline, honestly
  stamped `demo-replay` — screenshots, demos and consumer tests included.

## Documentation

Docs landing page: [`docs/site/index.html`](docs/site/index.html) (plain HTML,
no build — serve the repo root, or publish it as the GitHub Pages site);
deep-dive docs: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) ·
[docs/CONFIG.md](docs/CONFIG.md) · [SECURITY.md](SECURITY.md).

## Scope notes

- **Six venues today** — Orca Whirlpools, Raydium CLMM and Meteora DLMM - plus OpenBook v2, PumpSwap and Phoenix — all
  speaking the same wire; the adapter seam is ready for more.
- **Jupiter is deliberately not a depth source** — it is a router, not a pool.
- The dashboard is a **local instrument**, not a network service.
- `design-proposals/` holds 20 complete alternative themes from a design swarm;
  the shipped Paper/Midnight/Swiss registry grew out of the winners.

## Release history

Product generations v2 → v5.3 (each with its tag and release notes) are
chronicled in [CHANGELOG.md](CHANGELOG.md). Tags ship via
`tools/ship-api.py` because `git push` is broken on the build machine.

## License

[MIT](LICENSE) — free to use, modify and ship.

## Author

Nazmi Efe Armutcu — [nazmiefearmutcu0](https://github.com/nazmiefearmutcu0)
