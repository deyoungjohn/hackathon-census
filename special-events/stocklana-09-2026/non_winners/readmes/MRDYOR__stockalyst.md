# Stockalyst 🛡️

**Risk intelligence for tokenized stocks on Solana — know before you hold.**

> Live demo: **https://build-09bde00a7f107c4fb75cfe3c.emblem.build/pub/web_development/stockalyst/**
> Built for the **Stocklana** hackathon (tokenized stocks on Solana).

Tokenized stocks carry risks a brokerage never shows you — issuers who can **freeze your tokens**, prices that **drift from the real stock**, and liquidity **too thin to exit**. Stockalyst is a financial-intelligence terminal that gives every tokenized equity a live, transparent **Trust Score**, lets you scan your own wallet's risk, and **alerts you (in-app + Web Push)** the moment a holding turns dangerous.

CoinGecko has publicly warned that *"a tokenized stock isn't always legal ownership"* (the SpaceX-token −40% dislocation). Stockalyst is the layer that **measures** that risk, per-asset, live.

---

## What it does

- **Trust Score (0–100)** for **31 live assets** — xStocks + PreStocks & Tessera pre-IPO tokens — from real on-chain data.
- **Transparent 6-factor model**: Liquidity · Price Tracking · Market Depth · Premium Stability · Counterparty (freeze/mint authority) · Transparency. Weights are configurable server-side, not hardcoded in the UI.
- **Portfolio monitor** — paste any Solana address (read-only, no signing) to see your tokenized-stock exposure scored, with personal risk alerts ("5 holdings can be frozen by their issuer", "TSLAx is 36% of your book", "T-OpenAI is High Risk").
- **Alerts** — in-app *"since your last check"* diffs **and** real **Web Push** system notifications when a holding drops in score, depegs, or a freeze appears.
- **Trust leaderboard** — every asset ranked (safest, riskiest, thinnest liquidity, best tracking).
- **Methodology** page — the full scoring framework, in the open.
- **Public API** + an **embeddable live Trust Score badge** any Solana app can drop in.

## Why Solana

The assets and their risks live on-chain. Stockalyst reads real **mint/freeze authorities, liquidity, and holder data** directly, and monitors wallets via Solana RPC. It can't exist off-chain.

## Data sources (all key-free)

| Source | Used for |
|---|---|
| [Jupiter](https://jup.ag) (`lite-api.jup.ag`) | On-chain token price, liquidity, holders, freeze/mint authority |
| Yahoo Finance (`/v8/finance/chart`) | Real underlying equity price + chart |
| Solana mainnet RPC | Wallet holdings (read-only) |
| PreStocks / Tessera public APIs | Pre-IPO tokenized assets |

## API

No key required. JSON, CORS-friendly.

```
GET /api/stocks                     # full market + overview + signals
GET /api/stock/:symbol              # one asset, 6-factor breakdown
GET /api/quote?symbol=AAPLx&usd=10000   # live Jupiter exit quote (slippage)
GET /api/portfolio?address=<wallet> # score a wallet's tokenized-stock holdings
GET /api/chart/:symbol?range=1D     # underlying price history
GET /api/config                     # Trust Score weights & factor definitions
GET /badge/:symbol.svg              # embeddable live badge
```

## Run locally

```bash
npm install
PORT=3000 node server.js
# open http://localhost:3000
```

VAPID keys for Web Push are generated on first boot and written to `.vapid.json` (gitignored).

## Architecture

```
Browser ──> Express server (server-side proxies, no exposed keys)
                 ├─ Jupiter / Yahoo / Solana RPC / PreStocks / Tessera
                 ├─ Trust Score engine (scoring.js, configurable weights)
                 └─ Web Push (VAPID + service worker) + snapshot history (SQLite)
```

- `server.js` — API, data proxies, scoring pipeline, portfolio, push, badge
- `scoring.js` — the transparent 6-factor Trust Score engine
- `public/` — single-file terminal UI (dashboard, asset, portfolio, leaderboard, methodology, developers) + `sw.js` service worker

## Tech

Node.js · Express · vanilla JS front end · SQLite (via host API) · web-push · Solana RPC · Jupiter.

## Disclaimer

Stockalyst provides risk *intelligence*, not financial advice. Trust Scores are framework classifications that reduce — never eliminate — risk. Open-source components are used as noted.

---

_Built by MR_DY0R._
