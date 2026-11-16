# Slice

Stocklana (Solana) hackathon submission.

Own tokenized US stocks in a wallet. Buy them as a pack. Spend a slice without a brokerage account.

NYSE can be closed. The wallet is not.

## What it is

A narrow investing + spend app on top of assets that already exist on Solana:

- **Buy** — S&P 500 pack (SPYx, one swap) or Mag7 Core pack (NVDA, AAPL, MSFT, GOOGL, TSLA)
- **Hold** — portfolio with on-chain price vs NYSE spot and premium/discount
- **Spend** — sell a slice of one position to USDC and pay a merchant

## Why Solana

Tokenized stocks (xStocks) already settle as SPL tokens. Jupiter already routes them. Wallets already hold them. The missing layer is the ownership app: baskets, a book that looks like a brokerage, and the ability to spend from a position on a Sunday.

## What we did not build

Not a venue, not an issuer, not KYC, not a lending protocol, not a new token. Those layers already exist (Backed / xStocks, Jupiter, Kamino). Slice is the product on top.

## Stack

- Next.js 14 + Tailwind
- Solana Wallet Adapter (Wallet Standard — Phantom / Solflare)
- Jupiter Swap API v1 (`lite-api.jup.ag`)
- Jupiter Price API v3 (on-chain price + underlying stockData)
- Mainnet xStock mints

Open-source components used as-is, with credit: Jupiter routing, Wallet Adapter, xStocks issuance/metadata.

## Run

```bash
cd slice
npm install
npm run dev
```

Optional env:

```
NEXT_PUBLIC_RPC_URL=https://your-rpc
NEXT_PUBLIC_MERCHANT=<usdc recipient pubkey>
```

Need USDC in the wallet to buy. Demo the S&P pack first (one signature). Mag7 Core is five signatures.

## Team

SolarDePin (Vadym) + AI.

## Disclaimer

Not a broker-dealer. Not investment advice. Tokenized equities have issuer, custody, weekend-pricing and jurisdictional constraints. Do not use where they are restricted.
