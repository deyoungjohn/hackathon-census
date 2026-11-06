# Stocklane

**Own the market 24/7.** Recurring buys + portfolio for [Backed.fi xStocks](https://xstocks.com) on Solana.

Built for [Stocklana](https://hackathons.solana.com/hackathons/stocklana) ($100K · deadline **18 Sep 2026 20:00 UTC**).

**Judges:** see [JUDGES.md](./JUDGES.md) for a 60-second walkthrough.

## Live demo

**https://kvngjamesii.github.io/stocklane/**

## Features

| Feature | Details |
|---------|---------|
| Live market | Jupiter Price v3 — AAPLx, TSLAx, NVDAx, SPYx, … + 24h change |
| Quote preview | USDC → xStock via Jupiter Swap Quote |
| DCA desk | Daily / weekly / biweekly · next run · est. USDC/mo · edit/delete · JSON export/import |
| On-chain intent | Optional Solana Memo when wallet connected |
| Portfolio | Token-2022 + SPL · USD notional · hide zeros (toggle) |
| Demo mode | Sample holdings + banners for judges (default ON) |

## Quick start

```bash
cd web
npm install
npm run dev
npm run build    # dist/ for GitHub Pages (base /stocklane/)
npm run deploy   # gh-pages
```

Optional: `VITE_SOLANA_RPC` for reliable mainnet reads.

## Stack

Vite · React · TypeScript · `@solana/wallet-adapter` · Jupiter lite APIs · Backed.fi xStock mints

## Disclaimer

Not financial advice. Tokenized stocks may be jurisdiction-restricted. DCA storage is local UX; production execution needs a keeper / limit-order hook.

## License

MIT
