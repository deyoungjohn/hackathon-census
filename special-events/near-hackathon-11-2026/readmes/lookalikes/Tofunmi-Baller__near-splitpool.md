# SplitPool — Group Money, Simple Rules

> **NEAR Hackathon 2026 — Track 12: Social Money**

SplitPool is a group finance app where friends, roommates, and small teams create shared wallets with **programmable spending rules**. Think Splitwise meets a mini-DAO — built for normal people, not crypto natives.

## The Problem

Splitting money with groups is painful. Venmo tracks IOUs. Splitwise calculates splits. But neither **enforces rules** — there's no way to say "anyone can spend up to $50, but bigger expenses need group approval." That's what smart contracts enable that existing apps can't.

## How It Works

```
Create Pool → Set Rules → Deposit (any token) → Spend → Vote → Settle
```

1. **Create a pool** — name it, invite members by NEAR account
2. **Set programmable rules** — personal spend limits, vote thresholds, category budgets, lockout
3. **Deposit funds** — via NEAR Intents, any token auto-swaps to USDC
4. **Request spends** — under your limit? Auto-approved. Over? Goes to group vote.
5. **Vote transparently** — see who voted what, in real-time
6. **Settle up** — one-click settlement calculates and executes who owes who

## The Rules Engine (The Differentiator)

Each pool has configurable rules, set by the creator and enforced automatically:

| Rule | What It Does |
|------|-------------|
| **Personal Spend Limit** | Spend up to $X without approval (e.g., $50) |
| **Vote Threshold** | Spends above the limit need N member approvals |
| **Category Budgets** | Caps per category (food, transport, entertainment) |
| **Pool Lockout** | Creator can freeze all spending instantly |

## NEAR Ecosystem Integrations

- **NEAR Intents (1Click)** — deposit in any token, auto-swapped to USDC
- **Sputnik DAO patterns** — governance/voting logic for spend approvals
- **Chain Signatures** — cross-chain deposit support
- **Trezu** — stablecoin settlement routing

## Tech Stack

| Layer | Tech |
|-------|------|
| Frontend | Vite + React 18 + TypeScript + Tailwind CSS |
| Backend | Express + better-sqlite3 |
| Payments | NEAR Intents (simulation mode for demo) |
| Identity | NEAR wallet connection |

## Quick Start

```bash
# Install dependencies
npm run setup
npm install

# Run both frontend and backend
npm run dev

# Frontend: http://localhost:5173
# Backend:  http://localhost:3001
```

## Demo Mode

There are three ways to see SplitPool in action:

**1. Interactive walkthrough (recommended for judges)** — open http://localhost:5173 and click **Try Interactive Demo** (or go to `/demo`). A step list on the left drives real API calls; the right panel shows each result live as it loads: pool creation, four members, deposits in USDC / NEAR / wNEAR swapped through NEAR Intents, an auto-approved $35 grocery spend, an $800 rent request that goes to a group vote, two approvals, and the final settlement.

**2. Demo login** — click **Launch App** (`/dashboard`). You're signed in as `alice.testnet`. You can switch between `alice`, `bob`, `carol` and `dave.testnet` from the wallet menu to vote as different members. If the database is empty, the dashboard seeds a sample pool ("Apartment Q4": $3,550 deposited, $1,723.99 spent, 4 rules, 1 pending vote), so it never opens blank.

**3. Scripted CLI loop**

```bash
# Start the server first
npm run dev:server

# In another terminal, run the scripted demo
npm run demo
```

This runs the full loop in the terminal: create pool → add members → deposit funds → request spend (auto-approved) → request spend (needs votes) → vote → approve → settle up.

### Routes

| Route | Page |
|-------|------|
| `/` | Landing page |
| `/demo` | Interactive step-by-step demo |
| `/dashboard` | Your pools and stats (demo login) |
| `/create` | Create a pool |
| `/pool/:id` | Pool dashboard |
| `/pool/:id/spend` · `/rules` · `/settle` · `/ledger` | Spend request, rules editor, settle up, ledger |

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   React UI  │────▶│  Express API │────▶│   SQLite    │
│  (Vite)     │◀────│  Port 3001   │◀────│   (local)   │
└─────────────┘     └──────┬───────┘     └─────────────┘
                           │
                    ┌──────▼───────┐
                    │ Rules Engine │
                    │ + NEAR Sim   │
                    └──────────────┘
```

**Rules Engine** evaluates every spend request against the pool's rules:
- Check personal limit → auto-approve or escalate
- Check category budget → reject if over budget
- Determine votes needed → create pending request

**NEAR Simulation** provides realistic transaction behavior:
- Generates base58-style tx hashes
- Simulates token swaps (NEAR→USDC at market-ish rates)
- Adds realistic network delays (800-1500ms)
- All simulated data clearly labeled

## Key Screens

| Screen | Purpose |
|--------|---------|
| **Landing** | Product overview, features, how it works |
| **Interactive Demo** | Guided live walkthrough of the full loop |
| **Dashboard** | Your pools and stats at a glance |
| **Pool Dashboard** | Balance, members, transactions, pending votes |
| **Spend Request** | Submit a spend with amount, description, category |
| **Vote** | Approve/reject with real-time vote tally |
| **Rules Editor** | Configure all pool rules in a clean UI |
| **Settle Up** | Calculate and execute who owes who |
| **Ledger** | Full transaction history with filters |

## Simulation Disclosure

This demo uses simulation mode for NEAR blockchain interactions. Simulated operations include:
- Wallet connections (uses testnet account patterns)
- Token deposits and swaps (realistic amounts and fees)
- Transaction hashes (generated, not on-chain)
- Settlement transfers

All simulated data is clearly labeled with a `[simulated]` badge in the UI and API responses.

## Why SplitPool for NEAR

- **Real social problem** — group money management is broken
- **NEAR-native angle** — programmable rules are what smart contracts enable
- **Consumer UX** — feels like Venmo, not a DAO dashboard
- **Intents-powered** — any token deposits via NEAR 1Click
- **Adoption driver** — social use cases bring normal people to NEAR

---

Built for NEAR Hackathon 2026 · Track 12: Social Money
