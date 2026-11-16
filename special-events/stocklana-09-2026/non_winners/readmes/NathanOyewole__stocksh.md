# STOCK.sh

**Own the companies you believe in — public or pre-IPO — 24/7, from your
terminal or browser.**

[![CI](https://github.com/NathanOyewole/stocksh/actions/workflows/ci.yml/badge.svg)](https://github.com/NathanOyewole/stocksh/actions/workflows/ci.yml)
[![Go](https://img.shields.io/badge/Go-1.21-%2300ADD8?logo=go&logoColor=white)](https://go.dev)

STOCK.sh is a trading terminal for **xStocks** — tokenized Nasdaq stocks living
on Solana. One Go binary ships two front-ends against one engine:

- **Terminal (TUI)** — a full-screen, keyboard-driven bubbletea app
- **Web (SPA)** — a Vite + React dashboard (`stocksh serve`)

Live quotes come straight off the chain via Jupiter. A **Pyth market-pulse
layer** compares the on-chain token print against the real US-equity print, so
you can keep trading **after the bell** — while the US market is closed, swaps
fill at the Pyth on-chain price instead of a stale tape mark.

```
               ┌──────────────┐   Jupiter ─────► live quotes + swaps
  TUI ◄───────►│              │
               │  one engine  │── Pyth ─────────► 24/7 on-chain prints
  Web ◄───────►│  (Go server) │
               └──────────────┘   PreStocks / Tessera ──► pre-IPO markets
```

## Live demo

_https://stocksh.pxxl.click_ — the web dashboard on Solana mainnet. Connect a
Phantom wallet and trade with real funds, or explore the closed-market fills
any time of day.

## Features

- **Trade 24/7** — when the US market is closed, fills come from the live Pyth
  on-chain print (with the spread to the US tape labeled, not hidden)
- **Pay any way you want** — buy with **SOL or USDC** (`inputMint`), sells pay
  out USDC
- **Your wallet, your keys** — browser trading uses wallet-connect; orders are
  signed in Phantom and broadcast through the app's own RPC (no third-party
  relay)
- **Pre-IPO markets** — live PreStocks pre-IPO desks (marks, valuations,
  on-chain mints); Tessera feed available via the `STOCKSH_FEEDS` toggle
- **Funds-safe by construction** — sells capped at your real on-chain balance;
  live buys capped at your wallet's SOL (with a fee buffer); a market-closed
  risk-gate blocks live ordering unless explicitly allowed; live mode refuses
  to run against devnet
- **Prod-hardened server** — panic recovery, timeouts, graceful shutdown,
  bounded bodies, atomic thread-safe ledger

## Quick start

Prereqs: Go 1.21+ (and pnpm 12 for web development).

```bash
git clone https://github.com/NathanOyewole/stocksh.git
cd stocksh
go build -o stocksh .        # Windows: go build -o stocksh.exe .
./stocksh                    # launch the TUI (paper mode)
./stocksh serve              # launch the web dashboard -> http://localhost:8080
```

**Default setup:** Devnet + dry-run (paper). Live market prices are read from
Solana mainnet regardless.

## Web dashboard

The SPA lives in `web/` and is compiled (via pnpm) into `server/webdist/`,
which the Go binary **embeds at build time** — one binary ships the entire app.

```bash
# Dev (hot reload): Go API on :8080 + Vite on :5173 with an /api proxy
cd web
pnpm install
pnpm run dev:full

# Production build (writes server/webdist/)
pnpm run build
```

### API

All endpoints live under the `serve` subcommand.

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Web dashboard (embedded SPA) |
| `/api/prices` | GET | All tickers: price, 24h, mark, liquidity, network |
| `/api/portfolio` | GET | Mode, network, wallet address, equity, positions |
| `/api/history` | GET | Trade history |
| `/api/activity` | GET | Activity feed |
| `/api/quote` | POST | `{symbol, side, usdc, wallet?, inputMint?, confirmClosed?}` → Jupiter quote + Pyth fill print |
| `/api/execute` | POST | Build the swap transaction (wallet-connect) or record a paper trade |
| `/api/wallet` | GET | On-chain SOL + token holdings for any address |
| `/api/insights` | GET | US market state + Pyth on-chain-vs-US spread per symbol |
| `/api/private` | GET | Pre-IPO markets (PreStocks + Tessera) |
| `/healthz` | GET | Liveness probe (uptime, network, paper mode) |

## Configuration

Environment is read from the OS (`.env` files are documentation-only).

| Variable | Meaning | Default |
|----------|---------|---------|
| `STOCKSH_LIVE` | `1` = real trading, else dry-run | unset (paper) |
| `SOLANA_RPC` | RPC endpoint. Contains `devnet` → devnet/paper | devnet |
| `SOLANA_PRIVATE_KEY` | Server signing key (legacy "only me" mode) | none |
| `STOCKSH_ALLOW_CLOSED` | `1` = permit live orders while the US market is closed | unset (blocked) |
| `STOCKSH_LEDGER` | Paper-ledger path | `~/.stocksh/trades.json` |
| `STOCKSH_DEMO` | `1` = throwaway in-memory ledger for testing | unset |
| `PORT` | HTTP port for `serve` | 8080 |

## Trading live

Flip the same binary to real trading with env vars — no rebuild:

```bash
SOLANA_RPC=https://mainnet.helius-rpc.com/?api-key=<your-key>
STOCKSH_LIVE=1
STOCKSH_ALLOW_CLOSED=1   # optional: trade through the US market close
./stocksh serve          # or the TUI
```

- **RPC decides the network** — anything containing `devnet` stays paper.
- **Live mode refuses to boot against devnet** — it would rather exit than
  silently paper-trade real funds.
- **No server wallet required.** Users connect their own Phantom
  wallet; the server only sees the public address and builds the transaction
  for them to sign. The legacy server-key path is still supported for an
  "only me" terminal.
- **Closed-market risk-gate** — live execution is blocked outside 09:30–16:00
  ET unless `STOCKSH_ALLOW_CLOSED=1` is set (24/7 trading is a feature, but
  it's opt-in on real funds).
- **Sizing is always on-chain** — live sells are capped at the token balance in
  your wallet; live SOL buys are capped at your SOL balance (with a small fee
  buffer). Nothing is inferred from the shared paper ledger.

## Market pulse — the 24/7 tape

xStocks trade around the clock; the US tape doesn't. STOCK.sh reads **Pyth
on-chain price accounts directly** (16 feeds — the US print like
`Equity.US.AAPL/USD` next to the token print `Crypto.AAPLX/USD`), so the gap
between the exchange and the token is always visible:

- **TUI `d`** — market state (● OPEN / ● CLOSED + next open) and a live
  `SYMBOL · US EQUITY · ONCHAIN · SPRD% · FEED` table
- **Web** — a `SPRD` column on the board, plus a market-state pill
- **Fills** — with the market closed, orders execute at the **Pyth on-chain
  print** — e.g. AAPLx fills at `$334.44 (+0.58% vs US $332.52)`
- **`/api/insights`** — market state + per-symbol `equity` / `crypto` /
  `pythSpreadPct` / `pythTime`

Pyth needs zero API keys — it fetches public Pythnet RPC accounts on a short
cache cadence with a last-good snapshot on any blip.

## Pre-IPO markets

`/api/private` pulls live **PreStocks** (and optionally **Tessera**, gated by
the `STOCKSH_FEEDS` env: `prestocks`, `tessera`, or both — unset loads both)
pre-IPO token lists (public, no auth), and the web **PrivateMarkets** panel
shows marks, valuations, and source badges next to the listed board, so you can
watch private rounds before they hit the board.

## Structure

```
stocksh/
├── main.go        # entry: TUI (default) / serve / --version
├── server/        # HTTP API + embedded web SPA (prod-hardened)
├── web/           # Vite + React + TypeScript dashboard (pnpm)
├── ui/            # bubbletea TUI
├── pyth/          # Pyth on-chain price feeds (US vs token prints)
├── insight/       # pre-IPO feeds (PreStocks + Tessera) + US market hours
├── jupiter/       # quotes + swap-route building (devnet + mainnet)
├── ledger/        # paper ledger (atomic, thread-safe)
└── solana/        # RPC + wallet loading + balance checks
```

## TUI controls

| Key | Action |
|-----|--------|
| `↑↓` / `j k` | Navigate |
| `Enter` | Get quote |
| `+` / `-` | Change size |
| `c` | Type a custom USDC size |
| `s` | Toggle BUY / SELL |
| `y` | Confirm / begin the swap |
| `p` | Portfolio (P&L, allocation) |
| `t` | Trade history |
| `w` | Watchlist + alerts |
| `i` | Activity feed |
| `d` | Market pulse (Pyth spreads + market state) |
| `*` | Star / track symbol |
| `a` | Airdrop SOL (paper +1, or real devnet faucet with a wallet) |
| `?` / `h` | Help |
| `q` | Quit |

## Notes

- xStocks liquidity is **mainnet-only**; devnet runs paper against live prices.
- Dry-run never broadcasts — it records paper trades only.
- Releases ship three binaries (`stocksh.exe`, `stocksh-linux`, `stocksh-mac`)
  from CI; push a `v*` tag to trigger one.