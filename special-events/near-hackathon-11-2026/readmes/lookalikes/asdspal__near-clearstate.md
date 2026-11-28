# NEAR-ClearState

**Submission #1 - Track: `thesis` - NEAR Hackathon ($250,000 Prize Pool)**

An institutional, reproducible thesis on where value actually accrues in the NEAR Intents economy. NEAR-ClearState rejects the naive "1Click fee buyback versus 2.5% inflation" narrative and replaces it with a measured, three-pillar balance-sheet model:

1. **Pillar 1 - Execution moat:** asynchronous `promise_yield_create` / `promise_yield_resume` decouples cross-chain AI/MPC intent execution from synchronous block windows.
2. **Pillar 2 - Solver netting:** multilateral netting and working-capital ROIC across **6 corridors** (BTC, ETH, SOL, USDC, USDT, ZEC), including a programmable-execution-hooks uplift.
3. **Pillar 3 - Balance-sheet sink:** post-signer float compression across **12 real NEAR Mainnet contracts** observed by storage lock.

The repository ships a dual-mode deterministic pipeline (Rule Q-017), a sealed SHA-256 snapshot, a machine-checkable epistemic label on every metric, an interactive Next.js institutional dashboard, and a standalone written thesis in [`THESIS.md`](./THESIS.md).

**Live site:** https://near-clearstate.vercel.app
**Repository:** https://github.com/asdspal/near-clearstate
**Routes:** `/` is the thesis hero page; `/dashboard` is the working model.

---

## Abstract

The market prices NEAR as an L1 with a fee token. That framing fails on its own arithmetic. The published 1Click fee schedule has two tiers: **20 bps** with an API key and **25 bps** without one (`ESTIMATE`). The authenticated OutLayer TEE 1Click fee is **0.01 bps** (`ESTIMATE`). Against the 20 bps API-key tier, that is a **2,000x** compression (`COMPUTED`); against the 25 bps no-key tier it is **2,500x** (`COMPUTED`). At **$100B** annual Intents volume, the authenticated fee produces only **$100,000/yr** (`COMPUTED`), while the API-key tier produces **$200,000,000/yr** and the no-key tier **$250,000,000/yr** (`COMPUTED`). Against **2.5%** annual issuance on a 1.2B supply at a **$5.00/NEAR** reference price, protocol clearing fees offset just **0.067%** of new supply (`COMPUTED` model output; supply, price, and issuance are `ASSUMPTION`). No fee-buyback program can reprice a large asset base from $100K of annual protocol revenue.

Value must therefore accrue at the balance-sheet layer: in asynchronous execution capacity (Pillar 1), in solver working-capital efficiency (Pillar 2), and in the contracts, solvers, and agents that replace the human L1 signer (Pillar 3). The float balance sheet closes with a **42.0000%** liquid share derived from measured staking (**49.1476%**), storage locks (**0.0272%**), and an explicit **8.8253%** unenumerated-lock assumption (`ASSUMPTION`). NEAR-ClearState makes that claim falsifiable. Every number is tagged `VERIFIED`, `COMPUTED`, `ESTIMATE`, or `ASSUMPTION`, and `npm run thesis:verify` fails if a single metric loses its label.

---

## Do X - See Y verification

| Do this | See this |
| --- | --- |
| `npm run thesis:reproduce` | Offline in under 3 seconds: snapshot SHA-256 verified, all 3 pillars recomputed, ASCII tear-sheet on stdout, `artifacts/thesis_report.json` and `artifacts/THESIS_TABLES.md` written, exit `0`. |
| `npm run thesis:fetch-live` | Live `POST https://rpc.mainnet.near.org` with **zero API keys**: block height, `EXPERIMENTAL_protocol_config` (`storage_amount_per_byte` plus yield parameters), `view_account` (`storage_usage`, `amount`) for **12 real NEAR Mainnet contracts**, and the `validators` staking anchor. The snapshot is re-sealed with a new SHA-256. |
| `npm run thesis:verify` | 12 strict assertions: SHA seal, storage-to-locked invariant, fee tiers, Pillar 1 dominance, Pillar 2 ROIC ordering, hook and volume sensitivity, Pillar 3 float compression, balance-sheet reconciliation, sink sensitivity, and staking anchor, epistemic labels and qualifiers, written-thesis presence, README/submission consistency, deterministic replay. Exits `0` only if all pass. |
| `npm run build` | Next.js institutional dashboard bound to `artifacts/thesis_report.json`, with live sliders for Pillar 2 Solver ROIC and Pillar 3 Float Compression. |
| `cat artifacts/THESIS_TABLES.md` | Every table that appears in the tear-sheet, in Markdown, labelled. |
| `cat THESIS.md` | The standalone written thesis: argument, method, results, limitations, and reproduction appendix. |

---

## Rule Q-017 - dual-mode deterministic pipeline

`thesis:reproduce` is **offline and deterministic**. It never touches the network. It reads `data/verified_snapshot.json`, checks the canonical SHA-256 seal (sorted-key JSON with the `integrity` block excluded), runs the three-pillar engine, and writes the artifacts. The same snapshot always produces byte-identical analytical output.

`thesis:fetch-live` is the only networked path. It uses native `fetch` against `https://rpc.mainnet.near.org` with a per-request timeout, records every failure, and explicitly degrades to `live_partial` or `offline_baseline` rather than inventing data. It re-seals the snapshot digest after the update.

`thesis:verify` re-runs the engine and asserts that the on-disk artifact is canonically identical to the replay. This is how Rule Q-017 is enforced in code, not in prose.

---

## Epistemic labels

Every metric in the JSON snapshot, CLI output, and dashboard carries exactly one label:

| Label | Meaning |
| --- | --- |
| `VERIFIED` | Live RPC observation or official protocol constant. |
| `COMPUTED` | Calculated by the engine in `scripts/reproduce-thesis.ts`. |
| `ESTIMATE` | External series or measured approximation with a stated method. |
| `ASSUMPTION` | Explicit model input or scenario parameter. |

Computed metrics may also carry a qualifier: `MODEL OUTPUT` for results that depend on model parameters, and `SCENARIO` for results that depend on scenario sink rates. The base label stays `COMPUTED`.

A fresh baseline snapshot's contract storage values are `ESTIMATE` until `thesis:fetch-live` overwrites them with `VERIFIED` RPC values. The digest is recomputed at that moment. No metric is ever left unlabeled, and `thesis:verify` walks the entire report to prove it.

---

## Opening proof - the 1Click 0.0001% OutLayer fee compression

| Metric | Value | Label |
| --- | --- | --- |
| 1Click API-key tier | 20 bps (0.20%) | `ESTIMATE` |
| 1Click no-key tier | 25 bps (0.25%) | `ESTIMATE` |
| Authenticated OutLayer TEE fee | 0.01 bps (0.0001%) | `ESTIMATE` |
| Compression, API-key tier | 2,000x | `COMPUTED` |
| Compression, no-key tier | 2,500x | `COMPUTED` |
| Fee at $100B annual volume (authenticated) | $100,000/yr | `COMPUTED` |
| Fee at $100B annual volume (API-key tier) | $200,000,000/yr | `COMPUTED` |
| Fee at $100B annual volume (no-key tier) | $250,000,000/yr | `COMPUTED` |
| Annual 2.5% issuance (1.2B supply `ASSUMPTION`, $5.00/NEAR `ASSUMPTION`) | 30,000,000 NEAR/yr ($150.000M/yr) | `COMPUTED` model output |
| Issuance offset by $100B authenticated fees | 0.067% | `COMPUTED` model output |

The fee schedules are published figures (`ESTIMATE`), not RPC observations. The 1.2B supply, $5.00/NEAR price, and 2.5% issuance are `ASSUMPTION` inputs. The derived fee and offset figures are `COMPUTED` model outputs.

The conclusion is structural: NEAR prices clearing as a loss-leader. The investable thesis is not the fee line. It is the balance sheet that the fee line subsidizes.

---

## Pillar 1 - Asynchronous `yield/resume` and the Nightshade 2.0 execution moat

NEAR's protocol constant is `storage_amount_per_byte = 10^19 yoctoNEAR`, i.e. **1 NEAR per 100 KB** (`VERIFIED`). From live `EXPERIMENTAL_protocol_config`, `promise_yield_create` base gas is **153,411,779,276** (`VERIFIED`) and `promise_yield_resume` base gas is **1,195,627,285,210** (`VERIFIED`). At the observed gas price of **100,000,000 yoctoNEAR/gas** (`VERIFIED`), the yield create+resume base gas cost is **0.000135 NEAR/intent** (**$0.000675** at $5.00/NEAR, `COMPUTED`), yielding a derived low-load base cost of **$0.000900/intent** after receipt overhead.

The cost model compares three execution architectures from 100 to 5,000 RPS:

- **NEAR native async (`yield/resume`)** - `promise_yield_create` parks the cross-chain MPC/TEE step for up to `yield_timeout_length_in_blocks = 200` blocks (`VERIFIED`) and `promise_yield_resume` continues on callback, so failure grows only cubically (`^3`) near capacity (`6,000 RPS`).
- **Monolithic synchronous L1 (Solana)** - the inference and signature must fit inside one transaction window; expiry failures grow quadratically (`^2`) past `3,000 RPS`.
- **EVM rollup polling (Base)** - the rollup polls an L1 or oracle bridge; missed windows create steep superlinear (`^1.6`) failure growth past `1,500 RPS`.

For every architecture, `failure = min(0.995, floor + slope * (RPS / capacity)^exponent)`, `congestion = 1 + coeff * (RPS / capacity)^2`, and `effective cost = base cost * congestion / (1 - failure)` (`COMPUTED`). NEAR crosses below Solana at **2,955 RPS** (`COMPUTED`). At **5,000 RPS**, NEAR async achieves **1.20%** failure at **$0.001479/intent**, versus **97.62%** failure at **$0.059696/intent** on Solana (**40.4x** unit-cost advantage) and **99.50%** failure at **$3.440000/intent** on Base (`COMPUTED`). The capacities, failure exponents, floors, slopes, and congestion coefficients are `ASSUMPTION`; the cost, failure, crossover, and 40.4x values are `COMPUTED` `MODEL OUTPUT`. Only the NEAR path can be load-tested from this codebase.

---

## Pillar 2 - Multilateral solver netting and working-capital ROIC

Across **6 corridors** ($95.000M/day, **$34.675B/yr** annualized gross volume), the engine computes:

```
eta_net(tau) = 1 - sum_c |V_c,in(tau) - V_c,out(tau)| / sum_c (V_c,in(tau) + V_c,out(tau))
W_req        = V_daily * (tau/24) * (1 - eta_net(tau)) * (1 + kappa_safety)
ROIC         = (gross_revenue - toxic_loss - capital_charge - ops) / W_req
```

At `tau = 24h`, corridor netting efficiency reaches **79.68%** (`eta_net = 0.796754`, `COMPUTED`). Three regimes are compared at an equalized **2.5 bps** solver spread (and **3.5 bps** for Regime A bridge) and **8%** cost of capital:

| Regime | Description | Netting (`calm / volatile`) | Idle buffer (`kappa`) | Toxic flow | `W_req` (calm) | ROIC (`calm / volatile`) |
| --- | --- | --- | --- | --- | --- | --- |
| A | Point-to-point bridge (Across/Mayan) | `0.00% / 0.00%` | `0.45` | `60% / 75%` | `$137.750M` | `-5.35% / -6.67%` |
| B | Passive `intents.near` solver | `64.00% / 22.00%` | `0.30` | `55% / 62%` | `$44.460M` | `-2.60% / -6.14%` |
| C | Programmable execution hooks | `82.00% / 40.00%` | `0.105` | `15.4% / 17.36%` | `$18.895M` | `21.29% / 0.52%` |

Regime C isolates the balance-sheet value of programmability at the exact same **2.5 bps** take rate as Regime B. Three generic execution hooks are modelled: a **TEE pre-quote screening hook** prices informed flow and cuts toxic loss by **72%** (`ASSUMPTION`); a **JIT liquidity hook** sources just-in-time inventory and cuts the idle safety buffer by **65%** (`ASSUMPTION`); **post-settlement reconciliation** closes residual imbalance and adds an **18 percentage-point** netting uplift (`COMPUTED`). Even in high-volatility directional regimes where `eta_net` compresses to **40.00%**, Regime C maintains positive **0.52%** ROIC while Regime B falls to **-6.14%**, and frees **$25.565M** of working capital in calm regimes (`COMPUTED`). The dashboard lets you move take rate, toxic share, netting efficiency, safety buffer, and cost of capital and watch ROIC respond live.

Corridor volumes are `ASSUMPTION` inputs. A published fee explainer implies about **$55B/yr** (`ESTIMATE`, inference), which is **36.95%** above the **$34.675B/yr** thesis calibration. Across a 40-80% hook grid, calm ROIC spans **11.86% to 24.63%** and volatile ROIC spans **-2.58% to 1.59%** (`COMPUTED` model outputs); **36.0%** of the 25 grid points are positive in both. A second grid over **$30B to $55B** annual gross volume gives calm ROIC **19.80% to 24.81%** and volatile ROIC **0.07% to 1.57%**. The point estimate is not the claim; the band is.

---

## Pillar 3 - Post-signer balance-sheet sink and 2026-2030 float compression

The empirical paradox is explicit and labelled `ESTIMATE`: over **104 ISO weeks**, Intents volume grew **521.4x** to more than **$32B cumulative**, while human L1 signers outside consumer apps fell **92.3%** (`r = -0.77`). The human signer is being replaced by a balance sheet.

The engine anchors the model to the `storage_usage` of **12 real NEAR Mainnet contracts**:

`intents.near`, `v2.ref-finance.near`, `contract.main.burrow.near`, `v1.signer`, `wrap.near`, `aurora`, `token.sweat`, `social.near`, `nearhunt.near`, `usdt.tether-token.near`, `meta-pool.near`, `linear-protocol.near`.

Locked NEAR is `storage_usage_bytes / 100,000`, because the protocol charges **1 NEAR per 100 KB**. Across the 12 observed contracts, current locked state is **326,048.68 NEAR** (**0.0272%** of the 1.2B assumed circulating supply, `COMPUTED` model output). The `validators` call adds **589,770,743 NEAR** staked across **355** validators (**49.1476%** of assumed supply; staking `VERIFIED`, share `COMPUTED`).

The float balance sheet does not treat 42% as an independent input. It reconciles staked **49.1476%**, storage-locked **0.0272%**, other locked/unenumerated **8.8253%** (`ASSUMPTION`), and liquid float **42.0000%** (`COMPUTED` residual); the four shares sum to **100.0000%**. The unenumerated share is explicit, not a hidden gap. The 2026 liquid-float starting point is **503,999,968 NEAR**. Current contract storage alone does **not** offset **2.5%** annual issuance (**30,000,000 NEAR/yr**); rather, it establishes the live on-chain anchor for the 2026-2030 balance-sheet sink equation across Bear (`1.5%` sink), Base (`3.1%` sink), and Bull (`5.9%` sink):

```
Delta Float_liquid(t) = Issuance_2.5%(t)
                      - ( Delta L_NEP145_Ecosystem+Agents(t)
                        + Delta K_Solver+Agent_Collateral(t)
                        + Delta B_Fees(t) )
```

Sinks must exceed the **2.5%** breakeven issuance rate for liquid float to compress. By 2030, Bear expands liquid float by **+12.52%** (`567,075,942 NEAR`), whereas Base compresses liquid float by **-7.51%** (`466,154,435 NEAR`) and Bull compresses liquid float by **-42.55%** (`289,541,797 NEAR`) (`COMPUTED` `SCENARIO`; sink rates `ASSUMPTION`). The sink rate is not measured: the 12-contract anchor is a stock, not a flow. Across a 1% to 6% total sink grid, the 2030 change ranges from **-43.80%** to **+18.77%**, with the **2.5%** breakeven separating compression from expansion (`COMPUTED` `SCENARIO`). The dashboard exposes the sink rates as live sliders and redraws the 2026-2030 path.

---

## Written thesis

The full written thesis is [`THESIS.md`](./THESIS.md). It states the argument, the three-pillar model, the estimation method, the results, and the limitations as a standalone paper.

### Programmable execution hooks

Pillar 2 models a solver that can screen flow before quoting, source just-in-time liquidity, and reconcile after settlement. These are generic architectural capabilities, not a product claim:

- **TEE pre-quote screening** is modelled to cut toxic loss by **72%** (`ASSUMPTION`).
- **JIT liquidity** is modelled to cut the idle safety buffer by **65%** (`ASSUMPTION`).
- **Post-settlement reconciliation** adds an **18 percentage-point** netting uplift and returns unused working capital (`COMPUTED`).

The dashboard exposes the resulting ROIC as live sliders so the assumptions can be stressed directly. Across the 40-80% hook grid, calm ROIC spans **11.86% to 24.63%** and volatile ROIC spans **-2.58% to 1.59%**. Across $30B to $55B annual gross volume, calm ROIC spans **19.80% to 24.81%** and volatile ROIC spans **0.07% to 1.57%** (`COMPUTED` model outputs).

---

## Repository layout

```
THESIS.md                       standalone written thesis (argument, method, results)
data/verified_snapshot.json     sealed baseline + SHA-256 integrity block
scripts/harvest-onchain.ts      thesis:fetch-live (NEAR Mainnet JSON-RPC, no API keys)
scripts/reproduce-thesis.ts     thesis:reproduce (offline 3-pillar engine + artifacts)
scripts/verify-thesis.ts        thesis:verify (12 strict assertions)
scripts/lib/common.ts           canonical JSON, SHA-256, epistemic metrics, tables
artifacts/thesis_report.json    machine-readable report (dashboard input)
artifacts/THESIS_TABLES.md      human-readable tables
src/app/page.tsx                thesis hero page (dashboard and repository links)
src/app/dashboard/page.tsx      interactive institutional dashboard
submission.json                 hackathon submission manifest
```

---

## Run order

```bash
npm install
npm run thesis:reproduce    # offline, <3s, exit 0
npm run thesis:verify       # strict assertions, exit 0
npm run thesis:fetch-live   # optional: refresh live RPC fields and re-seal
npm run build               # dashboard
```

`thesis:fetch-live` is optional for reproducibility and mandatory only when you want the snapshot's contract fields upgraded from `ESTIMATE` to `VERIFIED`. The offline pipeline is the source of truth for judging.

---

## Limitations

- Corridor gross volumes and directional imbalances are calibrated `ASSUMPTION` inputs, not an order-book feed. A public fee cross-check implies a higher aggregate volume (`ESTIMATE`); per-asset splits still require an indexer.
- The imbalance time-scaling exponent of 0.22 is a hardcoded `ASSUMPTION`, not a calibrated estimate.
- Solver spreads, toxic shares, operations costs, the cost of capital, and the hook effects are explicit `ASSUMPTION` parameters; change them and the engine recomputes.
- The Pillar 1 capacities, exponents, floors, slopes, and congestion coefficients are `ASSUMPTION`; only the NEAR path can be load-tested here.
- The 1Click fee tiers are published `ESTIMATE` inputs. The thesis uses the 20 bps API-key tier for the 2,000x headline and discloses the 25 bps no-key tier.
- The 1.2B supply, $5.00/NEAR reference price, 2.5% issuance, and the 8.8253% other-locked share are `ASSUMPTION` inputs. Staking is `VERIFIED`. The 42.0000% liquid-float share is a `COMPUTED` residual; the split between liquid and unenumerated locked supply is not measured.
- The Base sink rate of 3.1% is an annual flow assumption. The 12-contract storage anchor is a stock (about 326,049 NEAR), not a flow. An archival storage-growth query across past blocks would be needed to measure the flow; it is not included here.
- Corridor volume sensitivity covers $30B to $55B annual gross. Per-asset volumes and imbalances still require an indexer.
- The empirical 104-week paradox is an `ESTIMATE` from a community series, not an RPC call.
- Staking and validator lock are measured from the `validators` call but remain outside the liquid-float equation; the thesis measures ecosystem/agent storage, solver collateral, and fee burns.

Every one of these limitations is visible in the emitted labels rather than hidden in prose. That is the point.
