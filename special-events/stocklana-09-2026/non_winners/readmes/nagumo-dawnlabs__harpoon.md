# 🔱 Harpoon — hunt the whales

**Every large perp position on Solana (Phoenix) and Hyperliquid, ranked by size and distance to liquidation — with one click to ride it or take the other side.**

Built for the [Stocklana hackathon](https://hackathons.solana.com/hackathons/stocklana) (tokenized stocks on Solana), September 2026, by [Dawn Labs](https://dawnlabs.tech).

- Live demo (static snapshot): https://nagumo-dawnlabs.github.io/harpoon/
- Mobile prototype: https://nagumo-dawnlabs.github.io/harpoon/m/ (swipe a whale left to hunt it) · spec: [docs/mobile-ui.md](docs/mobile-ui.md)
- Design doc (JP): [docs/design.md](docs/design.md) · Pitch deck: [pitch/](pitch/)

## Why

In March 2025 one public $520M BTC short on Hyperliquid became a three-day internet event: thousands of traders coordinated to push price into its liquidation. Attention came from three things — the position was **public**, the liquidation price was **known**, and anyone could **trade against it on the same venue**.

Solana now has the same raw material for **stocks**: Phoenix Perps runs 82 fully on-chain perp markets, 39 of them US equities (TSLA, NVDA, SPCX, MU, META…). Every trader account is a readable on-chain account. Nobody surfaces them. Harpoon does.

## What it does

| Piece | Where | How |
|---|---|---|
| Whale board | `web/` | Every open position ≥ $5k on Phoenix + top Hyperliquid accounts (main dex + `xyz` stock perps), filter by venue / stocks / crypto, sort by size / distance to liq / leverage |
| Liquidation map | `web/src/components/LiqMap.tsx` | Where longs and shorts get force-closed for a symbol; the target's liq price highlighted |
| Hunt / Ride | `web/src/trade/phoenix.ts` | Builds a Phoenix market order with the [Rise SDK](https://github.com/Ellipsis-Labs/rise-public), wrapped in a **Flight builder code** (Harpoon earns bps per fill), simulates on mainnet, then signs with any Wallet Standard wallet. Hyperliquid: deep link + pledge |
| Raid | `indexer/src/server.ts` | Pledges against one whale aggregate into a progress bar vs. the whale's notional |
| Alerts | `indexer/src/alerts.ts` | New whale ≥ $250k, liquidation within 5%, liquidated → Discord / Telegram webhooks + in-app feed |

### Data

- **Phoenix (Solana)**: `getProgramAccounts` on the Phoenix program filtered by the `account:trader` discriminant (51k accounts, 8-byte data slice), then `getMultipleAccounts` + `decodeTrader` for the ~1.7k accounts with entries. Liquidation price is estimated from on-chain collateral, entry, and the market's maintenance risk factor (`liq = f(collateral, size, entry, maxLeverage, maintenanceBps)`), counting other legs' uPnL as backing for cross accounts. Marked `est` in the UI.
- **Hyperliquid**: public `info` API. `clearinghouseState` for the top-N leaderboard accounts on the main dex and the `xyz` HIP-3 dex (stocks, commodities, FX). Liquidation price is venue-provided.

Measured 2026-09-14: Phoenix 1,680 traders / 3,100 open positions / $42M notional ($7.3M in stock perps); Hyperliquid top-250 accounts 1,488 positions / $3.7B.

## Run it

```bash
# indexer + API (Bun). RPC_URL = any Solana mainnet RPC that allows getProgramAccounts (Helius etc.)
cd indexer && bun install
RPC_URL=https://mainnet.helius-rpc.com/?api-key=... bun run src/server.ts     # :8790, refresh every 60s
# optional: DISCORD_WEBHOOK_URL / TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID / HL_WATCH=0x..,0x.. / HL_TOP_N=250

# web
cd web && bun install
VITE_BASE=/ bun run dev            # http://localhost:5173 (proxies /api to :8790)
VITE_FLIGHT_BUILDER_AUTHORITY=<pubkey> bun run build   # static build; falls back to public/data/snapshot.json without an API

# headless check of the execution path (build + simulate a Phoenix market order for any authority)
cd indexer && RPC_URL=... bun run src/simulate.ts <AUTHORITY> TSLA short 0.5
```

`indexer/src/server.ts` also writes `web/public/data/snapshot.json` so the static site (GitHub Pages) shows the last snapshot when no API is reachable.

## Revenue

Builder fees. Phoenix [Flight](https://docs.phoenix.trade/builder-codes) and Hyperliquid builder codes add bps on every taker fill routed through Harpoon; raids concentrate that flow. Plus raid-creator bounties and premium alerts. See [docs/design.md](docs/design.md#4-収益モデル).

## Roadmap

1. **Now** — stock perps on Phoenix + Hyperliquid, hunt/ride, alerts, raids
2. **Q4 2026** — every perp on Solana (Drift, Jupiter Perps adapters), Flight bps live, X bot, Hyperliquid fill-stream whale discovery + builder code
3. **2027** — the real stock market: FINRA short interest + borrow fees next to on-chain positions, xStocks spot (700+ tickers) in the same view. *Individuals vs. institutions, on-chain and transparent.*

## What Harpoon is not

No pooled capital, no custody, no private data. Every order is the user's own, from their own wallet, on a venue that already publishes the position. Harpoon shows what is public and makes acting on it one click.

## License

MIT
