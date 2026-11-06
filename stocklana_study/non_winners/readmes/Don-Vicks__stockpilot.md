# StockPilot

**Tell it what you want your portfolio to do. It figures out the transaction.**

StockPilot is an intent-based portfolio execution layer for tokenized
equities (xStocks) on Solana. Instead of "buy" / "sell", you say things
like *"Make NVDA 30% of my portfolio"* and StockPilot reads your real
wallet, computes the exact trade needed, gets a live execution quote,
and hands you a real Solana transaction to approve. Built for the
STOCKLANA hackathon (Sept 11–18, 2026).

## Architecture

```
User -> Intent Engine (Claude, NL -> structured intent, schema-validated)
     -> Portfolio Engine (live wallet read, Token-2022 scaled balances, live prices)
     -> Strategy Engine  (deterministic: target weight -> $ trade, pure functions)
     -> StockRouter       (Jupiter primary / xStocks xChange secondary)
     -> Wallet signature (non-custodial, user approves every transaction)
     -> Solana Mainnet
     -> Verified portfolio refresh
```

The AI only ever *interprets language*. Every dollar amount, percentage,
and raw token quantity is computed by deterministic code in
`@stockpilot/strategy` and `@stockpilot/router` -- the LLM never sees or
produces a token amount.

```
apps/
  web/            Next.js app -- dashboard, wallet connect, API routes
packages/
  schemas/        Intent/portfolio/execution types + zod validation + error taxonomy
  strategy/       Deterministic strategy engine (BUY/SELL/TARGET_ALLOCATION/REBALANCE)
  xstocks/        xStocks public API client, live supported-asset registry, xChange RFQ client
  solana/         Connection/balance helpers, Token-2022 Scaled UI Amount math
  portfolio/      Assembles a live Portfolio from a wallet address
  router/         ExecutionVenue abstraction, Jupiter + xChange adapters, StockRouter
  intent/         Claude-based NL parser + asset resolution against the verified registry
```

## Setup

```bash
pnpm install
cp .env.example .env.local   # fill in the keys below
pnpm prisma:generate         # optional -- only needed for the history/observability DB
pnpm --filter @stockpilot/web dev
```

Run all package tests: `pnpm -r --filter=./packages/* test`
Typecheck everything: `pnpm -r typecheck`

## Environment variables

See `.env.example` for the full list. The two you actually need to get
the demo flow working:

- `SOLANA_RPC_URL` / `NEXT_PUBLIC_SOLANA_RPC_URL` -- a mainnet RPC endpoint (Helius recommended for production; the public endpoint works for light testing but rate-limits quickly)
- `JUPITER_API_KEY` -- free from https://portal.jup.ag. Required: Jupiter deprecated its old free `lite-api.jup.ag` host on 2026-01-31; every request now needs a key.
- `ANTHROPIC_API_KEY` -- powers natural-language intent parsing only

`XSTOCKS_API_KEY` and `DATABASE_URL` are both optional -- the app runs
without them (xChange venue and history logging simply disable
themselves).

## What's real vs. what to verify before your demo

This was built end-to-end against each provider's **live, current**
documentation (fetched during this build, not from training-data
memory) and every package type-checks, has passing unit tests, and the
Next.js app builds cleanly. That said, be honest with judges about the
one thing that could NOT be verified from inside this build environment:
**no live network calls to Solana RPC, Jupiter, or xStocks were possible
here** (this sandbox's network egress is limited to package registries).
Before your demo:

1. **xStocks asset registry** (`packages/xstocks/src/registry.ts`): the
   exact field names inside each asset's `deployments[]` entry aren't
   published in prose docs, only in xStocks' OpenAPI spec
   (docs.xstocks.fi/apis/openapi/assets). The parser tries several
   plausible field names defensively -- run `GET /api/assets` once
   against the real API and confirm real mints come back before relying
   on it live. If the field names differ, `findSolanaDeployment` in that
   file is the one place to fix.
2. **Jupiter adapter** (`packages/router/src/jupiterAdapter.ts`): built
   against `api.jup.ag/swap/v2/order` + `/execute` per the current
   unified Swap API docs. If that's moved by demo day, the Ultra API
   (`api.jup.ag/ultra/v1/order` + `/execute`) is a documented drop-in
   with the same request/response shape -- swap the base URL and paths.
3. **xChange venue**: requires an onboarded Backed/xStocks client account
   with a registered wallet (not a permissionless API). Without
   `XSTOCKS_API_KEY` set, StockRouter reports it unavailable and falls
   through to Jupiter automatically -- this is expected, not a bug.
4. Run the real end-to-end flow once with a funded devnet-equivalent or
   small real Mainnet position before the judges see it (PRD's own
   Phase 10 checklist).

## Non-custodial by design

StockPilot never receives a seed phrase or private key. Every
transaction is built server-side, returned unsigned, signed in the
user's own wallet extension, and only then submitted. The backend never
holds funds.

## Design

See `docs/design.md` for the visual direction (an "instrument panel",
not a generic swap page).
