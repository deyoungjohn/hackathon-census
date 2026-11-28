# PayLink

Invoices you send as a link. Your client pays in any token on any chain, and you receive the exact invoice amount in USDC on NEAR.

PayLink is built for freelancers and small businesses who bill clients in other countries. Settlement runs on [NEAR Intents](https://docs.near-intents.org/) through the 1-Click API, so there is no custom smart contract and PayLink never holds anyone's funds.

Built at **NEAR HACKATHON 2026**, Real-World Money track.

## Demo

Watch the demo video: **[PayLink demo on X](https://x.com/light_senpaii_/status/2121726673565405372?a=23OCtiu039Z1AA7UB7k&s=20)**

It walks through creating an invoice, the client's pay page with a live NEAR Intents quote, and how the backend tracks each payment.

## Why PayLink

A developer in Lagos finishes a project for a client in Berlin. International wires take days and lose money to fees and exchange rates, payment platforms are restricted in many countries, and a client who pays in crypto usually holds a different token on a different chain from the one the freelancer wants.

PayLink removes that friction. The freelancer sends one link. The client pays with whatever they already hold. The freelancer gets stable dollars in their NEAR account, for exactly the amount on the invoice.

## Features

- **Invoices as links.** Create an invoice (client, amount in USD, description, due date) and share its link anywhere.
- **Pay with almost anything.** Clients choose from about 200 tokens across 30+ chains, including NEAR-native USDT and wNEAR, served live by NEAR Intents.
- **Exact amount, every time.** Quotes are `EXACT_OUTPUT`: the freelancer receives exactly the invoiced USDC, and the client's amount covers the swap.
- **No custody.** Clients send from their own wallet to a one-time deposit address. PayLink never connects to a wallet or touches funds.
- **Live status.** The pay page moves from *waiting* to *received* to *converting*, then becomes a receipt with a link to the NEAR Intents Explorer.
- **Freelancer dashboard.** Every invoice with its status. Filter by unpaid, paid or failed, and see what's outstanding at a glance.
- **Refund-safe.** If too little arrives or a swap fails, the client is refunded to their own address and can pay again from the same link.
- **Mobile-first pay page.** Big copyable address, QR code, countdown and plain-language errors.

## How it works

```
Client's wallet ──(sends e.g. 1.016 USDT)──▶ one-time 1-Click deposit address
                                                   │
                              NEAR Intents: market makers fill the swap
                                                   │
Freelancer's NEAR account ◀──(exactly 1.00 USDC)───┘
```

1. **Quote.** The client picks a token. PayLink asks 1-Click for a quote that delivers exactly the invoice amount of USDC to the freelancer's NEAR account. 1-Click returns a signed quote with a one-time deposit address.
2. **Deposit.** The client sends the quoted amount from their own wallet.
3. **Swap and delivery.** 1-Click detects the deposit, swaps through NEAR Intents and sends USDC to the freelancer.
4. **Tracking.** PayLink watches the payment's status and marks the invoice **Paid** when it settles.

| 1-Click status | Invoice shows |
| --- | --- |
| `PENDING_DEPOSIT` | Unpaid |
| `KNOWN_DEPOSIT_TX`, `PROCESSING` | Payment in progress |
| `SUCCESS` | Paid |
| `INCOMPLETE_DEPOSIT`, `FAILED` | Payment failed |
| `REFUNDED` | Refunded |

Statuses only ever move forward, and **Paid** is final.

## NEAR technology

| | How PayLink uses it |
| --- | --- |
| **NEAR Intents (1-Click API)** | Token list, `EXACT_OUTPUT` quotes with deposit addresses, payment status and deposit submission, through `@defuse-protocol/one-click-sdk-typescript` |
| **USDC on NEAR** | The settlement asset for every invoice, resolved at runtime from the 1-Click token list |
| **NEAR accounts** | The freelancer's identity and payout address (named, `.tg` and implicit accounts) |
| **NEAR Intents Explorer** | Every receipt links to its swap on `explorer.near-intents.org` |

## Architecture

```mermaid
flowchart LR
  subgraph Web["apps/web · Next.js"]
    PP["Pay page /pay/:id"]
    DB["Dashboard & new invoice"]
  end
  subgraph API["apps/api · Fastify"]
    R["Invoices · Pay · Tokens · Payments"]
    OC["OneClick service"]
    J["Status poller (every 15 s)"]
  end
  PG[("PostgreSQL")]
  ONE["1-Click / NEAR Intents"]
  W["Client's wallet"]
  N["Freelancer's NEAR account"]

  PP --> R
  DB --> R
  R --> PG
  R --> OC
  J --> OC
  J --> PG
  OC --> ONE
  W -- "deposit" --> ONE
  ONE -- "USDC" --> N
```

The backend is organised by feature. Each feature folder holds its own `router → controller → service → repository`, with Zod validation and an OpenAPI description next to it. Only repositories talk to the database, and only `Features/OneClick/service.ts` talks to 1-Click.

A few decisions worth knowing:

- **Money is never a float.** USD amounts are decimals in the database and strings over the wire; token amounts are integers in their smallest unit.
- **Signed quotes are stored.** Each payment keeps 1-Click's full signed quote, which 1-Click needs to resolve disputes.
- **Status stays fresh without extra infrastructure.** A `node-cron` job inside the API checks open payments every 15 seconds, and opening an invoice triggers an immediate refresh.
- **Safe to run twice.** Status updates are conditional on the status that was read, so a repeated check can never move a payment backwards.
- **Two deadlines.** Clients get a 15-minute window to send; 1-Click keeps the address active for three days, so PayLink keeps watching long enough to catch a late payment.
- **Outages are handled.** If 1-Click is unreachable, the API answers with a clear "try again in a minute" and changes nothing.

## Tech stack

| Layer | Tools |
| --- | --- |
| API | Node.js 24, TypeScript, Fastify, Zod, node-cron |
| Database | PostgreSQL, Prisma |
| Payments | NEAR Intents 1-Click SDK |
| Web | Next.js, React, Tailwind CSS, Motion, Radix UI |
| Docs & tests | OpenAPI / Swagger UI, Vitest |
| Tooling | pnpm workspaces, ESLint, Prettier |

## Getting started

### Prerequisites

- Node.js 24 and pnpm 11
- PostgreSQL running locally

### Installation

```sh
git clone https://github.com/Olusegun-Light/PayLink.git
cd PayLink
pnpm install
cp apps/api/.env.example apps/api/.env
cp apps/web/.env.example apps/web/.env
```

If your database isn't at `postgresql://postgres@localhost:5432/paylink`, set `DATABASE_URL` in `apps/api/.env`.

### Database

```sh
pnpm --filter @paylink/api exec prisma migrate deploy
pnpm --filter @paylink/api seed
```

The seed adds demo invoices for `demo-freelancer.near`.

### Run

```sh
pnpm dev
```

- Web app: http://localhost:3000
- API: http://localhost:4000
- API docs (Swagger): http://localhost:4000/docs

### Run modes

| Command | Use it for |
| --- | --- |
| `pnpm dev` | Live token list and prices; quotes are previews and no deposit address is created |
| `ONECLICK_DRY_RUN=false pnpm dev` | Real quotes with real deposit addresses. There is no testnet, so keep real payments small |
| `ONECLICK_MODE=mock ONECLICK_DRY_RUN=false pnpm dev` | Offline demo: sample tokens, and the whole flow through to a receipt without any funds |

### Configuration

Main settings in `apps/api/.env`:

| Variable | Description |
| --- | --- |
| `DATABASE_URL` | PostgreSQL connection string |
| `ONECLICK_DRY_RUN` | `true` for preview quotes, `false` for real deposit addresses |
| `ONECLICK_MODE` | `live` (default) or `mock` |
| `ONECLICK_JWT` | Optional 1-Click partner key from [partners.near-intents.org](https://partners.near-intents.org/) |
| `COINGECKO_API_KEY` | Optional key for token logos |
| `WEB_ORIGIN` | Web app URL allowed by CORS |

The web app needs `NEXT_PUBLIC_API_URL` in `apps/web/.env` (default `http://localhost:4000`). Every option is documented in the `.env.example` files.

## Usage

**As a freelancer**

1. Open http://localhost:3000 and enter your NEAR account, or choose **Look around with the demo account**.
2. Select **New invoice**, fill in the client, amount and due date, and select **Create invoice and get link**.
3. Select **Copy link** and send it to your client.
4. Track it on the dashboard. Use the **Unpaid**, **Paid** and **Failed** tabs to filter.

**As a client**

1. Open the link to see the invoice.
2. Select **Choose a token**, pick what you hold, and enter your refund address on that chain.
3. Select **Get payment address**.
4. Send the exact amount shown to the address shown, before the countdown ends.
5. Keep the page open. It updates by itself and turns into a receipt once the payment settles.

To try the whole flow without a wallet, start in mock mode, pay an invoice, and paste any text into **Already sent it?**. The page runs through to a receipt within a few seconds.

## API

Interactive documentation for every endpoint is served at **`/docs`**.

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/invoices` | Create an invoice |
| `GET` | `/invoices?freelancerAccount=&paymentState=` | List invoices; filter by `unpaid`, `paid` or `failed` |
| `GET` | `/invoices/:id` | Get an invoice with its payments |
| `PATCH` | `/invoices/:id` | Update an unpaid invoice |
| `POST` | `/invoices/:id/send` | Mark an invoice as sent |
| `DELETE` | `/invoices/:id` | Delete an invoice with no payment attempts |
| `GET` | `/pay/:id` | Public view of an invoice for the pay page |
| `GET` | `/tokens` | Tokens a client can pay with |
| `POST` | `/invoices/:id/quote` | Get a payment quote and deposit address |
| `POST` | `/payments/:id/deposit` | Submit the client's transaction hash to speed up processing |

Errors share one shape:

```json
{ "error": { "code": "NOT_FOUND", "message": "Invoice not found" } }
```

## Project structure

```
PayLink/
├── apps/
│   ├── api/                  Fastify API
│   │   ├── prisma/           Database schema and migrations
│   │   ├── scripts/          oneclick-probe.ts: dry quotes against the live 1-Click API
│   │   └── src/
│   │       ├── Features/     Invoices, Payments, Pay, Tokens, OneClick, CoinGecko, Health
│   │       ├── jobs/         Payment status poller
│   │       ├── Routes/       Route registration
│   │       ├── Seed/         Demo data
│   │       └── Utils/        Errors, logging, OpenAPI
│   └── web/                  Next.js app
│       └── src/
│           ├── app/          Dashboard, new invoice and pay pages
│           ├── components/   UI components
│           └── lib/          API client and helpers
└── packages/
    └── shared/               Zod schemas and types shared by the API and web app
```

## Testing

```sh
pnpm check
```

Runs linting, type checks and the test suite. API tests use a separate database (`paylink_test`) and never call 1-Click.

## Project status

The full payment flow is implemented. It has been verified against the live 1-Click API up to issuing a real deposit address; a funded mainnet payment was not completed within the hackathon window.

## Roadmap

- Sign in with a NEAR wallet, including gasless sign-in through meta transactions
- Check that a NEAR account exists when an invoice is created
- One-tap "Pay with wallet" for clients
- An AI assistant that drafts payment reminders and answers "who owes me?"
- PDF receipts
- Dark theme and a hosted demo
- Local currency off-ramps, starting with naira

## Known limitations

- Freelancers enter their NEAR account instead of signing in, so anyone who knows an account name can see its invoices.
- During a swap, funds are briefly held by 1-Click's swapping agent.
- Clients copy the address and amount manually or scan a QR code.
- On very small invoices, swap costs are a noticeable share of the amount (about 1.6% on $1).
