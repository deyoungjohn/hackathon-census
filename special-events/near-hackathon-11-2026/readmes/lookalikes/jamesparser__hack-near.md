# $HACK - Memecoins With Mechanics

**NEAR HACKATHON · 1–14 Nov 2026**  
Tracks: `memecoins` (primary) · `agents` · `security`

The joke needs rules. **$HACK** is a NEAR memecoin where the meme *does something*:

1. A **whitehat AI agent** earns bug-bounty rewards on authorized platforms (Immunefi, HackerOne, Sherlock).
2. Those rewards (USDC) are swapped through **NEAR Intents** into **stNEAR** and paid to stakers.
3. **$HACK stakers** get time-weighted emissions and - when the agent is live - NEAR from work.
4. A **3.9% sell tax** and **3.9% early-exit fee** recycle value back into staking emissions and hardware.

> Judged on the **mechanic**, not the chart.

## Try it now

| What | Where |
|---|---|
| Live dashboard (testnet, read from chain) | https://hack-near.vercel.app |
| Demo video (1:42, live recording) | [`docs/demo/hack-demo.mp4`](./docs/demo/hack-demo.mp4) |
| Contract | [`hack-token.testnet`](https://testnet.nearblocks.io/address/hack-token.testnet) |
| DAO that picks the agent's target | [`hack-dao.sputnik-v2.testnet`](https://testnet.nearblocks.io/address/hack-dao.sputnik-v2.testnet) |
| Reproducible steps | [Do X -> See Y](#do-x---see-y-reproducible) |

Same team's other NEAR HACKATHON project (independent): [Quant Agent on NEAR](https://github.com/jamesparser/quant-agent/blob/main/docs/NEAR.md), an AI trading assistant that swaps, stakes, lends and moves assets on NEAR with approvals and spending limits.

---

## Product in one paragraph

$HACK is a community memecoin on NEAR with an explicit economic engine. Holders **stake** $HACK and earn a multiplier that grows with lock time (up to **3.9× at 365 days**). Sellers pay a **3.9% tax** (sells only - not wallet transfers, not buys). That tax splits **50% staking emissions / 50% hardware fund**. An AI whitehat agent (authorized bounty programs only) is designed to feed the same pools with real work proceeds over time. There is **no token sale**; the token is **self-listed** on a NEAR order-book DEX and distributed to the community through **Zealy-style work bounties**.

---

## Quick facts

| | |
|---|---|
| **Token** | `$HACK` (NEP-141, custom tax logic) |
| **Network** | NEAR |
| **Logo** | Black spy silhouette on a red circle (see `assets/logo/hack-logo.svg`) |
| **Listing** | Order-book DEX on NEAR · free self-listing · no token sale |
| **Sell tax** | **3.9%** on sells only |
| **Early unstake fee** | **3.9%** of principal |
| **Max stake boost** | **3.9×** at 365 days |
| **Tax split** | 50% emissions · 50% hardware (no burn) |
| **Bounty platforms (agent)** | Immunefi · HackerOne · Sherlock |
| **Community tasks** | Zealy (tweets, content, quests) |

---

## How the mechanics work

### 1. Sell tax (3.9%) - sells only

| Transfer type | Tax |
|---|---|
| Wallet → wallet | 0% |
| Wallet → order-book exchange (deposit = sell) | **3.9%** |
| AMM sell (token out of user → pool) | **3.9%** |
| Buy / withdraw from exchange | 0% |

Tax destination (no burn):

- **50% → staking emissions pool** (stakers claim $HACK)
- **50% → hardware fund** (compute / agent infrastructure)

### 2. Staking - longer is stronger

```
multiplier = 1 + 2.9 × (min(stake_days, 365) / 365)
```

| Lock duration | Multiplier |
|---|---|
| Day 0 | 1.0× |
| ~183 days | ~2.45× |
| **365 days** | **3.9× max** |

Rewards:

1. While the **emission pool** has $HACK → stakers claim $HACK (boosted).
2. When the pool is **empty** → no more $HACK emissions; stakers claim only **NEAR** from work / agent rewards (when available).

There is **no guaranteed APY** and **no guaranteed cashflow**.

### 3. Early unstake - 3.9% fee

Unstake before your lock ends:

- Lose unclaimed boost (optional product rule).
- Pay **3.9%** of principal (same rate as the sell tax).
- Fee is recycled: **50% emissions · 50% hardware** (or pro-rata to remaining stakers - see whitepaper).

Unstake after the lock ends: no fee; you keep accrued rewards.

### 4. Whitehat agent (authorized work only)

```
Authorized bounty (Immunefi / HackerOne / Sherlock)
  → USDC payout to MetaMask agent wallet
  → swap USDC → NEAR
  → NEAR into reward / hardware pools (as specified in the whitepaper)
```

**Scope:** only programs and targets the agent is authorized to test.  
**Budget note:** agent income is **upside**, not a promise. Bootstrap capital comes from the hardware fund via DEX sales of a portion of that fund for compute.

### 5. Community work (Zealy)

Quests (tweets, content, referrals, testing) pay **$HACK from the community allocation**. This is how tokens reach the community without a sale.

---

## Tokenomics (summary)

| Allocation | % | Use |
|---|---|---|
| Staking emissions | 40% | Boosted $HACK to stakers |
| Community / Zealy | 20% | Work bounties |
| Team | 20% | 12-month vest, 6-month cliff |
| Hardware & agent treasury | 20% | Compute; at most **25% of the genesis hardware allocation** (500M $HACK) may be sold, enforced on-chain |

No separate LP bucket (order-book listing; no AMM bootstrapping required).  
Full schedule, fee routes and risk notes: [`docs/WHITEPAPER.md`](./docs/WHITEPAPER.md).

---

## Repository layout

```
contracts/hack/        # $HACK: NEP-141 + 3.9% sell tax + staking + emissions + stNEAR rewards (Rust, near-sdk 5.29)
contracts/mock-stnear/ # testnet stand-in for Meta Pool stNEAR (reward token)
agent/                 # deterministic agent CLI tools: read DAO target, fund rewards, 1Click quote
web/                   # dashboard (static, deployed on Vercel)
docs/                  # whitepaper, one-pager, plan/spec/test vectors, demo video
.github/workflows/     # CI: fmt, clippy, unit tests, wasm build
```

---

## Safety & honesty

- Bug bounty work is **authorized only** (Immunefi, HackerOne, Sherlock in-scope programs).
- **No yield guarantee.** Emissions can run dry.
- **No token sale.** DEX listing at entry price; market risk is real.
- Early exit and sell tax are disclosed before stake / sell.
- Not financial advice.

---

## Links

| | |
|---|---|
| Whitepaper | [`docs/WHITEPAPER.md`](./docs/WHITEPAPER.md) |
| One-pager | [`docs/ONE-PAGER.md`](./docs/ONE-PAGER.md) |
| Logo | `assets/logo/hack-logo.svg` (+ PNGs 64–1024 px) |
| Hackathon | https://nearhackathon.com/ |
| NEAR docs | https://docs.near.org/ |

---

## Deployments

| Network | Contract | Status |
|---|---|---|
| testnet | [`hack-token.testnet`](https://testnet.nearblocks.io/address/hack-token.testnet) | token + tax + staking + emissions + stNEAR rewards |
| testnet | [`hack-dao.sputnik-v2.testnet`](https://testnet.nearblocks.io/address/hack-dao.sputnik-v2.testnet) | Sputnik DAO; proposal #0 `TARGET: hackenproof:near-protocol` approved |
| testnet | Rhea DCL pool `hack-token.testnet\|wrap.testnet\|10000` | 3 live $HACK limit-sell orders (#415-#417), 3.9% tax paid on deposit |
| mainnet | - | planned during the hackathon |

## Build & test

```bash
cd contracts/hack
cargo test                                  # unit tests (vectors in docs/plan/TEST-VECTORS.md)
cargo near build non-reproducible-wasm      # wasm -> target/near/hack_token.wasm
```

## AI, templates & libraries (hackathon disclosure)

- Code and docs in this repo were written with **Claude (Anthropic)** acting as a coding agent, reviewed and directed by Jason Parser Security.
- Project layout follows the official `cargo near new` template (near-sdk 5.29).
- Libraries: `near-sdk`, `near-contract-standards` (NEP-141/145/148), `uint` (256-bit math).
- Reference code read, not copied: `ref-finance/rhea-sdk` (DCL limit-order message format).
- All commits fall inside the hackathon window, which opened with the announcement on 19 Oct 2026; the first commits (22 Oct) are design docs, contract code starts 3 Nov.

## License

MIT - see [LICENSE](./LICENSE).

---

## Live demo (testnet)

- **Dashboard:** https://hack-near.vercel.app - live on-chain data (tax, pools, emissions runway, agent rewards, DAO target, Rhea listing), connect a NEAR testnet wallet to stake, send and sell.
- **Explorer:** https://testnet.nearblocks.io/address/hack-token.testnet

| Account | Role |
|---|---|
| `hack-token.testnet` | $HACK token + staking + treasury |
| `hack-stnear.testnet` | mock stNEAR (reward token; stands in for Meta Pool on testnet) |
| `hack-venue.testnet` | mock order-book venue (registered taxed venue) |
| `hack-agent.testnet` | the agent's NEAR identity |
| `dclv2.ref-dev.testnet` | real Rhea/Ref DCL (testnet); pool `hack-token.testnet\|wrap.testnet\|10000` holds the $HACK limit-sell listing |
| `hack-dao.sputnik-v2.testnet` | Sputnik DAO v2: stakers vote the agent's `TARGET:` (Vote proposals only, no treasury powers) |
| `hack-founder.testnet` | founder account, DAO council; receives the capped hardware-fund sale tokens and places the Rhea orders |

## Do X -> See Y (reproducible)

1. **Stake 1,000 $HACK for 365 days** on the dashboard -> see the **3.90x** multiplier and a 3.9% early-exit warning. (`get_positions` shows weight 3,900.)
2. **Stake flexible (0 days)** -> **1.00x**, no exit fee.
3. **Send $HACK wallet->wallet** -> **0% tax**, full amount arrives.
4. **Sell (deposit) to `hack-venue.testnet`** -> **3.9% tax**; the Pools card shows the **50/50** split into emissions and hardware.
5. **Unstake a locked position early** -> **3.9% fee** on principal, routed 50/50.
6. **Agent reward:** `hack-agent.testnet` funds stNEAR to the contract (`ft_transfer_call` msg `reward`) -> every staker accrues stNEAR by weight -> claim it. (Verified on-chain: 49 stNEAR funded, a 3.9x staker accrued and claimed it.)
7. **Community quest:** owner calls `community_payout` -> $HACK paid from the 20% community allocation (Zealy-style).

8. **DAO picks the target:** a staker files a Sputnik `Vote` proposal `TARGET: hackenproof:near-protocol` on `hack-dao.sputnik-v2.testnet` and approves it -> `npx tsx agent/read-target.ts --dao hack-dao.sputnik-v2.testnet` prints it as `current_target`, and the dashboard shows it. (Done on-chain: proposal #0, Approved.)
9. **Listing on Rhea:** the founder withdraws 5M $HACK from the capped genesis hardware fund (`hardware_withdraw`, 25% cap) and places limit-sell orders on the real Rhea DCL via `ft_transfer_call` msg `LimitOrderWithSwap`. Because the DCL is a registered venue, each deposit pays the 3.9% tax (1M gross -> 961k on order, 39k split 50/50). (Done on-chain: orders #415, #416, #417 at points 23200 / 24200 / 25200.)

Steps 1-5 and 7 run from the dashboard or CLI; step 6 is the `agent/` tools (`fund-rewards.ts`). The USDC->stNEAR hop uses NEAR Intents, which is mainnet-only, shown via a live dry-quote (`agent/1click-quote.ts`).
