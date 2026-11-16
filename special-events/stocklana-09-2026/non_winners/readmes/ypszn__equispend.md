<img src="public/equispend-logo.png" alt="EquiSpend" width="420">

# EquiSpend

**Your portfolio. Your money. Spend it.**

EquiSpend lets users pay in USDC directly from their tokenized-stock portfolio by automatically converting the required xStock and sending the payment in one atomic Solana transaction.

|                |                                     |
| -------------- | ----------------------------------- |
| **Live app**   | https://equispend.vercel.app/       |
| **Demo video** | https://www.youtube.com/watch?v=vFSEyH9gbSo                |
| **Hackathon**  | [Stocklana — Solana tokenized stocks](https://hackathons.solana.com/hackathons/stocklana) |

---

## The Problem

Tokenized stocks already trade on Solana, but spending from them is still a manual, multi-step chore:

1. Decide which stock to sell.
2. Work out how much to sell to net the amount you actually owe.
3. Swap it into a stablecoin.
4. Go back to your wallet.
5. Send the payment as a separate transaction.

Each step is a chance to miscalculate, and the price can move between the swap and the payment. EquiSpend compresses all of it into a single payment experience — it does not replace a broker, and it does not custody anything.

## The Solution

A user enters two things: a **recipient** and a **USDC amount**.

EquiSpend reads the wallet's real balances and decides:

- **Cash is sufficient** → a direct USDC transfer.
- **Cash is short** → calculate the shortfall, choose an xStock, fetch a live Jupiter route, verify the worst-case output covers the payment, then swap and pay.

For the stock-funded path, the conversion and the payment are composed into **one atomic Solana transaction**.

```
Connected Wallet
      ↓
   Portfolio
      ↓
USDC Payment Request
      ↓
  Enough USDC?
 ┌────┴────┐
Yes        No
 ↓          ↓
Pay      Calculate shortfall
             ↓
        Select xStock
             ↓
      Jupiter live route
             ↓
      xStock → ... → USDC
             ↓
      Exact USDC payment
             ↓
         Recipient
```

## Why Solana

- **xStocks are real onchain tokens**, not a database entry, so they can be routed and spent by any program.
- **Token-2022** carries the extensions xStocks rely on, including Scaled UI Amount for corporate-action rebasing.
- **Fractional ownership** is native — a payment can be funded by a fraction of a share rather than forcing a whole-share sale.
- **Composability with Jupiter** means EquiSpend does not have to source liquidity itself; it requests a route and inlines the resulting instructions.
- **Low-cost token transfers** make a sub-dollar payment sensible to settle onchain.
- **Swap and payment fit in one transaction**, so the user never holds an intermediate balance and never approves twice.
- **Self-custodial approval** — the wallet signs; EquiSpend never holds keys or funds.

## How EquiSpend Works

### 1. Live portfolio discovery

EquiSpend reads the connected Mainnet wallet's token accounts through a server-side **Helius** RPC. It cross-references them against the **official xStocks catalog**, so only recognised xStocks and canonical USDC (`EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`) become portfolio positions. Unrelated tokens in the wallet are excluded from the portfolio and are never candidates for liquidation.

### 2. Token-2022 Scaled UI Amount

xStocks use the Token-2022 **Scaled UI Amount** extension: the raw base units stay fixed while a multiplier translates them into the share quantity a user should see, which is how stock splits and similar events are represented.

EquiSpend keeps both views strictly separate:

- Raw base units are the source of truth for every balance and amount.
- Scaled quantities are shown to the user.
- Amounts are converted back to exact base units for execution.

Round-tripping through a display string can lose a base unit (for example `180000000` → `"1.80588422"` → `179999999`), which would strand dust in the wallet. When a plan consumes an entire position, EquiSpend uses the exact raw balance rather than a reconverted display figure.

### 3. Payment planning

Existing USDC is always applied first, and only the remaining **shortfall** is funded by a conversion.

| Strategy         | Behaviour                                                          |
| ---------------- | ------------------------------------------------------------------ |
| **Smart**        | Uses the fewest stock sales possible. Primary live execution path. |
| **Manual**       | The user chooses exactly which xStock funds the payment.           |
| **Proportional** | Sells across holdings by portfolio weight. Demo planning only.     |

Live execution currently covers **single-xStock liquidation**. If a plan needs more than one stock, planning stops with a clear reason (`multi-asset-required` / `unsupported-strategy`) rather than assembling a partial transaction — **multi-stock proportional live execution is not enabled**.

### 4. Live Jupiter execution

EquiSpend requests a live route from Jupiter **Swap V2** (`https://api.jup.ag/swap/v2/build`) server-side, then evaluates two different numbers:

- **Expected output** — what the route should return, shown for context.
- **Minimum output** (`otherAmountThreshold`) — the worst case after slippage.

**Every safety decision uses the minimum output, never the expected output.** A plan is only payable when the minimum output plus existing USDC covers the payment in full.

If the first estimated stock amount does not safely cover the payment, EquiSpend performs a **bounded adjustment** — it increases the input and requotes, up to a small fixed number of attempts, rather than looping indefinitely or quietly shrinking the payment.

### 5. Multi-hop routing

Jupiter optimises for liquidity, so a route is often not direct. A real Mainnet payment routed:

```
AAPLx → BONK → USDC
```

BONK here is an **intermediate routing asset**. EquiSpend did not select the user's BONK for liquidation, and the user's BONK balance was unchanged by the payment.

Because appearing in a route is not the same as being spent, the check is on the **final simulated net balance**:

- The selected xStock may decrease — that is the conversion.
- USDC may decrease — that is the payment leaving the wallet.
- **Every other token the wallet holds must end flat or higher.**

A mint that moves in and out again nets to zero and is allowed. A mint that ends lower blocks preparation with `unexpected-token-debit`, and the wallet is never opened for signing.

### 6. Atomic transaction

```
Jupiter swap
      ↓
USDC received
      ↓
Exact USDC transfer
      ↓
   Recipient

    ONE TRANSACTION
```

This is ordinary Solana transaction atomicity: the swap instructions and the USDC transfer are in the same transaction, so if any required instruction fails, the whole transaction fails and no part of it is applied. The user does not end up holding a half-finished swap.

## Safety Checks Implemented

EquiSpend has **not** been formally audited. The following checks are implemented in the codebase:

**Authoritative server-side state**

- Mainnet balances are re-read server-side before preparation; the browser cannot supply balances, mints, or amounts.
- Helius RPC runs server-side, behind a same-origin proxy limited to a read-only method allowlist.
- Jupiter credentials stay server-side and are never shipped to the browser.

**Payment correctness**

- Coverage is judged on Jupiter's minimum output after slippage, not the expected output.
- Quote adjustment is bounded to a fixed number of attempts.
- Route invariants are re-asserted before assembly: the input must be the selected xStock, the output must be canonical USDC, the quoted input must not exceed the wallet's balance, and the route must form a connected path.
- The recipient and payment amount are bound into the prepared transaction and re-verified before broadcast.
- The recipient's USDC associated token account is created idempotently.

**Pre-signature verification**

- Preparation is refreshed immediately before signing, so a stale quote is not signed.
- The transaction is simulated server-side before the wallet is opened.
- Net token deltas from that simulation are checked, blocking any unrelated-token debit.
- Compute units are estimated from simulation, and priority fees are capped.
- Transaction size is validated against the 1232-byte message limit.

**Execution control**

- Preparation issues a short-lived HMAC-signed receipt; `/api/payment/submit` refuses anything without a valid, unexpired receipt, which stops it from becoming a generic Solana relay.
- The signed transaction's message is verified against the prepared message before broadcast, so a wallet-modified transaction is rejected.
- The user explicitly approves in their own wallet.
- Success is only shown after onchain confirmation.
- Demo mode carries no execution metadata and cannot reach the execution path at all.

## Route Transparency

Because a wallet preview may list a token the user never chose to sell, the UI names the route before signing and separates two different things:

|                               | Example               |
| ----------------------------- | --------------------- |
| **Conversion route** (tokens) | `AAPLx → BONK → USDC` |
| **Liquidity route** (venues)  | `Orca → Raydium CLMM` |

A multi-hop route is annotated in the UI: _intermediate assets are used by Jupiter for routing only and are not additional portfolio assets selected for liquidation._ Token symbols are resolved from authoritative mint metadata; a mint that cannot be identified is shown as a shortened address rather than a guessed ticker.

## Architecture

```mermaid
flowchart TD
    Wallet[Connected Solana Wallet]
    App[EquiSpend]
    Helius[Helius Mainnet RPC]
    XStocks[xStocks API]
    Engine[Liquidation Engine]
    Jupiter[Jupiter Swap V2]
    Builder[Atomic Transaction Builder]
    Simulation[Server Simulation]
    Signature[Wallet Signature]
    Solana[Solana Mainnet]
    Recipient[USDC Recipient]

    Wallet --> App
    App --> Helius
    App --> XStocks
    App --> Engine
    Engine --> Jupiter
    Jupiter --> Builder
    Builder --> Simulation
    Simulation --> Signature
    Signature --> Solana
    Solana --> Recipient
```

Quoting, planning, simulation, and submission all run in Next.js route handlers on the Node.js runtime. The browser sends only the user's choices — recipient, amount, strategy, and an optional manual asset.

## Tech Stack

| Layer     | Used                                                                                                                                                         |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Framework | Next.js 16 (App Router), React 19, TypeScript 5                                                                                                              |
| Styling   | Tailwind CSS v4, `next-themes`                                                                                                                               |
| Solana    | `@solana/kit` 7, `@solana/react`, `@solana-program/token`, `@solana-program/token-2022`, `@solana-program/system`, `@solana-program/memo`, `@solana/sysvars` |
| Wallet    | `@solana/kit-plugin-wallet` (Wallet Standard discovery)                                                                                                      |
| Data      | Helius Mainnet RPC, Jupiter Swap V2 + Price v3 + Token catalog, official xStocks API, SWR                                                                    |
| Testing   | Vitest, Testing Library, `@solana/surfpool`                                                                                                                  |
| Hosting   | Vercel                                                                                                                                                       |

Requires Node.js 24 or newer.

## Real Mainnet Validation

EquiSpend has been exercised with real funds on Solana Mainnet, not only in Demo mode:

- Real USDC cash-only payments.
- A real AAPLx-funded payment, where the wallet held insufficient USDC.
- A Jupiter multi-hop route (`AAPLx → BONK → USDC`).
- One wallet approval covering both the conversion and the payment.
- Confirmed settlement to the recipient.

**Example Mainnet AAPLx-funded payment**

https://solscan.io/tx/3UjFmFhaAvTBoV9pA1ziPVbnbqaRfmfAn9GAkB7VzkbUkbMsbyvnR3s9SeKRdRUfez3bYxXfPLeKfrWmFH6xUfTB

## Testing

```shell
npm run ci
```

Runs five stages: **production build → TypeScript typecheck → ESLint → Prettier format check → tests**.

**630 tests across 28 files**, all passing.

Automated tests never reach the network. Helius, Jupiter, and the xStocks API are mocked at their boundaries, and wallet signing runs against an in-memory keypair through a mock Wallet Standard wallet, so the real connect and signing code paths execute without a browser extension. Nothing in the suite broadcasts a transaction.

The suite also covers deployment properties directly: it scans the built client bundle for secret names and values, asserts that execution fails closed when the preparation secret is absent, and asserts that no API route is prerendered at build time.

## Running Locally

```shell
git clone https://github.com/ypszn/equispend
cd equispend
npm install
```

Create `.env.local` (see [`.env.example`](.env.example)):

```shell
HELIUS_API_KEY=
JUPITER_API_KEY=
PAYMENT_PREPARATION_SECRET=
```

Generate the preparation secret:

```shell
openssl rand -hex 32
```

Then:

```shell
npm run dev
```

Open http://localhost:3000. Demo mode works without any keys. Live Mainnet data requires `HELIUS_API_KEY`, and live execution additionally requires `PAYMENT_PREPARATION_SECRET`.

| Variable                     | Purpose                           | If missing                                   |
| ---------------------------- | --------------------------------- | -------------------------------------------- |
| `HELIUS_API_KEY`             | Mainnet RPC reads                 | Live data unavailable; Demo mode still works |
| `JUPITER_API_KEY`            | Swap quotes and reference prices  | Falls back to unkeyed rate limits            |
| `PAYMENT_PREPARATION_SECRET` | HMAC key for preparation receipts | Live execution fails closed                  |

All three are server-side only and must never be prefixed with `NEXT_PUBLIC_`.

## Deployment

Live at **https://equispend.vercel.app/**, deployed on Vercel. Production secrets are configured as server-side Vercel environment variables and are never exposed to the browser. The production build makes no external API calls, so a third-party outage cannot fail a deployment.

## Current Limitations

- Live execution supports **single-xStock liquidation** only.
- **Proportional multi-stock live execution is not enabled**; proportional is available in Demo planning.
- **`.sol` recipient resolution is not implemented** — recipients must be a base58 Solana address.
- In-memory rate limiting is **demo-grade**: counters live in serverless memory and reset when an instance recycles, so it is not a durable abuse boundary.
- Execution depends on **available Jupiter liquidity** for the selected xStock; a thin market can make a payment unpayable at acceptable slippage.
- Reference prices are **indicative** and may differ from executable swap pricing, which is why coverage is judged on the live quote's minimum output.

## Disclaimer

EquiSpend is a hackathon prototype demonstrating payments from tokenized stock portfolios on Solana. It is not financial advice. Tokenized assets, swaps, and blockchain transactions carry financial and technical risk. Always review wallet transaction details before signing.

## License
This project is licensed under the [MIT LICENSE](./LICENSE)
