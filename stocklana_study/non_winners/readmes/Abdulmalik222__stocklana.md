# Stocklana

Stocklana is a brokerage-grade equity ledger for self-custodied tokenized stocks on Solana. It explains an xStock position from raw Token-2022 balances, wallet activity, and point-in-time corporate-action multipliers.

The MVP is deliberately narrow: Apple xStock (`AAPLx`), one audited mainnet holder, live balance refresh, exact historical multiplier handling, and a wallet-address path for other AAPLx holders. It has no database, custom token, smart contract, points system, or invented cost basis.

## Why this exists

Solana xStocks use Token-2022's Scaled UI Amount extension. A dividend or split can change the economically correct balance without changing a holder's raw token units and without emitting a transfer to that holder. A conventional transfer list therefore cannot answer a basic brokerage question: “Why is this my balance?”

Stocklana keeps two quantities distinct:

```text
raw amount      = integer token-account amount / 10^decimals
economic amount = raw amount × multiplier effective at that point in time
```

Inbound transfers remain `cost basis unknown` unless a quote leg proves a purchase. The ledger never guesses.

## Mainnet proof

The technical gate passed on a real AAPLx event and a real holder:

- Mint: `XsbEhLAtcf6HdfpFZ5xEMdqW8nfAvcsP5bdudRLJzJp`
- Wallet: `41Mjig92SfveWPKkqis78hF3a75cpe96n1uuVuMAdkJF`
- Token account: `9DFQHiQDna8LFR5agGtZMKSkXDHqtA1sPDwkMtVBvkee`
- Raw balance bracketing the event: `273.11706655` AAPLx
- Previous multiplier: `1.000781855115`
- New multiplier: `1.0013934869619912`
- Effective time: `2025-11-13T23:55:00Z`
- Issuer-signed update: [`3vpENL…JiZwJ`](https://solscan.io/tx/3vpENLVgjcuwXjEgn37QFc2gJ4tRGJKNJUPi6QcjoHxVXgUfSmuwxKMV8seJCoaTAuL5gUgdJRp5jwhQnUMJiZwJ)

The raw balance is identical in the closest successful token-account transactions before and after activation:

- Before, 2025-11-13 12:07:42 UTC: [`5DBhAE…SfwLXc`](https://solscan.io/tx/5DBhAEjBzuRnzQMgLxFGyrpdSpmZf7kmo5mFYVNK6rm5yQDnU8hBiBjLPw4cu3vrQ3GtWjY3gAchJYUyhSfwLXc)
- After, 2025-11-14 12:06:02 UTC: [`43c1jE…E5MTak`](https://solscan.io/tx/43c1jEYxZYAunyHJcJKgGgihLQMATMj7hiKdByVfQ5Qw2SLD1p59Y3tfUccvsHjxQWajELPGm647MMb3aQE5MTak)

Exact calculation:

```text
before = 273.11706655 × 1.000781855115
       = 273.33060452547596 AAPLx

after  = 273.11706655 × 1.0013934869619912
       = 273.49765162133470 AAPLx

change = +0.16704709585872 AAPLx (+0.0611154013%)
```

The update transaction calls `ScaledUiAmountMintInstruction::UpdateScale` twice. The first call rolls the prior scheduled value into the current slot; the second schedules the new multiplier at Unix timestamp `1763078100`, exactly `2025-11-13T23:55:00Z`. This two-call pattern matches Solana's documented handling for consecutive scheduled multipliers.

See [docs/technical-proof.md](docs/technical-proof.md) for sources, methodology, and the collision check.

## Architecture

```text
app/ledger-screen.tsx       product screen and wallet connection
app/api/ledger/route.ts     thin read-only orchestration boundary
lib/solana.ts               deterministic Solana RPC access
lib/xstocks.ts              xStocks metadata and multiplier history
lib/equity-ledger.ts        point-in-time math and activity classification
lib/proof.ts                reproducible audited mainnet fixture
tests/                      boundary and reconciliation tests
```

There is no persistent backend. The route reads finalized Solana state and the xStocks public API, then applies pure ledger functions.

## Run locally

```bash
npm install
npm run dev
```

Open `http://localhost:3000`. The audited wallet loads by default. A dedicated RPC can be supplied through `SOLANA_RPC_URL`; the public mainnet endpoint is sufficient for the demo but can rate-limit arbitrary-wallet lookups.

## Verify

```bash
npm test
npm run build
```

## Scope and honest limitations

- The audited end-to-end story is AAPLx. Extending the asset registry is mechanical but intentionally outside this submission's correctness gate.
- An inbound transfer is `Received`, not `Bought`, unless the same transaction contains a recognized quote-asset outflow.
- An outgoing transfer is `Sent`, not `Sold`, unless a quote-asset inflow proves a sale.
- Tax lots, broker fees, offchain orders, and the cost basis of transferred-in assets cannot be recovered from Token-2022 balances alone.
- Public RPCs may rate-limit indexed owner queries. Production should use a dedicated archival RPC, but the ledger rules remain provider-independent.

## License

MIT
