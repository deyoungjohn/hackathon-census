# Beforebell

**Know your exit before you enter.**

Beforebell helps PreStocks holders understand what selling their tokenized pre-IPO position could return. Compare live quotes across different sale sizes, set a proceeds target, and watch for a quote that meets your terms.

Built for the [Stocklana hackathon](https://hackathons.solana.com/hackathons/stocklana) on Solana.

## What it does

- **Analyze an exit.** Enter a quantity or load your wallet balance. Compare independent Jupiter quotes for 10%, 25%, 50%, 75%, and 100% of the position.
- **See the effect of size.** An execution curve shows estimated USDC received per token, alongside reference value, proceeds, and price impact.
- **Watch your terms.** Save a fixed quantity and a USDC target. Get an in-app alert when an observed quote meets it.
- **Review the evidence.** Inspect timestamped quote history, copy a liquidity report, and open fresh sale terms for wallet approval.

Supports eight PreStocks assets. No automatic sales or private-key custody.

## Run locally

Requires Node.js 22+ and npm.

```sh
npm install
# Skip this step if you already have .env.local.
cp .env.example .env.local
npm run dev
```

Add these server-only values to `.env.local`:

| Variable | Purpose |
| --- | --- |
| `JUPITER_API_KEY` | Live quotes and swap routing |
| `SOLANA_RPC_URL` | Solana mainnet RPC, such as Helius |
| `TRADE_SESSION_SECRET` | Trade authorization secret. Generate with `openssl rand -hex 32` |

Open [127.0.0.1:3000](http://127.0.0.1:3000). Never expose these values with a `NEXT_PUBLIC_` prefix or commit `.env.local`.

## Built with

Next.js, TypeScript, shadcn/ui, Solana Kit, and Wallet Standard. PreStocks supplies issuer data, Jupiter supplies quotes and swap routing, and Helius provides RPC access.

## Current limits

Monitoring runs only while the app is open and visible. Conditions and the latest 120 checks are stored in your browser. Background monitoring and external notifications are not connected yet.

Quotes are estimates, not guaranteed execution. USD comparisons assume 1 USDC = $1. PreStocks tokens provide economic exposure, not direct company ownership. Issuer eligibility restrictions apply.

Live quotes have been verified. Funded-wallet transaction execution remains untested. Provider rate limiting is single-instance and needs shared coordination before scaling.

## Checks

```sh
npm test
npm run typecheck
npm run lint
npm run build
```

See the [build notes](docs/BUILD-PLAN.md) for implementation status and [asset credits](docs/ASSETS.md) for logo provenance.
