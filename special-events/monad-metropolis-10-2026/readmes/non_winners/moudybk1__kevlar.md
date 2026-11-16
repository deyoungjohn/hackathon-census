# Kevlar

> Your loan survives the crash. Your collateral stays yours.

Kevlar turns any Aave Monad loan into a **protected loan with a survival price you choose**: "liquidated at −33%"
becomes "safe to −50%". A standby repayment budget repays the loan on the borrower's behalf, a Perpl hedge grows
that budget as the price falls, and flow signals decide when to arm. Collateral is never sold.
Full spec: [`kevlar-full-spec.md`](./kevlar-full-spec.md). Track 01, Monad Metropolis.

**Live on Monad testnet:** https://kevlar-six.vercel.app (start at [`/start`](https://kevlar-six.vercel.app/start)) ·
keeper https://keeper-production-1d40.up.railway.app/api/stats

## First user (spec A7.3)

Read from Aave v3 Monad mainnet with `npm run gate -- --full --span 1000`: every `Borrow` event since 1 July 2026,
0 failed log windows (`data/aave-gate.json`, 4 Oct 2026). 679 wallets have borrowed; 203 still owe **$258.6M**.
$257.3M of it (123 positions) is E-Mode stablecoin loops; **51 positions with $970,565 of debt are backed by WETH or
cbBTC**, the Price Shield market.

**10 wallets on Aave Monad borrow stablecoins against WETH/cbBTC with health below 1.5, totalling $309,808 of debt;
the five largest hold $301,954.** The largest borrows $210,009 of GHO against 108 WETH at health 1.16: liquidated if
ETH falls 13.7%, safe to 24.0% with a $25,200 Kevlar budget and to 32.4% with the hedge boost (at ETH $2,681). Scan it
on the landing page ("Large ETH loan").

Decision rule A3: the Price Shield market is below $20M and 200 positions, so Kevlar is pitched as Monad lending
infrastructure. The loop market is where the size is: the largest loops ($52M, $30M, $21M) sit at health 1.02 to 1.10,
which is the Loop Shield's case (P1).

## How it uses Monad

| | |
|---|---|
| Aave v3 Monad (mainnet 143, read-only scan) | Pool `0x69a5F9AD4f96ebf0a0C792dD42a01cC5C0102fef`, DataProvider `0xB65A68B98274ef7D9a60E0C0747dD1BEc3D32fad`, Oracle `0x0c02b2c2038066C10Eab8fe1D5Cdb73d5a78A1Bf`. Onchain WETH 80.5/84/5.5% and cbBTC 73/78/7% match the deployment proposal (D16). |
| Kevlar on Monad testnet (10143) | `KevlarVault` `0x464800fb3EaeE4f0C547cB336Ca7Dd3DE8cF0699` · `MiniLend` (Aave-compatible, WETH parameters) `0xA7aeAdC323b5198Aa7a83F2960E1d9b5F3b499c2` · `MockOracle` `0xf069ffa66455A5D918fF3Aaf0B4E74839168Cb9c` · test WETH `0xb4FB5Bd1F23bD88C788Dc0C408e3F3449ec61A1a` · test USDC `0x0D41F4811Db055880786920F84ad7Ade8a147497` (`deployments/10143.json`, from block 67,917,401). |
| Perpl | Mainnet ETH market 20 for stress flags and backtest candles (public). Testnet ETH market 32 for hedge orders with an operator API key. |
| Block-level rescue | The keeper reads every block for hot shields (one multicall), records the trigger block, and the `Rescued` event's reason string carries it, so the rescue clock can be checked on the explorer. Measured on Monad testnet with the hosted keeper (twin demo, 4 Oct): **5 to 6 blocks (2.0 to 2.4 s)** from crossing the defend line to the repay, e.g. [`0x24a1…60ba`](https://testnet.monadexplorer.com/tx/0x24a116d29252ce0fc02d4e38816ddb8c2cab9df2002f835fdebdd18c751360ba) (trigger 68,080,701, repaid in 68,080,707). 7 to 10 blocks from a laptop keeper, with the hedge profit withdrawn first (two txs from two accounts); 2 to 3 blocks on a local chain. |

## Architecture

```
 browser (Next.js 16)                         keeper (Node, keeper/index.ts)                Monad testnet
 ─────────────────────                        ──────────────────────────────                ─────────────
 Scan · Plan · Shield · Live · Activity   ──▶  every block: multicall HF for hot shields ──▶  KevlarVault
 Start · Twin demo · Backtest · Settings       lib/engine.ts state machine (B10)            MiniLend + MockOracle
 test wallet (viem) ──── txs ─────────────────────────────────────────────────────────────▶ test WETH / USDC
 /api/position, /api/plan  ──▶ Aave v3 Monad    arm: sendMargin + Perpl OpenShort      ──▶  Perpl testnet
 /api/live, /shield, ... (proxied) ◀── SSE ──   rescue: withdraw profit + rescue()
                                                drills, faucet, liquidator for the demo pool
                                                threat: Nansen flows + Perpl stress + Aave cascade
```

One rules engine (`lib/engine.ts`, spec B6/B10/D8) drives the keeper, the in-browser simulation, the twin replay and
the backtest. The math is unit-tested against every C6.1 number.

## Run it

```bash
npm install
npm run contracts:deps        # forge-std + OpenZeppelin 5 (needs Foundry)
npm test                      # spec math C6.1 + engine (node:test)
npm run test:contracts        # Foundry D5.3 + C6.2, incl. a fuzzed budget invariant
```

**Simulation only** (no chain, no keys): `npm run dev` with no `.env.local`. Everything runs in the browser.

**Full stack on a local chain** (anvil at 400 ms blocks, real txs, real keeper):

```bash
npm run chain                 # anvil + Multicall3 + deploy; writes .env.local with anvil dev keys
npm run keeper                # in a second terminal
npm run dev                   # in a third: http://localhost:3000/start
curl -X POST localhost:8787/api/demo/twin -H 'authorization: Bearer dev'   # twin loans + drill
npm run e2e                   # waits for the drill, asserts US-08 on chain
```

**Monad testnet**

1. Put `DEPLOYER_PRIVATE_KEY`, `KEEPER_ADDRESS`, `OPERATOR_ADDRESS` in `.env.testnet` (see `.env.example`), fund the
   deployer and keeper with testnet MON (the keeper pays faucet gas and drill txs: roughly 0.3 MON per drill at 100 gwei).
2. `npm run deploy:testnet` writes `deployments/10143.json`. Commit it; the web app and keeper read it.
3. Keeper on Railway (start command via `RAILPACK_START_CMD=node keeper/index.ts`, build skipped with
   `RAILPACK_BUILD_CMD=true`) with `KEVLAR_CHAIN=testnet`, `KEEPER_PRIVATE_KEY`, `OPERATOR_PRIVATE_KEY`,
   `ADMIN_TOKEN`, optional Perpl and Nansen keys, and a volume on `data/` for the state file.
4. Web on Vercel: `NEXT_PUBLIC_KEVLAR_CHAIN=testnet`, `KEEPER_URL=<keeper URL>`, optional `MONAD_MAINNET_RPC_URL`.
5. Perpl hedge orders: enroll a trade-scoped key for the operator wallet at testnet.perpl.xyz/apikeys, enable order
   forwarding, set `PERPL_API_KEY` / `PERPL_API_SECRET`. Without it the hedge is tracked on paper at the oracle price.
6. `npm run backtest` with `NANSEN_API_KEY` writes `data/backtest.json`; `/backtest` switches to it.

## Access for judges and testers

`/start`: a test wallet is created in the browser and the faucet sends it gas, 10 test WETH and 5,000 test USDC.
Open the demo loan (10 WETH, $16,800 USDC, health 1.50), protect it with $2,000, run a crash drill and watch `/live`.
"Skip to a protected loan" does all of it in one click. A browser wallet on chain 10143 works too. No credentials.

## Nansen

Threat level (B7) = Hyperliquid smart-money positioning (`tgm/perp-positions`, smart_money, 24h shift), exchange
inflows and whale distribution of WETH, wstETH and cbBTC (`tgm/flows`), Perpl stress and Aave Monad cascade risk.
Only the composite and its categories are shown (B14). **Powered by Nansen API.** Without a key the composite uses
Perpl and Aave only and the arm line stays at its calm value (B9.4).

## Where this differs from the spec, and why

1. **Rescue with hedge profit (FR-30).** The keeper withdraws only the hedge's free profit (above the margin
   requirement) and keeps the short open, closing it at a last-stand line (health 1.08). Partial closes at each
   rescue, as D9 describes, give up later profit: with the B23.1 numbers that policy liquidates the protected loan near
   $1,640, short of the B6.5 ladder's $1,513. This policy keeps loan B alive at $1,600 (lowest health about 1.03).
2. **`returnMargin(user, amount, marginPart)`** instead of `closesAll`. Returning profit while the short stays open
   must not shrink `marginOut`, or `withdraw` would unlock with a hedge still running.
3. **MiniLend** closes 100% of the debt when either side is below $2,000 (Aave v3.3), like the engine.
4. **One keeper, JSON state, no Postgres.** The spec's second instance with a leader lock comes back when uptime
   matters; reconcile, drift pause and alerts are in.
5. **Nansen endpoint.** The docs have no `position-intelligence`; `tgm/perp-positions` is used (more credits per call).
6. **Backtest window.** Perpl's ETH market starts 16 Mar 2026, so the real backtest covers about 6.6 months.
   Smart-money positioning and the cascade have no history; their weights are redistributed (stated on the page).
7. **Testnet hedge PnL** is computed at the MockOracle price, because Perpl testnet does not follow a crash drill;
   the operator settles it in test USDC. The Perpl order itself is real when a key is set.
8. **Demo disarm hold** is 40 blocks instead of 2 minutes, since a drill lasts about 100 seconds.
9. **Stack:** Next.js 16, viem without wagmi, hand-built SVG charts, `node:test`, one app instead of the D3 monorepo.
   Safe and critical colors are a step brighter than D11 for contrast on the dark background.

## Still to do (needs the team, keys or funds)

- Perpl trade key and Nansen key; then rerun `npm run backtest` (and `npm run gate -- --full --span 1000` before the pitch).
- Traction (A7.4): testers and ≥ 20 Perpl hedge trades (needs the Perpl key). Onchain rescues: 12 as of 4 Oct (target 10). The stats strip counts them from events.
- Partner outreach (A7.3), demo and pitch videos (C7). Logo: `public/logo.png`.

**Next step target:** capped mainnet beta on Aave Monad in November, $1M protected debt within 60 days, $10M by end of Q1 2027.

Testnet only. No guarantee. Not financial advice. Built with AI assistance (Claude). MIT license.
