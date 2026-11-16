# YAPITAL

**Put money where your mouth is.** Yapital turns public market opinions into collateralized, oracle-settled records on Solana.

An analyst publishes a relative-performance claim such as “TSLA beats QQQ by 8% in seven days” and locks a tokenized stock as collateral. Other wallets support or oppose the claim with the same asset. Pyth supplies the starting and ending prices. The Solana program pays the winning side pro rata and updates the analyst's Bayesian reputation score.

## Live Devnet deployment

| Resource | Address |
| --- | --- |
| Yapital program | [`9qixc5YUjYiZrrmiZ6Msnm9TmXccfk5UcF8h2ggK55xF`](https://explorer.solana.com/address/9qixc5YUjYiZrrmiZ6Msnm9TmXccfk5UcF8h2ggK55xF?cluster=devnet) |
| Deployment transaction | [`5Q5pPN…FnPWW`](https://explorer.solana.com/tx/5Q5pPNmQGGxw6zBwi7zWEHMTXbMhimeaAUgYJ8CdoycXmv4T4vV34ATTc63jFZ3qKkvSAYUHV5mvRMc36WaFnPWW?cluster=devnet) |
| Demo dTSLA mint | [`6T2fMh…ifVEuu`](https://explorer.solana.com/address/6T2fMhjY6M3KKd2qUzgrVpmAYybWxYPwLojyUvifVEuu?cluster=devnet) |
| Demo dUSDC mint | [`2viVur…G6FYR`](https://explorer.solana.com/address/2viVuroA56G6p69BetD13hHciNwge6LvrbNBSYUG6FYR?cluster=devnet) |
| Open TSLA/QQQ prediction | [`356ySs…LSMXi`](https://explorer.solana.com/address/356ySsur4sdXiEYaSinZzZjoLXivoCZcg5RfqjdLSMXi?cluster=devnet) |
| Interactive challenge proof | [`4cPLCZ…Zf54So`](https://explorer.solana.com/tx/4cPLCZ9xmJacaRzyoSPu789kPy8rNDQSiExP7o6GzRBKAcd1PbxAuwphFaux17TUmY29tHXk1mhxiXv4Y6Zf54So?cluster=devnet) |
| Settled TSLA/QQQ prediction | [`3M7fFA…Bdqr1`](https://explorer.solana.com/address/3M7fFAx3fmYHk4RNrWhTm2vt6xbvHXMJpAj5i1xBdqr1?cluster=devnet) |
| Settlement proof | [`5HvQCW…V3SdVT`](https://explorer.solana.com/tx/5HvQCWvEQ3eZgdHSjqsjH8XDqx93nHTbkZp5cdt2CMJ6Tei71ErucEom68AGHzMFtbfbcxxKDNvsEt8XmDV3SdVT?cluster=devnet) |
| Meteora DBC config | [`87vvZL…E5Zqb`](https://explorer.solana.com/address/87vvZLWsLfEbURD3QRC3wYxT3mmYticJDgtkXjME5Zqb?cluster=devnet) |
| YAP base mint | [`7GaAVT…f9moK`](https://explorer.solana.com/address/7GaAVTrnafzooLMbdNpYguiiGgkoWE3ccrFtwKBf9moK?cluster=devnet) |
| YAP/SOL DBC pool | [`A5MdQk…Fgtg4`](https://explorer.solana.com/address/A5MdQkusdZSz49qkBVmYsrT2DPXLfaBxnHWBabhFgtg4?cluster=devnet) |

The final local SBF binary and bytes downloaded from Devnet have the same SHA-256: `c8f64a641c73159c0b8efa22ccee3fb8e870125c4103c977edc054cb30157cd6`.

## Architecture

```mermaid
flowchart LR
    A[Analyst wallet] -->|claim + dSTOCK stake| Y[Yapital Anchor program]
    C[Challenger wallets] -->|support / oppose stake| Y
    P[Pyth Core signed updates] -->|start + expiry prices| Y
    Y --> V[Prediction-owned SPL vault]
    Y --> R[Bayesian reputation ledger]
    V -->|pro-rata payout| W[Winning wallets]
    M[Meteora DBC] -->|YAP liquidity lifecycle| UI[Next.js arena]
    CP[ClawPump paid mainnet path] -.->|supported stock quote pair| UI
    R --> UI
```

### On-chain state and instructions

- `AnalystProfile`: wallet, display name, calls made, calls settled, correct calls, reputation basis points.
- `Prediction`: Pyth feed IDs and snapshots, benchmark margin, expiry, common collateral mint, both pools, vault, settlement result.
- `Challenge`: one support or oppose position per wallet per prediction, with a claimed flag.
- `initialize_profile`, `create_prediction`, `challenge_prediction`, `settle_prediction`, `claim_analyst`, and `claim_challenge` cover the complete lifecycle.
- Vault authority is the prediction PDA. All transfers use checked SPL or Token-2022 transfers. Settlement is permissionless after expiry and requires fully verified Pyth prices no more than 120 seconds old.
- Returns are relative to a benchmark. If TSLA rises 10% while QQQ rises 3%, the excess return is 7%.
- Reputation uses a Bayesian prior of two successes and two failures, so one lucky call cannot produce a perfect score.

## Run locally

Requirements: Node 24+, Rust, Solana CLI 2.2+, and Anchor 0.31.1.

```bash
npm install
cp .env.example .env
npm run dev
```

Open `http://localhost:3000`. The arena includes presentation data immediately and overlays live Devnet/Pyth state when configured. A Phantom wallet can create its real profile on the deployed program.

For the interactive challenge demo, connect Phantom on Devnet, open the live TSLA/QQQ call, and click **Get 100 dTSLA + Devnet SOL** once. Then choose Support or Oppose and approve the transaction. The faucet only tops the wallet up to 100 dTSLA and 0.02 Devnet SOL.

### Rebuild the program

```bash
anchor build
cargo test --workspace
```

The lockfile pins several transitive crates because Solana CLI 2.2.21 bundles Rust/Cargo 1.84 while newer releases in those dependency ranges require Rust 2024.

### Reproduce the complete Devnet flow

1. Copy `.env.example` to `.env` and set `PYTH_API_KEY` to a trial key from [Pyth Terminal](https://app.pyth.com/).
2. Fund the configured wallet with Devnet SOL.
3. Create fresh demo collateral if desired: `npm run demo:assets`.
4. Run `npm run demo:e2e`.

The script creates or reuses the analyst profile, posts fully verified TSLA and QQQ Pyth updates, creates a 22-second prediction, funds a challenger, places an opposing position, waits for expiry, posts final updates, settles, claims both positions, and prints the new reputation.

The assets deployment file retains the earlier dNVDA addresses solely as rollback history. The active demo reads `dtsla` and `NEXT_PUBLIC_DTSLA_MINT`.

Pyth changed Hermes authentication on August 26, 2026. A key is now required for every Hermes caller. The demo uses TSLA and QQQ because both feeds are included in the current Pyth Terminal trial; the API route keeps the key server-side.

## Meteora DBC

`npm run demo:dbc` validates the complete curve locally without sending a transaction. It configures:

- a fixed linear fee scheduler from 3% to 0.5%;
- dynamic fees;
- 20% supply at migration;
- DAMM v2 migration; and
- permanently locked partner and creator liquidity.

The checked-in deployment records the live Devnet config and YAP mint. Run `npm run demo:dbc -- --send` to create another YAP/SOL config and pool. SOL is the quote asset because arbitrary mock quote mints require a Meteora-issued token badge. On mainnet, a stock-paired launch must use a quote mint already admitted by the venue.

## ClawPump integration boundary

`npm run clawpump:preflight` calls the official read-only `GET /api/v1/pump-pairs` catalogue with a `cpk_` key. If `CLAWPUMP_QUOTE_MINT` is set, it verifies the stock mint is currently approved. It intentionally cannot launch or pay.

ClawPump's documented custom-pair launch is mainnet-only and paid. The exact launch requires a free partner key, an owned ClawPump agent, an approved quote mint, a hosted token image, and SOL or x402 payment. Those are external account and payment steps, so they are isolated from the fully testable Devnet protocol.

## Commands

| Command | Purpose |
| --- | --- |
| `npm run dev` | Start the Next.js app |
| `npm run build` | Production frontend build |
| `npm run typecheck` | TypeScript validation |
| `npm test` | Settlement and payout unit tests |
| `npm run anchor:build` | Compile the Solana SBF program and IDL |
| `npm run demo:assets` | Create dTSLA Devnet collateral and reuse or create dUSDC |
| `npm run demo:e2e` | Execute the full oracle-to-payout Devnet simulation |
| `npm run demo:open` | Create a 30-day challengeable TSLA/QQQ prediction |
| `npm run demo:dbc` | Validate the Meteora DBC curve |
| `npm run clawpump:preflight` | Read the current ClawPump pair catalogue |

## Source map

- `programs/yapital/src/lib.rs` — Anchor program, state, math, and Rust tests.
- `scripts/run-devnet-demo.ts` — executable end-to-end proof.
- `scripts/create-demo-assets.ts` — reproducible SPL collateral.
- `scripts/create-dbc-market.ts` — Meteora curve and optional Devnet pool creation.
- `scripts/clawpump-preflight.ts` — non-paying ClawPump compatibility check.
- `deployments/devnet-tsla-qqq-demo.json` — reproducible TSLA/QQQ lifecycle proof.
- `app/components/dashboard.tsx` — wallet-enabled judging interface.
- `app/api/market-data/route.ts` — server-side authenticated Pyth proxy.

## Security notes

This is hackathon software and has not been audited. The program prevents duplicate claims, uses PDA-owned vaults, checks oracle freshness/feed identity/exponents, and limits account relationships through Anchor constraints. Integer division can leave tiny token dust in a vault; production deployment should add claimant accounting and a deterministic final dust sweep. Production operation should also use a private RPC provider, remove mint authority from real collateral, add transaction monitoring, and complete an independent audit.

## Primary resources

- [Stocklana hackathon](https://hackathons.solana.com/hackathons/stocklana)
- [Solana Devnet](https://solana.com/docs/references/clusters)
- [Anchor documentation](https://www.anchor-lang.com/docs)
- [Pyth Solana guide](https://docs.pyth.network/price-feeds/use-real-time-data/solana)
- [Pyth Core 2026 upgrade](https://docs.pyth.network/price-feeds/core/upgrade/preparing)
- [Meteora Dynamic Bonding Curve](https://docs.meteora.ag/developer-guide/guides/dbc/overview)
- [ClawPump Partner API](https://clawpump.tech/developers)

## License

MIT
