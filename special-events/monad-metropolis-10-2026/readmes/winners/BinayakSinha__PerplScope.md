# PerplScope

Analytics, risk monitoring and agent trading for **Perpl**, the perpetuals exchange on Monad.

Two pieces share one Perpl core library:

1. **PerplScope dashboard** (`dashboard/`): real-time protocol and wallet analytics for Perpl. *Best Analytics / Risk Tool.*
2. **`mm perpl` plugin** (`plugin/`): Perpl trading for MetaMask Agent Wallet with a pre-trade risk gate and a liquidation guard. *Best Agent Wallet Plugin.*

```
core/       Perpl ABI + addresses (from perpl-sdk), readers, event ledger, PnL analytics, risk maths, order encoding
dashboard/  server/ (indexer + API + live stream)  web/ (React UI)
plugin/     MetaMask Agent Wallet plugin + skills/perpl/SKILL.md
devnet/     Local chain running the real Perpl Exchange bytecode, with a month of simulated trading
scripts/    ABI generation, core → plugin sync, error decoder
```

## Requirements

- Node.js 20 or newer (`node -v`)
- For the plugin: MetaMask Agent Wallet CLI v6.2.0+ (`mm --version`)

## Run the dashboard on Monad mainnet

```bash
npm install
npm run build                 # builds the web app
npm start                     # http://localhost:8787
```

Or for development with hot reload: `npm run dev` (UI on http://localhost:5173).

On first start the server indexes Perpl's history from its deployment block. Without extra setup it uses Monad's public RPCs (`rpc3.monad.xyz`, `rpc1.monad.xyz`, `rpc.monad.xyz`), which works but can take a while for full history. For a fast backfill (seconds), get a free API token at [envio.dev](https://envio.dev) and add it to a `.env` file in the repo root:

```
HYPERSYNC_TOKEN=your-token
```

Other settings (all optional) are in [`.env.example`](.env.example). Check connectivity any time with `npm run doctor`.

Live data (prices, open interest, funding, positions) is read straight from the Perpl contract every 3 seconds; new trades and liquidations stream to the browser over server-sent events as blocks land.

### What's on it

**Protocol view**
- Volume 24h / 7d / 30d / all-time, open interest, TVL
- Range-scoped fees, trades, active traders, liquidations, each with change vs the previous period
- One chart with a metric switch (volume, OI, TVL, net flows, fees, traders, liquidations) and 24H / 7D / 30D / All
- Capital flows: deposits vs withdrawals and net inflow
- Markets table: mark price, 24h change and sparkline, volume, OI, long/short positioning, taker buy share, funding (per interval and APR), liquidations
- Live trade tape, liquidation feed, funding overview

**Wallet view** (search any address or Perpl account id; press `/`)
- Equity, free collateral, unrealized PnL, effective leverage, margin health, net deposits
- Open positions with size, entry, mark, leverage, unrealized PnL and ROE, liquidation price and distance to liquidation
- Cumulative net PnL curve, win rate, profit factor, max drawdown, streaks, average hold time, best/worst trades
- PnL by market, closed trades (with entry, exit, hold time, liquidations marked), fills, deposits and withdrawals
- Behavioral insights (rule-based): losers held longer than winners, revenge trading, fee drag, leverage and liquidation warnings, market edge

**Traders**: leaderboard by PnL or volume. **Compare**: up to four wallets side by side with overlaid PnL curves. **Watchlist**: star wallets; they stay in the sidebar.

### Deploy (public link for judges)

The server is a single Node process that also serves the built UI, so any Node host works. Example on Render: new **Web Service** from this repo, build command `npm install && npm run build`, start command `npm start`, environment `PERPL_NETWORK=mainnet` and `HYPERSYNC_TOKEN=…`. A `render.yaml` is included. Railway and Fly.io work the same way.

## Try everything locally (no mainnet needed)

`devnet/` deploys the real Perpl Exchange bytecode to a local Hardhat chain and simulates 30 days of trading with makers, takers, closes, liquidations, funding and capital flows.

```bash
npm install
npm run devnet                # terminal 1: local chain (starts 31 days in the past)
npm run devnet:seed           # terminal 2: deploy + history (about 5-10 minutes)
npm run devnet:live           # terminal 2: keep trading every ~2s
PERPL_NETWORK=local npm run dev
```

On Windows PowerShell: `$env:PERPL_NETWORK="local"; npm run dev`.

## Plugin

See [`plugin/README.md`](plugin/README.md) for install and the demo flow, and [`plugin/skills/perpl/SKILL.md`](plugin/skills/perpl/SKILL.md) for the agent skill.

## How the analytics are computed

- **Trades** are rebuilt from Perpl events the same way Perpl's SDK does it: an `OrderRequest` sets the taker, `MakerOrderFilled` events accumulate, and `TakerOrderFilled` closes the trade. Volume is counted once per trade (taker notional).
- **Realized PnL** comes from position events (`PositionDecreased`, `PositionClosed`, `PositionInverted`, `PositionLiquidated`, `PositionDeleveraged`), each carrying the contract's realized delta PnL and funding. Net PnL subtracts fees from fills.
- **Hold time** is tracked from `PositionOpened` to each realization.
- **Open interest history** is reconstructed from the position book; current OI is read from the contract.
- **TVL** is the exchange's collateral token balance; its history is cumulative net deposits.
- **Liquidation price** follows Perpl's SDK: `entry + side × (MMR − margin − funding) / size`, with `MMR = entry × size / maintenance leverage`.

Contract addresses and ABI are taken from Perpl's official SDK ([perpl-sdk](https://crates.io/crates/perpl-sdk), MIT).
