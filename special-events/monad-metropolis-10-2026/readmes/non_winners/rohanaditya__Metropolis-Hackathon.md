# AUSD Remit

Cross-border transfers (India → US by default) settled in **AUSD** — Agora's stablecoin — on the **Monad** testnet, with a Claude-powered trading agent that decides what to do with each transfer's funds before payout.

## How a transfer works

1. **Send** — the sender picks a recipient and amount; the app quotes the INR cost at the live rate.
2. **Agent decides** — Claude follows the strategy in `.env.agent` and picks **WBTC**, **WETH** or **AUSD** (stay put). It has tools for a cryptographic random number and live market prices.
3. **Trade** — for WBTC/WETH the app buys on the AgentPair pool on Monad, holds for the transfer's 90-second window, and sells back to AUSD.
4. **Payout** — the recipient receives the full amount as a real AUSD transfer on Monad. If they have a bank account on file, an Agora AUSD → USD redeem route is created for it.

## Stack

- **Next.js 14** app (`app/`, `components/`) and API routes for the agent, trades, payouts and transactions
- **Monad testnet** via `viem`; contracts in `contracts/` (`AgentPair.sol` — fixed-price pools priced by a keeper; `MockERC20.sol`)
- **Agora Public API** client in `lib/agora/` — `AGORA_MODE=simulated` (default; Agora has no sandbox) or `live`
- **Claude** (`@anthropic-ai/sdk`) agent in `lib/agent/agent.ts`
- **Supabase** for transactions, recipients and market snapshots (`supabase/schema.sql`)
- A separate **monitor/keeper** process (`agent/`) that tracks BTC/ETH prices (Binance.US, Coinbase, Kraken) and pushes them on-chain

## Setup

Requires Node.js 20+.

```bash
npm install
cp .env.local.example .env.local     # fill in Supabase, Monad RPC, wallet key, Anthropic key
cp .env.agent.example .env.agent     # write the agent's trading instructions
```

1. Create a Supabase project and run `supabase/schema.sql` (and `supabase/migrations/*.sql`) in its SQL editor.
2. Fund the agent wallet with testnet MON (≥ 1 MON) from the Monad faucet.
3. Deploy the contracts, seed the pools and recipients:
   ```bash
   npm run deploy        # writes contract addresses and the keeper key into .env.local
   ```
4. Run the monitor/keeper and the app in two terminals:
   ```bash
   npm run agent
   npm run dev
   ```

## Scripts

| Command | What it does |
|---|---|
| `npm run deploy` | Deploy mock tokens + AgentPair, seed pools, create the keeper, seed recipients (resumable) |
| `npm run migrate-pair` | Move pool liquidity to a newly deployed AgentPair (e.g. a different fee) |
| `npm run fund-keeper -- 2` | Send MON from the agent wallet to the keeper (each price push costs gas) |
| `npm run agent` | Market monitor + keeper |
| `npm run typecheck` | TypeScript check |

## Configuration notes

- `.env.local` and `.env.agent` are git-ignored — never commit them. Templates: `.env.local.example`, `.env.agent.example`.
- The agent's strategy lives only in `.env.agent` (`AGENT_INSTRUCTIONS`), re-read on every transfer.
- Everything runs on **Monad testnet**; AUSD comes from Agora's testnet faucet.
