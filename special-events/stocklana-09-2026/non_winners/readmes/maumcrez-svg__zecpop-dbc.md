# ZECPOP × Meteora Dynamic Bonding Curve

The Meteora DBC integration behind **[ZECPOP](https://zecpop.fun)**, a memecoin launchpad on Solana where tokens
trade against **ZEC**. Follow us on X: [@zecpopfun](https://x.com/zecpopfun).

This repo is a curated, self-contained extract of the production code. It covers everything that touches
DBC: the config builder, the anti-sniper launch fee, fee decoding and the "snipers fund the burn"
accounting, claims, quotes and graduation to DAMM v2. It also includes e2e tests that run against the
**real mainnet DBC / DAMM v2 programs** cloned into a local validator.

> ZECPOP calls the official Meteora programs through the official SDKs
> (`@meteora-ag/dynamic-bonding-curve-sdk` 1.5.12, `@meteora-ag/cp-amm-sdk` 1.4.10). No program is
> forked or redeployed.

## What ZECPOP does with DBC

| DBC feature | How ZECPOP uses it | Why |
|---|---|---|
| **Non-SOL quote mint** | Curves quoted in **ZEC** (SPL `A7bdi…QaXS`, **8 decimals**, the token NEAR Intents delivers when you bridge out of Zcash). Also Hylo leveraged tokens **xSOL / xHYPE / xBTC** (6 decimals). | ZEC holders trade and earn in ZEC, with no detour through SOL. Leveraged quotes give each launch ~3x exposure to the underlying. |
| `buildCurveWithMarketCap` | One builder for every quote. Decimals come from the quote (`TokenDecimal.EIGHT` for ZEC, `SIX` for x-tokens). Market caps are set per quote so every pair targets about the same USD curve. | The same code path serves every pair. The unit tests check that it reproduces the live mainnet thresholds exactly. |
| **Fee scheduler** (`FeeSchedulerLinear`, `ActivationType.Timestamp`) | Base fee **50% → 1% over 120 s**, in 40 periods of 3 s. | Anti-sniper "fair launch". 40×3 s is chosen so the reduction per period (12,250,000 / 1e9) divides exactly and the fee lands on **exactly** 1% (120×1 s would end at 1.000004%). |
| `collectFeeMode = QuoteToken` | Every fee accrues in ZEC (or the x-token), never in the memecoin. | Revenue for the creator and the platform is always in the quote asset. |
| `creatorTradingFeePercentage = 50` | Split of the 1% fee: **0.20% Meteora / 0.40% creator / 0.40% platform**. | "Creator first" economics. |
| `poolCreationFee = 0` | Launching is free. | The creator pays only rent. |
| Migration **DAMM v2** (`FixedBps100`) with **permanently locked LP** 50% partner / 50% creator | Graduated pools trade at a 1% fee. The locked LP positions keep paying fees to the creator and the platform after graduation. | Liquidity cannot be pulled, and both sides keep earning. |
| `swap2` + `SwapMode.PartialFill` | The buy that completes the curve is only partly filled. The fee is charged only on the part used, and the rest is refunded in the same tx. | Nobody overpays for the last slice of the curve. |
| Partner / creator claims | `claimPartnerTradingFee` for the platform. `claimCreatorTradingFee` plus `claimPositionFee` (DAMM v2) for creators, via "Claim all". | Details in [Claims](#claims). |
| `migrateToDammV2` | A fallback graduator runs next to Meteora's migrator and is idempotent. | Graduation never gets stuck. |

### "Snipers fund the burn"

During the 120 s launch window, a buyer at t≈0 pays 50%, not 1%. The fee split does not change, so the
platform's 40% share of **everything above 1%** is tracked on its own and sent **100% to buyback-and-burn**
of the platform token. The platform's normal 1%-level share sends only 30% there.

```
per trade (from EvtSwap2):   fee = trading_fee + protocol_fee + referral_fee
                             base = ceil(gross × 1%)              # what 1% would have charged
                             platformExcess = platformShare(fee) − platformShare(base)
per claim run:               burn += min(Σ platformExcess not yet allocated, ZEC received)   # 100%
                             burn += 30% × (ZEC received − that excess)
leveraged quotes:            x-token fees → ZEC (Jupiter), then the same rule at the REAL swap rate
```

`platformShare` repeats the program's integer math: protocol = floor(20%), creator = floor(50% of the
rest). The e2e checks that the sum over every event equals the on-chain `partnerQuoteFee` **exactly**.

### Measured launch-fee curve

Measured on a local validator running the real DBC program, from the fee in each `EvtSwap2`
(`e2e/launch-fee-e2e.ts`). The same values are asserted in `test/fee-math.test.ts`:

| time since activation | fee charged | platform excess (per 0.01 ZEC buy) |
|---|---|---|
| 0 s | **50%** | 0.00196 ZEC |
| 30 s | **37.75%** | 0.00147 ZEC |
| 60 s | **25.5%** | 0.00098 ZEC |
| 120 s and later | **1%** | 0 |

## Mainnet configs

All configs use the ZECPOP fee claimer, a 1% steady-state fee, a 0.40/0.40/0.20 split, DAMM v2 migration
at 1% and 50/50 locked LP.

| Config | Quote | Launch fee | Graduation threshold |
|---|---|---|---|
| [`GEJjURfaLbnMj98nKaUFtsbu8NsEKiS1SkeLrh7CFphm`](https://solscan.io/account/GEJjURfaLbnMj98nKaUFtsbu8NsEKiS1SkeLrh7CFphm) | ZEC | 50% → 1% / 120 s (anti-sniper) | 6.299 ZEC |
| [`49gcMi3imoSzs95XxB2bVASJivabBQHEQi9zfsbNWYEy`](https://solscan.io/account/49gcMi3imoSzs95XxB2bVASJivabBQHEQi9zfsbNWYEy) | xSOL (Hylo) | 50% → 1% / 120 s | 112,517.9 xSOL |
| [`CaLaL2KodYtwVy8PAGGzbbqFFLFbyxhuRcSSZiXGZfA6`](https://solscan.io/account/CaLaL2KodYtwVy8PAGGzbbqFFLFbyxhuRcSSZiXGZfA6) | xHYPE (Hylo) | 50% → 1% / 120 s | 3,750.6 xHYPE |
| [`FAPUvTd5SfYN1knQQ4wiMRaFTJmtqtP7BDNUHy93yJjW`](https://solscan.io/account/FAPUvTd5SfYN1knQQ4wiMRaFTJmtqtP7BDNUHy93yJjW) | xBTC (Hylo) | 50% → 1% / 120 s | 4,471.7 xBTC |
| [`F1CktypPm4o195zZjPgVwWkkM8FGvf38WwLvcVFkWpoc`](https://solscan.io/account/F1CktypPm4o195zZjPgVwWkkM8FGvf38WwLvcVFkWpoc) | ZEC (legacy) | flat 1% | 6.299 ZEC |
| [`FWC9S4aqLy2PnsSK6fEzyvh6kd5WLNpD7ceuDyjkNrtE`](https://solscan.io/account/FWC9S4aqLy2PnsSK6fEzyvh6kd5WLNpD7ceuDyjkNrtE) | ZEC (legacy, first launch config) | flat 1%, 0.02 SOL creation fee | 6.299 ZEC |

Legacy configs no longer get new launches. They are still claimed and graduated (`DBC_CONFIGS_ZEC_LEGACY`).

## Architecture

```mermaid
flowchart LR
  subgraph Browser
    UI[Trade panel / launch page<br/>closed source] -->|dbcQuote PartialFill<br/>launchFee countdown| SDK1[DBC SDK]
    UI -->|Claim all| CC[creatorClaims.ts]
  end
  subgraph Solana mainnet
    DBC[(Meteora DBC<br/>dbcij3…)]
    DAMM[(Meteora DAMM v2<br/>cpamd…)]
  end
  SDK1 -->|swap2| DBC
  CC -->|claimCreatorTradingFee / claimPositionFee| DBC & DAMM
  CFG[scripts/create-config.ts<br/>buildPlatformCurve] -->|createConfig| DBC
  DBC -- EvtSwap2 --> DEC[decode.ts<br/>fee + platformExcess]
  DEC --> ACC[burnBudget.ts<br/>100% excess + 30% rest]
  CLM[scripts/claim-all.ts] -->|claimPartnerTradingFee<br/>+ close empty base ATA| DBC
  CLM -->|claimPositionFee locked LP| DAMM
  CLM --> ACC
  CLM -->|x-token fees| LEV[levFees.ts<br/>Jupiter → ZEC]
  LEV --> ACC
  GRAD[scripts/graduator.ts<br/>migrateIfReady] -->|migrateToDammV2| DBC
  DBC -->|graduation| DAMM
```

```
src/
  platform.ts      quotes (ZEC 8d, xSOL/xHYPE/xBTC 6d, SOL), fees, buildPlatformCurve()   ← single source of truth
  launchFee.ts     scheduler reader (fee at t, countdown, window active) + feeExcess / platformShare
  decode.ts        EvtSwap2 decoder (emit_cpi inner ix) → trade + fee + platformExcess
  txcompat.ts      getTransaction for legacy/v0/v1 transactions (raw JSON)
  quote.ts         dbcQuote(): swapQuote2 PartialFill at chain time (used / refund / fee)
  ops.ts           sendOp (retry), migrateIfReady, claimPlatformFees (closes empty base ATA), claimGraduatedLpFees
  creatorClaims.ts creator "Claim all": curve fees + DAMM v2 locked-LP fees packed into ≤1232-byte txs
  burnBudget.ts    allocateClaimBudget(): 100% of unallocated excess + 30% of the rest, no double counting
  excessScan.ts    incremental signature-walk "indexer" summing platformExcess per pool
  levFees.ts       leveraged fee → ZEC conversion (LevSwapper interface; Jupiter impl; in-flight reconciliation)
  localSwapper.ts  localnet stand-in for Jupiter (burn x-token / mint ZEC)
  gpa.ts, dbc.ts, configs.ts, env.ts
scripts/  create-config.ts · claim-all.ts · graduator.ts
test/     fee-math · burn-budget · lev-fees               (unit, no network)
e2e/      e2e.ts · launch-fee-e2e.ts                      (local validator with the real programs)
localnet/ start.sh · make-mint.sh
```

## Config builder

```bash
npx tsx scripts/create-config.ts --quote=ZEC --launch-protection            # creates and stores DBC_CONFIG_ZEC in .env
npx tsx scripts/create-config.ts --quote=XSOL --launch-protection
npx tsx scripts/create-config.ts --quote=ZEC --launch-protection --compare=<existing config> --dry
```

`--compare` builds the `createConfig` tx and **simulates** it, then decodes the resulting `poolConfig`
account and diffs it field by field against an existing config. It aborts if anything differs besides
`poolCreationFee` (and `poolFees.baseFee.*` with `--launch-protection`). That is how the anti-sniper
configs were checked against the earlier flat configs before going live. `--dry` sends nothing.

## Claims

- **Platform** (`claimPlatformFees`): `claimPartnerTradingFee` with `maxBaseAmount = 0`. The SDK creates
  the base-token ATA even when you claim only the quote, so the same tx ends with `closeAccount` on it
  and the rent (~0.002 SOL per pool) comes back. It then claims the creation fee if the config has one.
  Only the balance change that actually lands in the wallet counts as "received".
- **Graduated** (`claimGraduatedLpFees`): migration gives the fee claimer the NFT of the platform's
  locked DAMM v2 position, and `claimPositionFee` collects its fees.
- **Creator** (`creatorClaims.ts`): reads `creatorQuoteFee` in batches (100 pools per `fetchMultiple`) plus
  the creator's locked-LP positions. It builds one instruction group per pool and packs the groups into
  as few ≤1232-byte transactions as possible. A group is never split across transactions.
- **Leveraged → ZEC** (`levFees.ts`): x-token fees are batched until they are worth at least a minimum in ZEC,
  and a swap is skipped when price impact is too high. The swap signature is saved *before* sending, so a
  crash between send and record is reconciled next run. The ZEC is split at the **real** swap output,
  not the quote.

## Running it

Requirements: Node ≥ 20, the Solana CLI (`solana`, `solana-test-validator`, `solana-keygen`) and internet
access, because the local validator clones the programs and mints from mainnet (read-only).

```bash
npm install
npm run typecheck
npm test                          # unit tests, no network
```

### E2E on a local validator with the real programs

```bash
# 1. validator: clones DBC, DAMM v2, Metaplex, Locker, Token-2022 + DAMM v2 migration configs from mainnet,
#    and loads ZEC / xSOL / xHYPE / xBTC at their REAL addresses with a local mint authority (test only).
#    Generates a throwaway localnet/operator.json on first run. Leave it running in its own terminal.
npm run localnet                  # or: RPC_PORT=8999 FAUCET_PORT=9991 GOSSIP_PORT=8301 DYNAMIC_PORTS=8302-8400 bash localnet/start.sh

# 2. env + operator SOL + configs (small ZEC curve so graduation is cheap)
cp localnet/.env.localnet.example .env          # adjust RPC_URL if you changed RPC_PORT
solana airdrop 100 $(solana-keygen pubkey localnet/operator.json) --url http://127.0.0.1:8899
npx tsx scripts/create-config.ts --quote=ZEC  --launch-protection
npx tsx scripts/create-config.ts --quote=XSOL --launch-protection

# 3. tests
npx tsx e2e/e2e.ts --quote=ZEC    # 31 checks: create → buy/sell → split → permissions → claims → PartialFill → DAMM v2
npx tsx e2e/e2e.ts --quote=XSOL   # same flow on a leveraged quote
npx tsx e2e/launch-fee-e2e.ts     # ~2.5 min: sniper trades at 0/30/60/125 s, excess == on-chain, burn budget
npx tsx scripts/claim-all.ts      # claims every local pool, closes empty ATAs, x-token → ZEC stand-in, budget
npx tsx scripts/graduator.ts --once
```

## Scope

This repo covers only the DBC layer. The rest of ZECPOP is **closed source**: the web app and UI, the Zcash
↔ Solana bridge flow, the gas sponsor (trading with 0 SOL, network fee paid in ZEC), the Zcash gateway,
referrals, the websocket indexer and the buyback-and-burn executor. The code here is taken from
production and trimmed to what depends on DBC. `claim-all` computes and records the burn budget. It does
not run the buyback itself.

## License

[MIT](LICENSE)
