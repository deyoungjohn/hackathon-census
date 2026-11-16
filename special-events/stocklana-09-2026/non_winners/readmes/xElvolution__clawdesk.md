# Clawdesk

**Author:** [XElvolution](https://github.com/xElvolution)  
**License:** MIT  
**Hackathon:** AnsemHack Clawrena (Solana, tokenize by Sep 20 2026)

Solana claw that **trades and prices belief on a daily cycle**. The **token is the public PnL tape**, not a desk skin. Prove the claw with honest paper volume and risk rules, then unlock a ClawPump company kit (tokenomics, X post, one-pager). Judges see a company, not a meme.

## 10-second demo

1. Open `/belief` and buy YES/NO on a market
2. Open `/tape` and see the public PnL tape hash update
3. Run `/simulator` buys until kit unlock clears, then `/kit` export

## Product surfaces

| Route | Purpose |
| --- | --- |
| `/` | Landing (belief claw thesis) |
| `/belief` | Daily belief pricing |
| `/tape` | Public PnL tape (token thesis) |
| `/console` | Agent console |
| `/strategies` | Strategy builder |
| `/simulator` | Paper Solana spot sim |
| `/risk` | Risk controls |
| `/skills` | Skills marketplace UI |
| `/kit` | Gated company kit export |
| `/activity` | Activity wall |

## Stack

- Next.js App Router · TypeScript · Tailwind CSS v4
- Paper claw loop (`solana-devnet-sim` + belief markets)
- localStorage desk / tape / belief state

## Setup

```bash
cp .env.example .env.local
npm install
npm run dev
```

```bash
npm run build && npm start
```

## Honesty

- Paper belief prices and tape PnL for demos
- On-chain daily settle is the ship target (not claimed live)
- No fake token claims
- Company kit is ClawPump packaging only

## Docs

- [Architecture](docs/architecture.md)
- [Belief + tape](docs/belief-tape.md)
- [Paper simulator](docs/solana-paper-sim.md)
- [Company kit gate](docs/company-kit.md)
- [Clawrena notes](docs/clawrena.md)

## Author

Sole author: **XElvolution** (`xElvolution` on GitHub).
