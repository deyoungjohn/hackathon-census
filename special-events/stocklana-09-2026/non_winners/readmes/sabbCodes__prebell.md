# Prebell

**Get in before the bell.**

Prebell turns tokenized pre-IPO companies on Solana into a weekly habit instead of a one-off gamble. Build a
basket of [PreStocks](https://prestocks.com) tokens (SpaceX, OpenAI, Anthropic, and others), pick a weekly
USDC amount, and buy the whole basket with a single wallet approval.

Built for the [Stocklana hackathon](https://hackathons.solana.com/hackathons/stocklana) (Solana Foundation,
Sept 2026) — targeting the PreStocks bounty and the main track.

> Not affiliated with PreStocks, Jupiter, Pyth, or any company named in this app. Not investment advice.

---

## Table of contents

- [What it does](#what-it-does)
- [Why it's safe by default](#why-its-safe-by-default)
- [Tech stack](#tech-stack)
- [Getting started](#getting-started)
- [Environment variables](#environment-variables)
- [Project structure](#project-structure)
- [How each piece works](#how-each-piece-works)
- [Known limitations](#known-limitations)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [License](#license)

---

## What it does

1. **Build a basket.** Pick a preset (Frontier tech, AI labs, Prediction markets, All eight) or drag sliders
   yourself. Prices and each token's premium/discount to PreStocks' own reference price update live.
2. **Set a weekly amount.** The app splits it into exact USDC amounts per token — no dust, no rounding drift.
3. **Buy with one signature.** Every leg is quoted through [Jupiter](https://jup.ag), built into unsigned
   transactions server-side, and signed together in a single wallet approval. Each leg then sends and confirms
   independently, so one slow token doesn't hold up the rest of the basket.
4. **Track it.** A portfolio tab reads your wallet's real on-chain balances and shows value and gain/loss for
   anything bought through the app. A small live index shows real (not simulated) movement of the 8 tracked
   companies since you opened the page.
5. **Come back next week.** A downloadable calendar reminder and a shareable basket image make the basket easy
   to revisit and pass around.

## Why it's safe by default

- **Non-custodial.** The server only assembles unsigned transactions. Your wallet is the only thing that ever
  signs, and it never sees a private key.
- **Thin-pool sentinel.** Some PreStocks pools are new and shallow. Before you buy, every leg's live quote is
  checked against PreStocks' mark price; anything more than 10% off (configurable via `RISKY_VS_MARK_PCT`) is
  automatically held out of the buy, with a single summary card explaining why and an explicit opt-in if you
  want it anyway.
- **Per-token slippage.** One global slippage setting doesn't fit a basket where some tokens trade in deep
  pools and others barely trade at all. Each leg can be given its own tolerance, so a healthy token isn't
  stuck waiting on a thin one's settings (or vice versa).
- **Honest data, not filled-in data.** Where a real feed doesn't exist (see [Pyth](#how-each-piece-works)
  below), the app says so and shows something true and clearly labeled instead of faking a comparison.

## Tech stack

| Layer | Choice |
|---|---|
| Framework | Next.js 14 (App Router), React 18, TypeScript (strict) |
| Wallet | `@solana/wallet-adapter-react` — any Wallet Standard wallet (Phantom, Solflare, Backpack, …) |
| Chain reads/sends | `@solana/web3.js` against your own RPC |
| Swap routing & pricing | [Jupiter Swap API](https://dev.jup.ag/docs/swap-api) |
| Company list & reference prices | [PreStocks API](https://prestocks.com/api/prestocks) |
| Market context | [Pyth Hermes](https://hermes.pyth.network) (`Crypto.SOL/USD` + a few public equities) |
| Icons | `lucide-react` |
| Styling | Plain CSS (`app/globals.css`), no framework |
| Persistence | `localStorage` only — no database, no backend service |

## Getting started

### Prerequisites

- Node.js 18.17+ (tested on 22)
- A Solana wallet browser extension (Phantom, Solflare, etc.)
- A dedicated Solana RPC endpoint — **the public `api.mainnet-beta.solana.com` endpoint will rate-limit you
  almost immediately.** Get a free one from [Helius](https://helius.dev), [QuickNode](https://quicknode.com),
  or [Triton](https://triton.one).
- A little real USDC and SOL in that wallet — every buy in this app is a real mainnet transaction, there is no
  test/sandbox mode.

### Install and run

```bash
npm install
cp .env.example .env.local   # then fill in your RPC URL — see below
npm run dev                  # http://localhost:3000
```

```bash
npm run typecheck            # tsc --noEmit
npm run build                # production build
```

**Restart `npm run dev` after editing `.env.local`.** Next.js only reads environment files at server start;
changes made while the dev server is running won't take effect until you restart it.

## Environment variables

| Variable | Required | Purpose |
|---|---|---|
| `NEXT_PUBLIC_SOLANA_RPC` | Yes | RPC endpoint used by both the browser wallet flow and, by default, the server. Set this to your Helius/QuickNode/Triton URL. |
| `SOLANA_RPC_URL` | No | Separate server-side RPC, if you want the API routes to use a different endpoint than the browser. Falls back to `NEXT_PUBLIC_SOLANA_RPC`. |
| `JUPITER_BASE_URL` | No | Defaults to the free `lite-api.jup.ag/swap/v1` tier. Switch to `https://api.jup.ag/swap/v1` if you get a Jupiter API key. |
| `JUPITER_API_KEY` | No | Only needed if you're rate-limited on the free tier. |
| `PRESTOCKS_API_URL` | No | Defaults to the public PreStocks endpoint. |
| `NEXT_PUBLIC_SITE_URL` | No | Used to build absolute links (share links, calendar reminder). Defaults to `http://localhost:3000`. |
| `PYTH_API_KEY` | No | Without it, the Pyth context strip (SOL price, equity comparables) simply doesn't render. Everything else works fine without it. Hermes requires a key as of mid-2026. |
| `PYTH_HERMES_URL` | No | Defaults to the public `hermes.pyth.network`. |

See `.env.example` for a ready-to-copy template with inline notes.

## Project structure

```
app/
  api/
    holdings/route.ts    Wallet balance scan (legacy SPL + Token-2022)
    pyth/route.ts         Pyth Hermes context (SOL price, equity comparables)
    quote/route.ts        Live Jupiter quotes per basket leg
    swap/route.ts         Unsigned Jupiter swap transactions per leg
    tokens/route.ts       PreStocks token list (prices, mints, mark price)
  globals.css             All styling — no CSS framework
  icon.svg                Favicon (Next.js App Router auto-serves this)
  layout.tsx              Root layout, fonts, metadata
  page.tsx                Entry point, renders <PrebellApp />

components/
  AllocationBar.tsx       Basket split bar + legend chips
  IndexSparkline.tsx      Live, real (non-simulated) price index
  LiquiditySentinel.tsx   Thin-pool warning summary + opt-in controls
  PortfolioPanel.tsx      Wallet holdings, value, cost basis
  PrebellApp.tsx          Main app: state, quoting, buy flow, all views
  PrebellLogo.tsx         Animated bell mark + chime
  Providers.tsx           Wallet adapter context
  PythStrip.tsx           SOL price + public-equity context line

lib/
  audio.ts                Synthesized chime (Web Audio, no asset file)
  basket.ts               Weights, tilt, USDC split, share links, colors
  constants.ts            Tunable thresholds (risk %, slippage bounds, USDC caps)
  ics.ts                  Weekly calendar reminder (.ics) generation
  jupiter.ts              Jupiter Swap API client
  prestocks.ts            PreStocks API client
  priceHistory.ts         Real price-index tracking (localStorage)
  purchases.ts            Client-side purchase log + cost basis math
  pyth.ts                 Pyth Hermes client, feed resolution
  shareCard.ts            Canvas-based shareable basket image
  solana.ts               Mint decimals lookup (cached)
  types.ts                Shared TypeScript types
  validate.ts             Request validation for the API routes
```

## How each piece works

| Feature | Key files |
|---|---|
| Token list, mint addresses, mark price vs. token price | `lib/prestocks.ts`, `app/api/tokens` |
| Live quotes per basket leg (USDC → token) | `lib/jupiter.ts`, `app/api/quote` |
| Unsigned swap transactions, one per leg | `app/api/swap` |
| Weights, tilt toward tokens below mark, exact USDC split | `lib/basket.ts` |
| Thin-pool sentinel with a single summary card and per-token opt-in | `lib/constants.ts` (`RISKY_VS_MARK_PCT`), `components/LiquiditySentinel.tsx` |
| Per-token slippage override, on top of a basket-wide default | `lib/constants.ts` (`SLIPPAGE_OPTIONS_BPS`), `lib/validate.ts`, `components/PrebellApp.tsx` |
| Parallel send-and-confirm across all legs after signing | `components/PrebellApp.tsx` (`buyBasket`) |
| Weekly reminder (`.ics`) + shareable basket link | `lib/ics.ts`, `lib/basket.ts` |
| Portfolio dashboard: on-chain balances + cost basis for buys made here | `app/api/holdings`, `lib/purchases.ts`, `components/PortfolioPanel.tsx` |
| Pyth context strip: basket cost in SOL, public AI-equity comparables | `lib/pyth.ts`, `app/api/pyth`, `components/PythStrip.tsx` |
| Shareable basket image (canvas, no server-side rendering) | `lib/shareCard.ts` |
| Live index sparkline: real, equal-weighted movement of the 8 tokens | `lib/priceHistory.ts`, `components/IndexSparkline.tsx` |

**Why the buy flow sends all legs in parallel.** A signed Solana transaction's blockhash is only valid for
roughly 60–90 seconds. Sending legs one at a time and waiting for each to confirm before sending the next
meant a basket of 6–8 tokens could blow past that window before the later legs were ever sent, failing with
`Blockhash not found`. All legs now send immediately after signing and confirm in parallel, so the whole
basket stays inside one short window instead of the wait time stacking up per token.

**Why holdings checks two token programs.** PreStocks tokens are Token-2022 (Token Extensions) mints, not
classic SPL tokens — confirmed by the program ID (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`) that shows up
in a real swap's transaction logs. `app/api/holdings` queries both the legacy SPL Token program and Token-2022
and merges the results; querying only the legacy program silently misses every PreStocks balance.

**Why the portfolio's cost basis is scoped to this browser.** There's no database. `lib/purchases.ts` logs
every buy made through Prebell to `localStorage`, keyed by wallet address, and computes a weighted-average
cost basis from that log. A token you already held before using Prebell, or bought through another app, shows
current value only — clearly labeled as "not bought here" rather than guessing a cost basis it can't know.

**Why the Pyth integration doesn't price PreStocks tokens directly.** Pyth has no public feed for six of the
eight PreStocks companies — they're private, not publicly traded. Anthropic and OpenAI do have real feeds
(`Pyth.Index.ANTHROPIC/USD`, `Pyth.Index.OPENAI/USD`, launched Sept 17, 2026), but Pyth Indices are a
separately licensed product behind a request-access flow, not reachable with a standard Hermes API key.
Rather than fake a comparison, `PythStrip` shows two honest things instead: your basket's cost in SOL (a real
Pyth feed, `Crypto.SOL/USD`), and a small strip of public AI-adjacent equities (NVDA, MSFT, PLTR) as rough,
clearly-labeled context — not the same companies, not a benchmark.

**Why the index sparkline isn't a backtest.** It doesn't simulate or project anything. The first time a
browser loads the token list, each price is rebased to 100; every later poll compares against that baseline
and averages across tokens, equal-weighted. It's real, observed movement in that session, explicitly labeled
as "not a benchmark." It fills in over the first minute or so of a page load — worth leaving the tab open
briefly before a demo.

## Known limitations

- **No backend, no database.** Cost basis and price history live in `localStorage` and don't follow you to
  another device or browser.
- **No sell flow.** Prebell buys baskets; selling back to USDC currently means using Jupiter's own app
  (jup.ag) or your wallet's built-in swap feature. The same thin-pool considerations apply in reverse.
- **Eligibility.** PreStocks tokens are not available to US persons or persons in other restricted
  jurisdictions. Read [PreStocks' terms](https://url.prestocks.com/terms-of-service) for your own
  jurisdiction before buying or promoting this.
- **Not all 8 tokens necessarily route on any given day.** Jupiter quotes are live; a token with no route or
  no liquidity that day will show "No swap available" and be skipped rather than block the rest of the
  basket.

## Troubleshooting

**"The slippage tolerance has been exceeded for this swap" (wallet warning, before signing).** The price moved
between the quote and your click. Cancel, nudge an input to force a fresh quote, and consider raising
slippage for that specific token using the per-leg control.

**`custom program error: 0x1771` (after signing).** This is hex for `6001`, Jupiter's
`SlippageToleranceExceeded` error. The price moved past your tolerance between quoting and on-chain execution,
and the swap correctly refused to execute at a worse price — no funds move, you only pay the network fee for
the attempt. Retry, or raise slippage for that token.

**`Blockhash not found` (after signing).** Your signed transaction's blockhash expired before it reached the
network — usually from taking too long between signing and sending, or (in earlier versions of this app) from
a sequential send-and-wait loop across many legs. Both are addressed above; if you still see it, just retry.

**Portfolio tab shows nothing after a successful buy.** Make sure you're on the version of `app/api/holdings`
that checks both token programs (see above) — this was a real bug in earlier builds, not a UI refresh issue.

**Quotes are slow or failing outright.** You're likely still pointed at the public
`api.mainnet-beta.solana.com` RPC. Set `NEXT_PUBLIC_SOLANA_RPC` to a dedicated endpoint and restart the dev
server.

## Roadmap

- **Done:** thin-pool sentinel, per-token slippage, portfolio dashboard, Pyth context strip, shareable basket
  image, live index sparkline, parallel send/confirm.
- **Next:** a sell/rebalance flow; popular or shared baskets (needs a real backend, not just `localStorage`).
- **Later:** a Telegram bot for the weekly reminder; automated recurring buys (Jupiter Recurring, if these
  tokens qualify).

## License

No license file is included. All rights reserved by the author unless you're told otherwise directly.
