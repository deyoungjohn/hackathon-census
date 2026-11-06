# Stocker Protocol

**UNAUDITED.** Every line of this program is new code. There is no `dss` to
fork on Solana, so nothing here has run anywhere before. Read
[the risk register](#risk-register) before depositing anything.

This repository contains the implementation described by the plan below, end to
end: the Anchor program, a shared TypeScript SDK, a liquidation keeper, a local
Scope simulator, a Next.js frontend wired to real chain state, and a test suite
that drives every flow against [surfpool](https://surfpool.run).

```
programs/stocker/      the program: vaults, oracle, session engine, liquidation, peg
packages/sdk/          IDL, PDAs, decoders, Scope layout, liquidation planning
services/keeper/       liquidation bot (inventory or Jupiter zero-capital path)
services/scope-sim/    local stand-in for Kamino's Scope crank
services/monitor/      oracle, regime and keeper-coverage watcher
scripts/               bootstrap, governance CLI, Phase 0 verification, demo seed
tests/                 end-to-end and soak tests
web/                   Next.js frontend, nothing mocked
```

* **[docs/RUNNING.md](docs/RUNNING.md)** — build it, run it, test it.
* **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — how the code maps to the design below.
* **[docs/SECURITY.md](docs/SECURITY.md)** — the invariants, the threat model, and what is unaudited.
* **[docs/PARAMETERS.md](docs/PARAMETERS.md)** — the launch risk parameters and where each number comes from.
* **[docs/RUNBOOK.md](docs/RUNBOOK.md)** — operating it: daily checks, incident playbooks, governance procedures.
* **[docs/DEMO.md](docs/DEMO.md)** — a three-minute demo script: what to set up, what to click, what to say.
* **[docs/PITCH.md](docs/PITCH.md)** — a three-minute pitch script on Sequoia's template, with the deck link.
* **[docs/PRE_IPO.md](docs/PRE_IPO.md)** — accepting tokenized pre-IPO stock, and what the issuers can do to you.
* **[docs/SUBMISSION.md](docs/SUBMISSION.md)** — the Stocklana hackathon form, filled in and within its limits.

```bash
pnpm install && anchor build && pnpm build:program
pnpm surfnet && pnpm bootstrap:local && pnpm demo
pnpm test
pnpm web
```

---

# Implementation Plan

*2026-09-21*

Stocker issues **stxUSD**, an overcollateralised stablecoin minted against tokenized equities on Solana, with **zero recurring cost** — the only money it ever consumes is the SOL to deploy the program. MakerDAO supplies the mechanism design; Solana's account model means none of its code ports, so this is a clean-room Anchor implementation of Maker's economics. Two findings drive everything below: there is **no free US equity price feed on Solana**, but Kamino pays to publish one onto public chain state that anyone can read for free — and Maker's Dutch auction does not port, because Solana has no reentrancy, so liquidation becomes a transaction-shape contract instead.

---

## The design in one page

A user locks a tokenized stock in a vault and mints stxUSD against it, up to a collateralisation ratio set per collateral type. Debt accrues a stability fee. If the vault falls below its ratio, anyone can liquidate it: seize collateral, sell it on Jupiter, repay the debt, keep a bonus. Fees and liquidation penalties accumulate; surplus buys back STK, the governance token; a deficit mints and sells it. That is MakerDAO's economics, and they are sound.

None of Maker's code comes with it. `dss` is Solidity against a storage-mapping model; Solana is accounts, rent and explicit account lists. So Maker is the specification, not the codebase — and every line is new, unaudited code, which is the central fact governing every decision below.

Four constraints shape the whole design:

**1. Zero recurring cost.** No subscriptions, no servers, no treasury outflows, no audit. The protocol must run untouched forever after deployment. This is the binding constraint and it kills the obvious oracle choices — Pyth Pro is $5,000/month for US equities, Chainlink Data Streams is allowlist-gated. The way out is in the next section and it is the most important idea in this document.

**2. No reentrancy.** Maker's Liquidation 2.0 sends collateral to the keeper, calls back into the keeper's code, then pulls payment — which is what lets a keeper liquidate with zero capital. Solana has no such call frame. The economics survive; the mechanism becomes a *transaction-shape contract* enforced by instruction introspection. marginfi has shipped exactly this, so it is a copy rather than an invention.

**3. Collateral is a Token-2022 wrapper that rebases and may be seizable by its issuer.** xStocks carry the ScaledUiAmount extension: raw balances stay constant, a multiplier carries corporate actions. Worse, tokenized equities plausibly carry a permanent delegate and a freeze authority, either of which is existential for a liquidation engine. This is an onboarding gate, not a coding problem.

**4. Exit liquidity is small and it is the real cap on protocol size.** Measured round-trip cost on Solana, September 2026: SPYx 3.0 bps at $10k, TSLAx 10.1 bps, AAPLx 57.6 bps. Routable depth is roughly $180k for SPYx and **$25–27k for TSLAx and AAPLx** — far below nominal pool TVL. No amount of good engineering makes a $25k-deep market safe to lend millions against. Debt ceilings get sized from that number and nothing else.

### What changed from the EVM version of this plan

| | Base/EVM plan | Solana plan |
| --- | --- | --- |
| Codebase | Fork `dss`, ~800 new lines | Clean-room Anchor, all new |
| Oracle | Chainlink Data Streams, ~$60k/yr | Kamino's Scope account, **$0** |
| Market-hours signal | Chainlink `marketStatus` field | Derived from two Scope entries |
| Liquidation | Dutch auction with callback | Receivership bracket, LTV-ramped bonus |
| Multiplier handling | Build it yourself | Already applied upstream |
| Recurring cost | ~$75k/yr | **$0** |
| Total spend | $40–90k audit + legal | ~$300–800 deploy gas |

One thing worth knowing before you start: **NestUSD already exists.** Launched 14 June 2026, xStocks-endorsed, "the first DeFi borrowing protocol for tokenized equities on Solana," minting nUSD against xStocks at 3% APR with LTVs from 60% (TSLAx) to 75% (SPYx) and debt caps of $1–5M. It uses Pyth, and it pauses liquidations rather than forcing sales when confidence widens. You are not first. Their stated principle is worth adopting verbatim: **collateral that cannot be liquidated cleanly is not real collateral.**

---

## The oracle

### There is no free equity feed on Solana

Stating this plainly because it is a design constraint, not a gap in research:

| Path | Status |
| --- | --- |
| Pyth Core free tier | Equity feeds removed **31 July 2026**. Pythnet sunset. Of 50 sponsored free feeds on Solana mainnet, **zero are equities** |
| Pyth Pro | **$5,000/mo** US equities, $10,000/mo all assets. Gates the signed payload, so you cannot post an equity update at any price without it |
| Chainlink Data Streams | Equities exist on Solana, but posting requires an allowlisted account in the Data Streams Access Controller and API credentials |
| Switchboard | Crypto only; a custom equity feed means buying the data yourself |
| Raydium CLMM / Meteora DLMM TWAP | Free and real, but see below |

Pythnet's sunset also removed the `PriceStatus` enum. **There is no on-chain market-open/closed flag on Solana at any price.** `PriceUpdateV2` carries only `price`, `conf`, `exponent`, `publish_time`, `prev_publish_time` and the EMA pair.

### Why the AMM TWAP is the wrong answer

The obvious free option is the tokenized stock's own AMM price, and Solana does have real on-chain TWAP oracles — Raydium CLMM ships a faithful Uniswap-V3 `ObservationState` (100 slots × 15s = 25 min, created automatically with every pool, geometric mean, written with the pre-swap tick), and Meteora DLMM has an `Oracle` with a 3h20m window that **anyone can extend permissionlessly** via `increase_oracle_length` for one-time rent. Orca Whirlpools has no price oracle at all; its `Oracle` account holds adaptive-fee state and zero price history.

So availability is not the problem. Three other things are:

1. **Depth.** Moving a 25-minute geometric TWAP by 10% means holding a dislocation for roughly 2.5 minutes — 375 Solana slots — and re-pushing costs a priority fee measured in cents, because there is no gas auction to bleed the attacker. Against $25k of routable depth, the inventory needed is trivial. Mango's $116M loss is the precedent: the oracle was not wrong, the market was thin.
2. **The oracle-bearing pool is becoming a backwater.** Real xStocks execution increasingly routes through private RFQ makers — SolFi, Flux, ZeroFi — that publish no observation array. A single $5 swap was observed routing across three such venues. Your TWAP would track the pool that is losing price discovery.
3. **The multiplier is invisible to the AMM.** Pool `sqrt_price` and `active_id` are in raw units, and ScaledUiAmount never changes raw balances. On a 4:1 split the multiplier goes ×4 and the pool price does not move — **your oracle is instantly 4× wrong, with no pool activity to signal it.**

### The answer: read Kamino's Scope account

Kamino runs an xStocks lending market and prices it through **Scope**, its open-source oracle aggregator. Scope's `OraclePrices` is a plain account. Reading it costs one readonly account, no CPI, no fee, no signer, no permission. Kamino pays the crank because a $3B protocol depends on it.

And what it publishes is better than anything you could build:

| Property | Value |
| --- | --- |
| Source | **Chainlink Data Streams** xStocks feeds |
| Multiplier | **Already applied** — `price × current_multiplier` = price of one xStock token |
| Corporate actions | **24h blackout** before a scheduled activation, with a readable suspension flag |
| Sanity bound | Each entry `ref_price`-bounded at **500 bps** against a Pyth Lazer feed on the underlying equity |
| Cost to you | **$0, forever, while Kamino keeps cranking** |

The multiplier application, from Scope's `chainlink.rs`:

```rust
let price_dec = chainlink_bigint_value_parse(&chainlink_report.price)?;
let current_multiplier_dec = chainlink_bigint_value_parse(&chainlink_report.current_multiplier)?;
let multiplied_price: Price = price_dec.try_mul(current_multiplier_dec)?.try_into()?;
```

That one line eliminates the entire ShareRate module from the EVM plan. **Kamino has already solved the problem that killed Edel Finance.**

Entries confirmed in Kamino's committed mainnet config — program `HFn8GnPADiny6XqUoWE8uRPPxb29ikn4yTuPa9MF2fWJ`, feed `3t4JZcueEzTbVP6kLxXrL3VpWx45jDer4eqysweBchNH`:

| Index | Entry | Bounded against |
| --- | --- | --- |
| 278 | ChainlinkX SPYx/USD | 417 (PythLazer SPY) |
| 280 | ChainlinkX QQQx/USD | 418 (PythLazer QQQ) |
| 268 | ChainlinkX NVDAx/USD | 411 (PythLazer NVDA) |
| 272 | ChainlinkX TSLAx/USD | 413 (PythLazer TSLA) |
| 258 | ChainlinkX AAPLx/USD | 409 (PythLazer AAPL) |

### Reading it safely

The dependency is real and must be defended. Indices are admin-mutable and there is no cryptographic asset binding in `OraclePrices` alone. But there is one in `OracleMappings`: for Chainlink entries the mapping pubkey **is** the Chainlink feed id. Pin it and index reassignment is fully defeated.

```rust
pub const SCOPE_PROGRAM: Pubkey = pubkey!("HFn8GnPADiny6XqUoWE8uRPPxb29ikn4yTuPa9MF2fWJ");
const ENTRY: usize = 56;
const PRICES_OFF: usize = 40;

// OraclePrices: 8 disc + 32 mappings + 512 * 56 = 28_712
// DatedPrice:   value u64 | exp u64 | slot u64 | ts u64 | generic [u8;24]

fn read_scope(prices_ai: &AccountInfo, mappings_ai: &AccountInfo,
              idx: u16, ilk: &Ilk, clock: &Clock) -> Result<Price> {
    require_keys_eq!(*prices_ai.owner, SCOPE_PROGRAM);
    require_keys_eq!(*prices_ai.key, ilk.scope_prices);       // pin the account
    let d = prices_ai.try_borrow_data()?;
    require!(d.len() == 28_712, Err::BadLayout);              // layout guard

    let m = mappings_ai.try_borrow_data()?;
    let raw_type = m[16_392 + idx as usize];
    require!(raw_type & 0x80 == 0, Err::OracleFrozen);        // frozen flag
    require!(raw_type & 0x7F == 37, Err::OracleTypeChanged);  // still ChainlinkX
    require!(&m[8 + idx as usize * 32 .. 8 + idx as usize * 32 + 32]
             == ilk.chainlink_feed_id.as_ref(), Err::OracleRepointed);

    let o = PRICES_OFF + idx as usize * ENTRY;
    let value = u64::from_le_bytes(d[o..o+8].try_into().unwrap());
    let slot  = u64::from_le_bytes(d[o+16..o+24].try_into().unwrap());
    let generic = &d[o+32..o+56];

    require!(value != 0 && slot != 0, Err::OracleUnset);      // catches reset/delist
    require!(generic[8] == 0, Err::OracleSuspended);          // corporate-action blackout
    require!(clock.slot - slot <= ilk.max_age_slots, Err::OracleStale);
    Ok(/* ... */)
}
```

`generic[8]` is the single most valuable byte in this design. It is the `ChainlinkXPriceData.suspended` flag, set during the 24-hour window before a corporate action activates, and it requires a manual resume. Refuse the price when it is set and the split/dividend problem handles itself.

### The licence, and the dependency

Two things to be clear-eyed about.

**Scope is BUSL-1.1 with `Additional Use Grant: None` until 2028-11-25.** Production use of the source is not licensed. Do not add `scope` or `scope-types` as a git dependency. Reading the account bytes that a deployed program publishes on-chain is almost certainly not use of the licensed work — it is reading public chain state, and the byte layout is a fact about a deployed program rather than copyrighted source. That distinction has not been tested and it is worth one conversation with counsel. Write your own structs from the layout above.

**Kamino owes you nothing.** No SLA, no contract, no notice period. If Kamino delists xStocks, the entries go stale and Stocker halts. That is acceptable only because the failure direction is correct — you halt rather than misprice — but it must be coded behaviour, not something discovered. And since no other free on-chain source of xStocks prices exists on Solana, **the fallback is "pause," not "switch."**

One mitigation worth taking: cross-bound the xStock price against the PythLazer *underlying equity* entry in the same account, exactly as Kamino does at 500 bps. It is free, it is one more array read, and it catches a corrupted xStock entry that the other checks miss. Note that it prices the company rather than the token, so the gap widens after each dividend — use it as a bound, never as a primary.

---

## The session engine

US equities have a live reference price for roughly 32.5 of the week's 168 hours. A stock can gap 20–30% on earnings at 16:05 ET with no bid until the next session; over a weekend that window is 65 hours. You cannot liquidate a gap. **So you liquidate before it** — tighten the required ratio while a market still exists to sell into, so every vault that survives to the close carries enough equity to absorb a worst-case gap.

That was the design on Base, built on Chainlink's `marketStatus` field. On Solana that field does not exist. It can be reconstructed for free.

### Deriving market-open from two oracle entries

Kamino publishes **two variants of each xStock**, and the pairing is the whole trick:

- **`Open`** entries update *only* when the underlying market is open. Overnight and at weekends they freeze at the last regular-session price.
- **`AllUpdates`** entries accept any report and keep moving 24/7, tracking the token.

So the market state falls out of comparing their timestamps, and the premium falls out of comparing their prices:

```rust
let open_entry = read_scope(prices, mappings, ilk.idx_open, ilk, clock)?;
let au_entry   = read_scope(prices, mappings, ilk.idx_all,  ilk, clock)?;

let market_open = clock.slot.saturating_sub(open_entry.slot) <= ilk.open_fresh_slots;
let basis_bps   = diff_bps(au_entry.value, open_entry.value);
```

Two free signals from two array reads:

1. **`market_open`** — the session flag, with no subscription and no hardcoded holiday calendar. Holidays, half-days and unscheduled closures all handle themselves, because the feed simply stops.
2. **`basis_bps`** — the token's premium or discount to its underlying. This is the number that tells you how dislocated the wrapper has become, and it has no equivalent in the Base design. Refuse to mint when it exceeds a threshold; that single check would have caught the Edel failure mode from the opposite direction.

The 3NJY feed carries both variants as twins — TSLAx 334/335, AAPLx 343/344, NVDAx 341/350, SPYx 370/348, QQQx 371/361 — so one account read gets you both.

### The four regimes

| Regime | Condition | Mint | Liquidation trigger |
| --- | --- | --- | --- |
| `OPEN` | `market_open`, basis in band | Yes | below `mat` |
| `PRECLOSE` | `market_open`, within `preclose` of the bell | **No new debt** | below `matClose` |
| `DARK` | `!market_open` | No | below `matPanic` only |
| `HALT` | suspended, stale, frozen, basis out of band | No | **none** |

Stocker cannot know when the bell rings without a calendar, and hardcoding one is exactly the brittleness worth avoiding. Instead, `PRECLOSE` is derived: the protocol tracks the rolling observed close time per ilk from the `Open` entry's last update, and treats the final `preclose` seconds before that time as the tightening window. It drifts by a few minutes around daylight saving and half-days, which is acceptable — erring early costs a slightly earlier liquidation, erring late costs a gap.

### The three-tier ratio ladder

One collateral type carries three liquidation ratios rather than one:

- **`mat`** — normal, enforced while open.
- **`matClose`** — *higher*, enforced during `PRECLOSE`. Vaults between `mat` and `matClose` become liquidatable in the final window of the session. The owner can top up or repay; if they do not, they are sold while a real bid exists.
- **`matPanic`** — *lower*, and the only trigger while `DARK`. For catastrophe, not routine breaches: a vault below it is close enough to insolvency that selling into a thin weekend book beats waiting.

Ordering is always `matPanic < mat < matClose`. Two formulas size them:

```latex
mat_{panic} \geq 1 + bonus_{max} + slippage_{dark}
```

```latex
mat_{close} \geq \frac{mat_{panic}}{1 - gap_{max}}
```

The second is the one that matters. It says a vault sitting exactly at `matClose` when the market closes still clears `matPanic` after the worst gap you are willing to underwrite. That guarantee is what the entire design buys.

Worked for a broad index token, with `bonus_max` = 15%, 20% expected dark-market slippage and `gap_max` = 12%: `matPanic` ≥ 135% → set 140%; `matClose` ≥ 140/0.88 = 159% → set 180%. `mat` = 160%.

For a mega-cap single name with `gap_max` = 35%: `matPanic` → 150%; `matClose` ≥ 150/0.65 = 231% → set 250%. `mat` = 200%.

### How the ladder is applied

Maker folds the liquidation ratio into a stored `spot` price, so one comparison does the collateralisation check. That works on Solana too and is worth keeping — but the ratio now depends on the regime, and the regime is computed at call time from the oracle. So `spot` is not stored state; it is derived in the instruction:

```rust
let mat = match regime {
    Regime::Open     => ilk.mat,
    Regime::PreClose => ilk.mat_close,
    Regime::Dark     => ilk.mat_panic,
    Regime::Halt     => return err!(Err::IlkHalted),
};
let spot = price.mul_div(RAY, mat)?;
require!(vault.art.mul(ilk.rate)? <= vault.ink.mul(spot)?, Err::Unsafe);
```

This is actually cleaner than Maker's arrangement. Maker needs a separate `poke` transaction to refresh `spot`, which creates a stale-price failure mode the docs warn about. Here every instruction that touches risk reads the oracle in the same transaction, so `spot` cannot be stale by construction — and the protocol never pays for a poke, which is the zero-cost requirement satisfied structurally rather than by subsidy.

### The reopen throttle

The failure mode nobody designs for is Monday morning. A weekend gap leaves dozens of vaults liquidatable at the opening bell, every keeper fires at once, and the sales land in the thinnest, most volatile minutes of the session — each one pushing the price down and making more vaults liquidatable.

Maker's answer is a throughput accumulator. Solana's idiom is simpler and needs no accumulator account: a **close factor** plus a per-liquidation value cap, which is what Kamino uses (`LIQUIDATION_CLOSE_FACTOR = 20`, `MAX_LIQUIDATABLE_VALUE_AT_ONCE = $500k`). Stocker adds a time ramp on the close factor for the first 15 minutes after `DARK` → `OPEN`:

```latex
close\_factor(t) = cf_{max} \times \min\left(1, \frac{t - t_{open}}{warmup}\right)
```

Vaults stay liquidatable throughout; only the fraction of each vault that can be closed per transaction is capped, so the unwind spreads across fifteen minutes of price discovery instead of one block. The ramp state is two fields on the `Ilk` account — no new account, no rent, no write contention.

---

## Program architecture

**One Anchor program.** Maker's module split — Vat, Spot, Jug, Dog, Clipper — becomes handler modules over shared zero-copy accounts, not separate programs. Deploying them separately would turn every cross-module call into a CPI at ~1,000 CU plus account re-serialization, and the 64-account transaction lock budget dies before a liquidation fits.

### Accounts

```
[b"config"]                 Config   ~1 KB    globals, emergency council, pause flags
[b"ilk", mint]              Ilk      ~1.5 KB  per collateral: Art, rate, mat ladder,
                                              duty, dust, line, oracle binding,
                                              T22 policy, bonus bounds  + padding
[b"vault", mint, owner]     Vault    ~200 B   ink, art, bump, flags      <- $0.18 rent
[b"gem", mint]              TokenAcct          collateral custody, authority = [b"auth"]
[b"auth"]                   PDA                single signer for all vaults + the mint
stxUSD mint                 Token-2022         mint_authority = [b"auth"], NO extensions
                                               beyond metadata — keep your own token boring
```

Three decisions worth defending:

**Per-ilk vaults, not a multi-collateral obligation.** Kamino's 3.3 KB `Obligation` costs $1.91 in rent today and that is a real onboarding tax. A 200-byte per-`(mint, owner)` vault costs **$0.18**, falling to $0.025 once SIMD-0437's rent reduction completes. More importantly it keeps the account count low enough that the liquidation bracket fits in the lock budget — see below. Make it closeable with `#[account(close = owner)]` when `ink == 0 && art == 0` so users get their rent back.

**Fixed arrays with reserved padding, not `Vec`.** Zero-copy accounts cannot grow safely in place. Every account gets generous `_reserved` padding at the end so fields can be added later without a migration. Anchor 1.0's `Migration<'info, From, To>` exists if you get it wrong, but designing so you never need it is cheaper.

**Never hardcode rent.** Always `Rent::get()?.minimum_balance(space)`. Three more rent step-downs are scheduled and any constant will over-charge users.

### The unit system

Keep Maker's fixed-point discipline, which survives the port intact and is the cheapest correctness win available. Debt is stored as normalised `art`, with actual debt = `art × rate`. One `rate` bump re-prices every vault in an ilk in O(1) — the trick that makes per-ilk stability fees free, and which matters more on Solana than on Ethereum because you cannot iterate accounts.

Use `u128` fixed-point throughout rather than Maker's three-tier wad/ray/rad, since Rust gives you `u128` natively and the `rad` tier existed mainly to dodge Solidity's precision loss. Pick one scale — `1e18` — and use checked arithmetic everywhere. `I80F48` (the `fixed` crate) is what marginfi and Kamino use and is a reasonable alternative; the important thing is choosing once and never mixing.

### Instruction set

| Instruction | Maker analogue | Notes |
| --- | --- | --- |
| `init_ilk` | `Vat.init` + `file` | Admin. Runs the Token-2022 extension gate |
| `open_vault` | `CDPManager.open` | Permissionless, creates the PDA |
| `modify_vault` | `Vat.frob` | Deposit/withdraw/mint/repay in one, reads oracle inline |
| `accrue` | `Jug.drip` | Permissionless, folds `rate` |
| `start_liquidation` | `Dog.bark` | Opens the receivership bracket |
| `seize` | `Vat.grab` | Collateral out, zero capital so far |
| `repay_debt` | — | Burns stxUSD against `vault.art` |
| `end_liquidation` | `Clipper.take` economics | Enforces the bonus cap and health improvement |
| `peg_swap` | `DssPsm` | 1:1 USDC, concentration-capped |
| `close_vault` | — | Refunds rent |
| `terminate_ilk` | `End` (scoped) | Corporate-action escape hatch |

### Authority

Maker's flat `wards` model does not translate and should not be imitated. Solana's equivalent risk is worse: **whoever holds the program's upgrade authority can replace the program and drain every vault.** Drift lost ~$285M on 1 April 2026 to exactly this — not a code bug, but a 2-of-5 multisig with *zero timelock* plus pre-signed durable-nonce transactions obtained by social engineering.

So, in order of importance:

1. **Upgrade authority behind a multisig with a mandatory timelock.** This is Maker's GSM delay and it is the single most valuable governance primitive to port.
2. **Reject transactions containing `AdvanceNonceAccount`** on every admin instruction. Kamino ships `tx_includes_advance_nonce_ix()` for this and it directly defeats the Drift vector.
3. **Two-step authority transfer** — a cached pending owner who must accept.
4. **A separate emergency council with pause-only powers**, distinct from the parameter-setting owner. Pausing must not wait on the timelock; parameter changes must.

### Anchor constraints that are not optional

Four of the eight largest Solana lending exploits were account-validation failures. The constraints below are each a specific historical loss:

- `has_one = ilk` on every `Vault`, `has_one = config` on every `Ilk`. Without it, a vault from ilk A can be liquidated under ilk B's parameters.
- `address = expr` pinning every oracle account. Loopscale lost $5.8M because a program-ID check existed on one code path and not another.
- `Interface<'info, TokenInterface>` rather than an unchecked token program account.
- Account discriminators and owner checks, which Anchor gives you free on `Account`/`AccountLoader` — Cashio's $52.8M infinite mint was a missing account validation of exactly this kind.
- **Never CPI for a price.** Push prices through account reads with explicit binding. This is the Loopscale lesson stated as a rule.

Target Anchor 1.0: its duplicate-mutable-account runtime error closes a whole bug class for free.

---

## Collateral integration

The oracle section removed the hardest part of this — Kamino's feed already applies the multiplier, so Stocker never computes a token price from a raw equity price. What remains is custody, and custody is where tokenized equities can quietly become unusable.

### The Token-2022 extension gate

Stocker must enumerate a mint's extensions at onboarding **and** validate on every transfer, denying by default. Deny-by-default matters: a new extension type added to Token-2022 next year is then automatically rejected rather than silently permitted.

| Extension | Threat | Verdict |
| --- | --- | --- |
| `PermanentDelegate` | Issuer can move or burn **from your vault** without your signature | **Reject** |
| Freeze authority / `DefaultAccountState=Frozen` | Vault frozen → liquidation transfers fail → bad debt with no remedy | **Reject** |
| `TransferHook` with a set program | Arbitrary code on every transfer; can revert, burn your CU budget, or demand accounts you did not pass | **Reject unless unset** |
| `NonTransferable` | Collateral cannot be seized at all | **Reject** |
| `TransferFeeConfig` nonzero | Received ≠ sent; silent undercollateralisation | **Reject unless 0** |
| `Pausable` currently paused | Transfers fail mid-liquidation | **Reject while paused** |
| `ConfidentialTransfer` auto-approve | Balances move to a state you cannot read | **Reject** |
| `ScaledUiAmount` | Valuation, handled below | Accept |
| `MetadataPointer`, `TokenMetadata` | Harmless | Accept |

**The one place to deliberately diverge from Kamino:** Kamino *permits* `PermanentDelegate`, a considered risk acceptance so it can support regulated RWAs that legally require clawback. Do not follow them. A permanent delegate means the issuer can zero your vault while debt remains outstanding — that is not collateral, it is an unsecured credit exposure to the issuer wearing collateral's clothes. If you ever accept such a mint anyway, cap its `line` at a loss the surplus buffer can absorb and label it honestly in the docs.

This gate may disqualify xStocks outright. The official developer docs confirm only Scaled UI; secondary sources discuss pausable, permanent delegate, transfer hook and confidential balances as *available* options with per-token deployment varying. Given the regulatory posture of tokenized equities, **assume a permanent delegate and a freeze authority are present until you have read the mint and proven otherwise.** This is the first thing to check, before any code gets written, because a negative answer changes the project.

### ScaledUiAmount: store raw, value scaled

On Solana the extension leaves raw balances constant and carries corporate actions in a multiplier applied at display time. That is *good* for a vault — far better than EVM's rebasing `balanceOf()` — provided one rule holds:

**`Vault.ink` stores the raw token amount. Valuation multiplies by the oracle price, which already includes the multiplier.**

Get this backwards and a 4:1 split silently mis-values every vault by 4× in whichever direction you chose. Since Scope's `ChainlinkX` price is `equity_price × current_multiplier` — the price of one raw token — the arithmetic is simply `value = ink × scope_price`, with no multiplier handling in Stocker at all. That is the whole benefit of using Kamino's feed instead of building your own.

The corporate-action window is handled by the suspension byte: Scope suspends the price for 24 hours before a scheduled activation and requires a manual resume. Stocker refuses the price when suspended, which puts the ilk into `HALT` — no mint, no liquidation — across the whole event. Note the activation timestamp **may be published already in the past**, so there is no guaranteed lead time and the blackout must be enforced whenever the multiplier changes, not only around a scheduled switch.

### Corporate actions with no on-chain signal

A cash merger converts the collateral to cash at the issuer's discretion; a delisting halts trading immediately. Neither is flagged by any oracle. The only available response is a governed force-close:

```
terminate_ilk(ilk, settlement_price)
```

It freezes the ilk, fixes a settlement price, and opens a window in which owners repay and withdraw at that price, after which the remainder is settled. It is global settlement scoped to one collateral type.

This is a genuine centralisation vector and should be documented as one rather than buried. Governance sets the price, so governance can steal with it. Bound it: `settlement_price` must be within a set percentage of the last valid oracle reading, and the instruction sits behind the full timelock.

### The onboarding checklist

All eight, before any `line` above zero:

1. Mint read directly on mainnet; `get_extension_types()` enumerated against the table above.
2. A Kamino Scope entry exists for it, with both `Open` and `AllUpdates` variants.
3. The Chainlink feed id pinned into the `Ilk` config, so index reassignment is detectable.
4. Simulated dividend and 4:1 split run against a mainnet fork, asserting no vault mis-values.
5. Suspension-flag behaviour exercised — confirm the ilk halts and recovers.
6. **Routable depth measured with live Jupiter quotes, on a weekend**, at the intended `hole` size. Not pool TVL — routable depth. These differ by an order of magnitude.
7. `gap_max` estimated from at least two years of the underlying's overnight and weekend moves.
8. Ninety days at a token ceiling before a real one.

Step 6 is the one that gets skipped under pressure and the one that causes insolvency. Nominal pool TVL for TSLAx is about $2.06M; routable depth is about **$25k**. Anyone sizing a debt ceiling from the first number has already lost the money.

**A note on pool selection if you ever do read an AMM:** never discover pools at runtime. A listing observed on 20 September 2026 showed a "Raydium CPMM AAPLx/USDC" pool at $3.3 *billion* TVL against a $51.6M token market cap — a garbage or spoofed pool whose TVL is computed from a nonsense internal price. A naive "read the deepest pool" oracle would have picked it.

---

## Liquidation

### Why the Dutch auction does not port

Maker's `Clipper.take` sends collateral to the buyer, calls back into the buyer's code, and only then pulls payment. That callback is what makes keeper capital unnecessary — and it is the fix that made Maker survive 2022 after failing catastrophically in 2020, when capital lockup plus a 10-minute bid window let a single keeper win $8.32M of ETH for **zero DAI**.

On Solana that call frame does not exist:

- CPI into the keeper's program requires the program to be known at config time, or you have an arbitrary-CPI vulnerability. That is precisely Loopscale's $5.8M root cause.
- CPI depth caps at 5, and `liquidate → keeper → Jupiter → DEX → pool` exhausts it and the CU budget.
- Jupiter's own guidance is **do not CPI into Jupiter** — routes span multiple DEXes and blow the transaction size limit.

A time-decaying auction is also the wrong shape here for a second reason: each auction needs its own rent-paying account, and every keeper races on one writable account.

### What replaces it: the receivership bracket

The economics survive; the mechanism becomes a **contract about the shape of the transaction**, enforced by reading the instructions sysvar. marginfi has shipped this, so it is a copy rather than an invention.

```
ix[0..k]  oracle-refresh instructions      (allowlisted programs only)
ix[k]     start_liquidation                 <- must be the FIRST Stocker ix
ix[k+1]   seize                             <- collateral out to the keeper; zero capital so far
ix[k+2]   <Jupiter swap>                    <- top-level, never CPI
ix[k+3]   repay_debt                        <- burns stxUSD against vault.art
ix[n-1]   end_liquidation                   <- must be LAST; enforces the economics
```

`start_liquidation` snapshots health and price into the vault, sets an `IN_RECEIVERSHIP` flag, and asserts via `sysvar::instructions`:

- this instruction is top-level — **both** the stack-height check and the sysvar check, since each alone is spoofable;
- `end_liquidation` is the last instruction;
- every instruction belongs to `{Stocker, ComputeBudget, Jupiter, AssociatedToken}`;
- no instruction is `AdvanceNonceAccount`.

`end_liquidation` is Maker's economics check, deferred to the end of the transaction:

```rust
let bonus = interpolate(ilk.min_bonus_bps, ilk.max_bonus_bps, ltv_distance);
let bonus = bonus.min(ONE - ltv);                    // never mint bad debt
require!(seized <= repaid * (ONE + bonus), Err::PremiumTooHigh);
require!(health_after > health_before || below_dust, Err::HealthNotImproved);
```

This gives the keeper exactly what Maker's callback gave: collateral before payment, zero capital required. Atomicity comes from Solana's all-or-nothing transaction semantics, which is **stronger** than revert-on-callback-failure.

### Bonus on health, not on time

Maker ramps the price down over time. Solana's idiom ramps the bonus up with how far past the line the vault is — Kamino's `calculate_liquidation_bonus`. It is better for this use case: stateless, no auction account, no rent, no write contention, and it self-cancels when the price recovers.

The critical line is the clamp `bonus ≤ 1 - ltv`, which makes it **arithmetically impossible for a liquidation to create bad debt**. Maker has no equivalent; it relies on `chop` plus auction price floors and got it wrong once. Copy the clamp.

Bonus bounds: `min_bonus_bps` = 500 (5%, marginfi's floor and roughly the market rate), `max_bonus_bps` = 1500 for index collateral and 2000 for single names, reflecting the deeper discount a keeper needs to move thin inventory.

### Throughput limits

Maker's `hole`/`Dirt` accumulator becomes two constants plus the warmup ramp:

| Limit | Value | Purpose |
| --- | --- | --- |
| `close_factor` | 20% of debt per liquidation | Stops one keeper eating a whole vault in one block |
| `max_liquidatable_at_once` | $25k | Sized to routable depth, not to Kamino's $500k |
| `close_value` | $50 | Below this, full close — dust vaults must be clearable |
| warmup ramp | 15 min after reopen | Spreads the Monday cascade |

### Keeper reality

The honest problem: **Stocker is competing for attention from existing MEV searcher infrastructure with a tiny addressable market.** Keepers need Yellowstone gRPC for account streaming, Jito bundles for submission, and competitive tips running 50–70% of expected profit. Nobody builds that for a protocol with $500k of debt.

So **run your own keeper from day one and treat third parties as upside.** This is the one place where "zero cost" bends: a keeper needs an RPC endpoint and a process somewhere. Free tiers exist and are adequate at this size, but if the choice is between paying $50/month for a reliable endpoint and having no liquidations during a gap, pay it — or accept explicitly that liquidation is best-effort and size `mat` for a world where nobody shows up.

A bounded mitigation worth building: allow **self-liquidation at a reduced bonus**. A vault owner who is about to be liquidated can close their own position at, say, a 1% bonus rather than 5%. It costs nothing to implement, gives users a reason to deleverage voluntarily, and quietly reduces how often a keeper is needed at all.

### Account budget

The liquidation bracket fits, and the per-ilk vault design is why: config 1 + ilk 1 + vault 1 + Scope prices 1 + Scope mappings 1 + gem vault 1 + stxUSD mint 1 + keeper ATAs 2 + token programs 2 + ix sysvar 1 + signer 1 = **13 accounts**, leaving ~50 of the 64-account lock budget for the Jupiter route. Kamino's multi-collateral equivalent starts at 20–25 and runs out.

---

## Peg architecture

There is no redemption guarantee in a CDP stablecoin. The peg is the sum of several arbitrage loops of very different strength, and being honest about which is which prevents over-relying on the weak ones.

| Loop | Speed | Strength | Bounded by |
| --- | --- | --- | --- |
| Peg module swap | Instant | Hard, both directions | Its cap and inventory |
| Stability fee | Days–weeks | Soft | Willingness to unwind leverage |
| Vault arbitrage | Hours | Soft | Collateral availability |

The stability-fee loop alone is far too slow. Maker learned this in 2019 by ratcheting the fee from 0.5% to 20.5% chasing a sub-$1 peg and never getting there. The peg module is what actually collapsed DAI's realised volatility, and stxUSD needs one from day one.

### `peg_swap`

A 1:1 USDC swap with fees `tin` (in) and `tout` (out). Mechanically it is a single protocol-owned vault moving collateral and debt by identical amounts on every operation, with the collateral price hardwired to $1. Its collateralisation ratio is exactly 100.000% at all times and no price path makes it liquidatable — no keeper, no liquidation, no bonus.

**Which means its cap is the only risk control that exists.** There is no ratio buffer behind it.

### The concentration cap

Maker's PSM is its most-criticised component, and the criticism is structural rather than about USDC specifically. **A one-directional 1:1 peg to asset X makes your stablecoin a strictly worse-or-equal claim on X.** Arbitrageurs stop it trading meaningfully above X; nothing stops it trading below. On 11 March 2023 USDC broke to about $0.88 and DAI followed to about $0.885, because DAI was a claim on a USDC-heavy reserve. At the peak roughly half of DAI's backing was PSM USDC.

Do not repeat this. The fix is about ten lines: **cap peg-module debt as a fraction of total stxUSD supply, enforced on-chain**, rather than as an absolute ceiling governance keeps raising.

```rust
fn max_peg_debt(config: &Config) -> u128 {
    config.total_debt.mul_div(config.peg_share_cap, ONE)   // peg_share_cap = 0.35e18
}
```

At a 35% cap, a full USDC depeg to $0.88 costs stxUSD about 4.2% rather than 12%, and the module cannot grow to dominate the reserve without an explicit governance decision to raise the fraction. Strictly better than Maker's design, for almost no code.

Keep `tin`/`tout` at zero in normal operation and use them as a directional valve in a crisis — the March 2023 template: raise `tin` on the depegging asset so it is expensive to dump into the protocol, raise `tout` on the healthy one so good reserves cannot be drained. Put both behind the emergency council so they move without the timelock.

### Reserve yield: deliberately not taken

On Base this was the centrepiece — Maker became durably profitable only when it converted idle PSM reserves into T-bills, taking revenue from about $70M annualised in May 2023 to $203M by October. The crypto-native version on Solana is routing reserves into a yield-bearing stablecoin.

**Stocker should not do this at launch**, for one reason: it adds a counterparty and a withdrawal-delay risk to the one component whose entire job is to be instantly redeemable at par. The peg module's value is that it is boringly, provably 1:1. Yield on the reserve converts it into a position.

This is also the point where zero-cost changes the calculus honestly. On Base, reserve yield was how you paid a $75k/year oracle bill. Here there is no bill. **The protocol does not need the revenue, so it should not take the risk.** Revisit only if a treasury ever needs funding, and then with a liquid buffer of at least 25% held in raw USDC.

### No savings rate

`Pot` is out of scope permanently, not just at launch. A savings rate mints stablecoin *and an equal amount of protocol debt* — it is paid by issuing debt against future fees, not out of collected ones. If it exceeds blended asset yield the protocol is structurally short. Maker's Enhanced DSR in August 2023 went 3.19% → 8% overnight, grew supply and torched margin simultaneously.

A protocol with no treasury and no revenue target cannot afford that lever, and adding it would contradict the zero-cost premise: a savings rate is a recurring cost by construction.

---

## Risk parameters

Launch values for two collateral tiers plus the peg module. Re-derive every one of these against live Jupiter quotes before mainnet — the liquidity numbers behind them are from published September 2026 measurements, not from your own pools.

| Parameter | `SPYX` (index) | `NVDAX` (mega-cap) | `PEG-USDC` |
| --- | --- | --- | --- |
| `mat_panic` | 140% | 150% | — |
| `mat` | 160% | 200% | 100% |
| `mat_close` | 180% | 250% | — |
| Effective max LTV | 62.5% | 50% | 100% |
| `duty` (stability fee) | 3.0% | 5.0% | 0% |
| `line` at launch | $150,000 | $50,000 | 35% of supply |
| `dust` | $100 | $100 | 0 |
| `min_bonus_bps` | 500 | 500 | — |
| `max_bonus_bps` | 1500 | 2000 | — |
| `max_liquidatable_at_once` | $25,000 | $10,000 | — |
| `close_factor` | 20% | 20% | — |
| `max_age_slots` | 1,500 (~10 min) | 1,500 | — |
| `open_fresh_slots` | 750 (~5 min) | 750 | — |
| `max_basis_bps` | 300 | 500 | — |
| `gap_max` assumed | 12% | 35% | — |
| `preclose` | 30 min | 30 min | — |
| `warmup` | 15 min | 15 min | — |

System-level: total `Line` = $400k at launch; `hump` (surplus buffer) = $25k; timelock = 48h; emergency council pause bypasses it.

### Where the numbers come from

**`line` is set from routable depth, and that is the whole story.** Measured round-trip cost, September 2026: SPYx 3.0 bps at $10k with about $180k routable; NVDAx 9.9 bps with about $1.7M nominal but far less routable; TSLAx 10.1 bps; AAPLx 57.6 bps at $10k against about $26k routable. There are **no published measurements at $50k or $250k**, and the curves are already convex by $10k.

So: SPYx gets $150k, which is already close to its entire routable depth and should be treated as the ceiling rather than a starting point. NVDAx gets $50k. AAPLx and TSLAx do not get listed at launch at all — $26k of routable depth cannot support a meaningful debt ceiling, and listing them would be the decision that eventually produces bad debt.

For calibration: NestUSD caps TSLAx at $1M against roughly $1.3M of nominal liquidity. Against $25k of *routable* depth, even that looks aggressive. Stocker's numbers are deliberately an order of magnitude below.

**`mat` = 160% / 200%.** Kamino runs 35–50% LTV on tokenized equities; NestUSD runs 60–75%; Morpho on Base runs 62.5–77%. Stocker sits near Kamino, because a stablecoin issuer has a harder solvency constraint than a lending market: a lending market's bad debt is its suppliers' problem, while a stablecoin's bad debt breaks the peg for everyone holding it.

**`duty` = 3% / 5%.** With no savings rate, the reference is the risk-free rate and the spread is the risk premium. NestUSD charges a flat 3% APR, which is the competitive anchor — Stocker's index tier matches it and its single-name tier prices the gap risk.

**`max_basis_bps`.** The new parameter with no Maker equivalent, enabled by the `Open`/`AllUpdates` pair: refuse to mint when the token's premium or discount to its underlying exceeds this. Cross-wrapper spreads observed on 1 August 2026 ranged +0.07% on AAPL and GOOGL to +0.92% on QQQ, so 300 bps is loose enough not to bind in normal conditions and tight enough to catch a real dislocation.

**`max_age_slots` = 1,500.** Roughly ten minutes at 400ms slots. This must be looser than you would set for a crypto asset, because the feed genuinely stops at 16:00 ET — tightening it would put every ilk into permanent `HALT` overnight. The `Open`/`AllUpdates` split is what lets both checks coexist: `AllUpdates` must be fresh for any operation, while `Open` going stale is the *signal*, not an error.

**`dust` = $100.** Must satisfy `dust × min_bonus > gas + keeper effort`. At 5% that is $5 of bonus against sub-cent Solana fees, which is fine. The binding consideration on Solana is different from Ethereum: it is vault rent, at about $0.18, which must be small relative to `dust` or opening a vault is uneconomic.

### Scaling up

There is no auto-line at launch and there should not be. With ceilings this close to measured depth, automatic increases would be automating the one decision that requires human judgment. Raise `line` by governance, on the schedule in the build plan, and only after observing a real liquidation clear at an expected price.

---

## The zero-cost budget

### What deployment actually costs

Solana rent is `(128 + data_size) × lamports_per_byte`. SIMD-0437 is cutting `lamports_per_byte` in five steps; step 2 landed on 11 September 2026 at 5,080, and steps 3–5 take it to 696 — a 90% cut overall — targeted at Agave 4.4 around November 2026.

At the current 5,080 lamports/byte with SOL at about $108:

| Item | Now | After step 5 |
| --- | --- | --- |
| Program, 500 KB | $282 | $39 |
| Program, 1 MB | $577 | $79 |
| `Config` account | ~$0.60 | ~$0.08 |
| `Ilk` account, each | ~$0.90 | ~$0.12 |
| Collateral token account, each | $0.16 | $0.02 |
| **Total protocol deploy** | **~$300–800** | **~$40–110** |

User-side, a vault is about 200 bytes: **$0.18 now, $0.025 later**, refunded on close.

**Concrete recommendation: deploy after the rent reduction completes.** If you are not shipping before November 2026, waiting saves roughly an order of magnitude, and the schedule aligns with a realistic build timeline anyway. Budget for the transient double-funding during deploy (buffer plus programdata, refunded when the buffer closes), pass `--max-len` explicitly, and sweep orphaned buffers from failed deploys with `solana program close --buffers` — they hold real SOL.

### What the protocol never pays for

| Cost line | How it reaches zero |
| --- | --- |
| Oracle data | Read Kamino's Scope account. Kamino pays the crank |
| Oracle posting | Never posts. Pure account read, no CPI, no fee |
| Price refresh | No `poke` transaction exists — prices are read inline by whoever acts |
| Keeper incentives | Paid from the liquidation bonus, which comes out of the liquidated vault |
| Vault rent | Paid by the user opening it, refunded on close |
| Frontend | Static build on IPFS behind an ENS or SNS name |
| Governance execution | Whoever submits the transaction pays its fee |

The structural reason this works, and the one idea worth carrying into every future decision: **every operation is paid for by whoever benefits from it, in the same transaction.** A minter pays to read the oracle. A liquidator pays for the swap and takes the bonus. A user pays their own vault rent and gets it back. Nothing is subsidised, so there is nothing to keep funding.

That is also *why* the pull model is correct rather than merely cheap. Maker pays about $135k/year per collateral type in oracle gas on Ethereum L1 because someone must keep `spot` fresh whether or not anyone is trading. Stocker has no such line, and as a bonus cannot suffer the stale-`spot` failure Maker's own documentation warns about.

### The three costs that are real

Being straight about where the zero breaks:

**1. The keeper.** A liquidation bot needs an RPC endpoint and a process. Free tiers work at this size, but a free endpoint will not win a race against a Jito-bundled searcher, and during a gap it may not land at all. Either accept that liquidation is best-effort and size `mat` for a world where nobody shows up — which the parameters above already do — or spend a small amount on a reliable endpoint. Do not pretend this line is zero when it is merely small.

**2. Your time.** Not a cash cost, but the largest real one. A clean-room Anchor CDP with this feature set is a serious build, and the sections above are a specification, not a weekend.

**3. Security.** This is the big one and it gets its own section next. The zero-cost constraint rules out a paid audit, and that does not reduce risk — it moves it onto users.

### Revenue, for completeness

With no costs, every unit of revenue is surplus rather than survival. At a blended 3.5% stability fee, $400k of debt produces about $14,000/year, plus liquidation penalties.

The important consequence is strategic: **there is no revenue target the protocol must hit to survive.** Maker earned 183,000 DAI in all of 2018 and was kept alive by a foundation spending tens of millions. Stocker cannot die from low usage — it can only die from bad debt or a bug. That should shape priorities completely: there is no reason to chase TVL, raise ceilings, or list thin collateral to grow revenue, because the protocol does not need the revenue. Growth is optional. Solvency is not.

---

## Tokenomics

### STK's three roles

Same structure as MKR, because the structure is right: governance, recapitalisation backstop, value accrual. Holders set every risk parameter, capture the upside through buybacks, and are diluted first when losses exceed the surplus buffer. Bank equity — residual claimant on profits, first loss on defaults, and the party voting on lending standards.

**Do not believe the backstop is solvency capital.** Maker's debt auctions after Black Thursday minted 20,980 MKR for 5.3M DAI — about 2.1% dilution — and Paradigm, already a large holder, won 72 of 106 auctions. The mechanism works for a small hole and concentrates governance in whoever has capital at the worst moment. It is reflexive and probably non-functional at scale, because absorbing newly minted STK requires a market willing to buy it precisely as confidence collapses.

Size the surplus buffer and the throughput caps as though the backstop will never fire. It is a signalling device that buys time, not capital.

**The loss waterfall is the more important lesson.** Maker's failure in 2020 was not the debt auction — it was that vault owners bore an uncapped loss caused by parameters they did not set, and MKR holders then voted **not to compensate them**, drawing a $28M class action. Write the waterfall into the program: who absorbs a shortfall, in what order, up to what cap. A protocol whose loss allocation is a post-hoc governance vote has not specified its loss allocation.

Stocker's waterfall, in order: the liquidation bonus clamp (`bonus ≤ 1 - ltv`) prevents most bad debt arithmetically; the surplus buffer absorbs the rest; STK dilution is last and is capped per epoch so a single event cannot hyperinflate the token.

### Supply and distribution

1,000,000 STK, fixed initial supply, minted only by the backstop.

| Allocation | Share | Terms |
| --- | --- | --- |
| Governance treasury | 50% | Released only by executive vote |
| Contributors | 25% | 1-year cliff, 4-year linear vest |
| Protocol-owned liquidity | 15% | Paired into STK/stxUSD, never sold |
| Retroactive user rewards | 10% | Streamed to vault users over 24 months |

No private sale, no investor allocation, no security-fund carve-out — with no costs there is nothing to fund. That is the point of the exercise and it is achievable precisely *because* the cost base is zero.

**The one thing to get legal advice on before it exists.** *SEC v. Terraform* held MIR was an investment contract because holders expected profits from the team's efforts to grow the protocol and its fee generation — reasoning that maps onto almost any fee-accruing DeFi governance token. The same case cut favourably on the mechanism itself: the court **rejected** the SEC's security-based-swap theory for mAssets, holding that overcollateralised minting transfers no financial risk. So the CDP is the defensible part and the token is the exposed part.

That asymmetry suggests a real option: **ship without a token.** Nothing in this design requires STK to function. The protocol collects fees into a buffer and works. A token adds governance, a backstop and the single largest piece of legal exposure, in exchange for value accrual the protocol does not need to survive. Launching tokenless and adding governance later, once there is something worth governing, is defensible and probably correct.

### Value accrual, if there is a token

Surplus above `hump` routes through a splitter rather than straight to a burn. Maker's own Smart Burn Engine started this way — buying MKR and pairing it into a protocol-owned LP rather than destroying it — and the Sky-era splitter routes across burn, treasury and staking rewards. Sky's cumulative buybacks passed 108M USDS by February 2026 with the repurchased tokens described as entering the **treasury**, not being destroyed.

For a new protocol, protocol-owned liquidity beats burn outright: it creates the depth the token needs to function both as a governance asset and as backstop collateral, and it is a retained asset rather than a destroyed one. A thin STK market makes the backstop *worse*, because dilution into no liquidity raises nothing.

Launch split: **70% protocol-owned liquidity, 30% burn**, revisited once the STK/stxUSD pool is deep enough that more liquidity has diminishing returns.

---

## Launching unaudited

Every other constraint in this document has a clean engineering answer. This one does not, and it deserves to be stated without softening.

**Skipping the audit does not remove the cost. It transfers it to whoever deposits.** The money at risk is theirs, and they will not have read the code. Every other zero-cost decision here is genuinely free — reading a public account instead of paying for a feed costs nobody anything. This one is free only to you.

That is worth sitting with, because the whole design is new code. There is no `dss` to fork on Solana. The Anchor program below is the first time these mechanisms will have run anywhere.

### What the history says

Solana lending losses, with root causes:

| Protocol | Loss | Cause |
| --- | --- | --- |
| Cashio | $52.8M | Missing account validation — one unchecked field |
| Mango | $116M | Oracle manipulation of a thin market |
| Crema | $8.8M | Missing owner check on tick accounts |
| Loopscale | $5.8M | Program-ID check on one path, missing on another |
| Drift | ~$285M | Governance — 2-of-5 multisig, zero timelock |
| Solend | $1.26M | Stale price feeds in isolated pools |

**Not one of these is an exotic cryptographic failure.** They are a missing check, a thin market, an inconsistent code path, and a governance shortcut. That is genuinely encouraging, because it means the failure modes are enumerable and the mitigations are mostly discipline rather than money. It is also sobering: every one of those teams believed their code was correct.

### How to bound the risk without spending

None of these is a substitute for an audit. Together they change the shape of the exposure.

**Cap the downside in the code, not in the docs.** A global debt ceiling of $400k is also a bug bounty ceiling. Make it a hard constant, and make raising it require the timelock. The single most effective unaudited-launch measure is that the maximum loss is a number you chose in advance.

**Deposit your own money first, alone.** Run the protocol with only your capital in it for a month. Not a testnet — mainnet, real money, real keepers, real weekends. If something is wrong, you find it with your funds at risk rather than someone else's.

**Ship the rate limiter Solend built after being burned.** A per-window cap on total value leaving the protocol is roughly 56 bytes of state and directly answers the drain-in-one-transaction class. Cashio's $52.8M left in minutes; a rate limiter turns a catastrophe into an incident you can respond to.

**Use the free security tooling seriously.** Not as a checkbox:

- Formal verification of the core invariants with Certora or Kani. The invariants worth proving are few and precise: total debt equals the sum of vault debts; a liquidation never increases LTV; `bonus ≤ 1 - ltv` holds under all inputs.
- Fuzzing with Trident or a LiteSVM harness, run continuously, targeting the arithmetic paths.
- `cargo-audit` and Anchor's own lints in CI.
- Soteria / X-Ray static analysis.

**Write the invariants down before the code.** The four above are the specification. Anything the program can do that violates one is a bug by definition, and having them written makes fuzzing and review mean something.

**Run a bug bounty denominated in STK.** Costs nothing until it pays out, and if it pays out it was worth it. Immunefi lists for free.

**Publish everything, and say plainly that it is unaudited.** On the frontend, in the README, in the first line of the docs. Not buried in a disclaimer. People can price risk they know about.

**Take the free reviews that exist.** Post the code publicly and ask. The Solana security community reviews interesting work for reputation, and a novel oracle design and a clean receivership implementation are interesting. This is unreliable and worth doing anyway.

### The honest recommendation

Build it, test it hard, deploy it, and run it with your own money at a ceiling you can afford to lose. Then, before opening it to anyone else, reconsider the audit — by that point a contest pool is fundable from the token treasury rather than from your pocket, and **Code4rena's conditional-pool structure refunds 96% if no High or Medium issues are found.** For a clean codebase, the capital needs to be escrowed, not spent.

That sequencing keeps the zero-cost constraint intact through launch and puts the security spend where it can be paid by the protocol instead of by you. If you would rather not, that is a legitimate choice — but make it deliberately, disclose it loudly, and keep the ceiling small enough that it stays your loss rather than someone else's.

---

## Build plan

Six phases with a hard gate between each. The gates matter more than the schedule.

### Phase 0 — Verify the premise

**Before writing any code**, because two findings can end the project and both are a day's work to check.

1. **Read the xStock mints on mainnet.** Enumerate `get_extension_types()` for SPYx, QQQx, NVDAx, TSLAx, AAPLx. If a permanent delegate or freeze authority is present, tokenized equities are an unsecured credit exposure to the issuer rather than collateral, and the project needs rethinking.
2. **Confirm the Scope entries are live and cranked.** Fetch `3t4JZcueEzTbVP6kLxXrL3VpWx45jDer4eqysweBchNH` and `3NJYftD5sjVfxSnUdZ1wVML8f3aC6mp1CXCL6L7TnU8C`, verify `owner == HFn8...`, check `data.len() == 28_712`, and read entry 278 (SPYx). Then **poll it at 03:00 UTC on a Saturday.** If the `AllUpdates` entry keeps moving while `Open` freezes, the session engine works exactly as designed. If both freeze, the regime logic needs rework.
3. **Measure routable depth** with live Jupiter quotes at $10k, $50k and $100k, on a weekday and a weekend. Published figures stop at $10k and everything in the parameter table depends on this.

**Gate:** all three answered, in writing, with the numbers recorded.

### Phase 1 — Core program

`Config`, `Ilk`, `Vault`, and the `modify_vault` instruction with inline oracle reads. No liquidation yet. Write the four invariants first, then the code. LiteSVM tests from the start.

**Gate:** invariants hold under Trident fuzzing across the arithmetic paths.

### Phase 2 — Session engine and oracle binding

The Scope reader with every check: account pinning, layout guard, frozen flag, type assertion, feed-id pinning, suspension byte, dual staleness, basis bound. Then the regime state machine and the ratio ladder.

Test against a mainnet fork across real time: a normal session, an overnight, a weekend, a holiday, a half-day. Replay a real historical earnings gap — position vaults at `mat`, at `mat_close` and between, and confirm the `PRECLOSE` tightening liquidated exactly the right ones and touched no solvent vault.

**Gate:** the earnings-gap replay passes, and a simulated 4:1 split leaves every vault correctly valued.

### Phase 3 — Liquidation

The receivership bracket with full `sysvar::instructions` validation. Build the keeper alongside it — they are one piece of work, and a liquidation path nobody has driven end-to-end is not finished.

**Gate:** a zero-capital liquidation executes on a fork, routing through a real Jupiter quote, with `bonus ≤ 1 - ltv` holding. Then deliberately try to break the bracket: reorder instructions, insert a hostile program, CPI into `start_liquidation`, include an `AdvanceNonceAccount`. Each must fail.

### Phase 4 — Mainnet, your money only

Deploy with **one collateral (SPYx), a $25k ceiling, and no public frontend.** Open vaults with your own capital. Run the keeper. Let it sit through at least four full market weeks including a holiday.

What you are looking for: does the regime machine hold across every transition; does the keeper land during a gap; does anything drift when the oracle is stale for 65 hours; does Kamino's crank ever pause.

**Gate:** four clean weeks, and **at least one real liquidation completed at an expected price.** A protocol that has never liquidated anything has not been tested.

### Phase 5 — Open, slowly

Publish the frontend with the unaudited disclosure prominent. Raise the ceiling on observed behaviour, never on demand: $25k → $75k → $150k, minimum four weeks and one full liquidation cycle between steps. Add QQQx, then NVDAx, each through the eight-step checklist.

Then, before the ceiling goes past what you can personally absorb: fund an audit contest from the treasury, as in the previous section.

`peg_swap` comes after the first ceiling raise — it needs real stxUSD circulating to be useful. A token, if ever, comes last.

### What is deliberately not in the plan

No savings rate, no flash loans, no auto-line, no second chain, no single names below SPYx/QQQx/NVDAx liquidity, no collateral with a permanent delegate. Each is a real feature and each expands the unaudited surface for a benefit the protocol does not need.

---

## Risk register

Ranked by expected loss. The top four end the project; the rest damage it.

| # | Risk | Why it ranks here | Mitigation |
| --- | --- | --- | --- |
| 1 | **A bug in unaudited code** | All new code, no `dss` to fork, six Solana lending exploits from exactly this | Hard ceiling, rate limiter, formal verification of four invariants, own-money-first, contest before opening |
| 2 | **Collateral has a permanent delegate or freeze authority** | Issuer can empty or freeze your vault; liquidation fails while debt stands | Phase 0 gate. Reject the mint outright — this is not a risk to price, it is a disqualification |
| 3 | **Exit liquidity is smaller than the ceiling** | TSLAx routable depth about $25k against $2.06M nominal | Ceilings from weekend Jupiter quotes; SPYx/QQQx only at launch |
| 4 | **Regulatory action** | Outside the SEC's only safe harbour, which bans leverage against tokenized NMS stock outright and gives decentralized protocols no relief | Non-US structure, geofenced frontend, counsel on the token before it exists, or ship tokenless |
| 5 | **Kamino stops cranking the feed** | No SLA, no notice, and no other free xStocks price exists on Solana | Fail closed on staleness; code the pause deliberately; accept that the fallback is "halt", not "switch" |
| 6 | **Scope index repointed or frozen** | Admin-mutable with no binding in `OraclePrices` alone | Pin `price_info_accounts[i]` to the Chainlink feed id; assert type and frozen flag from `OracleMappings` |
| 7 | **Upgrade-authority compromise** | Drift lost about $285M this way, not to a code bug | Multisig plus mandatory timelock; `AdvanceNonceAccount` guard; two-step transfer; separate pause-only council |
| 8 | **Weekend gap exceeds `gap_max`** | The ladder's guarantee is only as good as the estimate behind it | Derive from 2+ years of real gaps; widen on single names; `matPanic` firing often means recalibrate `matClose` |
| 9 | **No keeper shows up during a gap** | Tiny market, competing for searcher attention | Run your own; self-liquidation at reduced bonus; size `mat` for nobody showing up |
| 10 | **Corporate action with no on-chain signal** | Cash merger and delisting are terminal and unflagged | Scope's suspension byte covers scheduled actions; `terminate_ilk` behind the timelock covers the rest |
| 11 | **Licence exposure on Scope** | BUSL-1.1, no production grant until Nov 2028 | Vendor your own structs from the byte layout; never a git dependency; one conversation with counsel |

### Four things worth being uncomfortable about

**The market may be too small to justify the build.** Tokenized stocks total about $3.01B, but DeFi deposits of them are around $111M across 15 apps and lending TVL is $60–75M. At 100% capture this is a sub-$100M protocol, and the sane launch ceiling is $400k. The thesis has to be that you are early, not that the market is there.

**NestUSD already shipped this.** June 2026, xStocks-endorsed, Pyth-based, $1–5M caps. Stocker's differentiators are real — zero cost, the derived session engine, the basis check, the bonus clamp — but "first" is not among them, and it is worth knowing what they got wrong before assuming you will do better.

**The `DARK` liquidation decision has no good answer.** Liquidating into a market with no bid gives collateral away; not liquidating lets insolvency compound. `matPanic` is a judgment call and it will be wrong in some specific episode. The `PRECLOSE` tightening exists so it rarely has to fire — if it fires often, the ladder is miscalibrated.

**The free oracle is a free ride.** Stocker's economics depend on a competitor paying to publish data. That is legitimate — it is public chain state, and Kamino's incentive to keep publishing is their own $3B of TVL, not goodwill toward you. But it is a dependency you do not control, cannot pay to secure, and will not be warned about. Build the halt path first, not last.

---

## Sources and open items

### Verify on-chain before building on them

No live RPC was reachable during this research, so everything below comes from source repositories, committed configs and published measurements rather than chain reads. These are the Phase 0 queries:

```bash
# 1. Are the Scope accounts what the configs claim?
solana account 3t4JZcueEzTbVP6kLxXrL3VpWx45jDer4eqysweBchNH --output json
solana account 3NJYftD5sjVfxSnUdZ1wVML8f3aC6mp1CXCL6L7TnU8C --output json
#   owner == HFn8GnPADiny6XqUoWE8uRPPxb29ikn4yTuPa9MF2fWJ
#   len   == 28_712 (OraclePrices) / 29_704 (OracleMappings)

# 2. Is SPYx entry 278 what it claims?
#   OraclePrices   [40 + 278*56 .. +56]      -> value / exp / slot / ts / generic
#                  generic[8] must be 0       (not suspended)
#   OracleMappings [16392 + 278]             -> & 0x80 == 0, & 0x7F == 37
#   OracleMappings [8 + 278*32 .. +32]       -> must equal the SPYx Chainlink feed id
#                  0x000ac6ba1b453a15c1fe9dcd82265ca47bcd04e7b3667de1623617c45cef2a77

# 3. THE decisive test — poll at 03:00 UTC Saturday.
#   If AllUpdates moves while Open freezes, the session engine works.

# 4. Enumerate the xStock mint extensions. A permanent delegate or
#    freeze authority here changes the project.
```

Also unverified and load-bearing: **routable depth at $50k and $100k** (published measurements stop at $10k, and the parameter table's extrapolation beyond that is the weakest number in this document); whether the deployed `OracleMappings` matches the committed configs; which Scope feed Kamino Lend actually reads; and whether Meteora DLMM's Token-2022 allowlist covers ScaledUiAmount at source level.

### Sources

**Solana program design.** [Kamino-Finance/klend](https://github.com/Kamino-Finance/klend) — reserve/obligation layout, `calculate_liquidation_bonus`, flash-loan instruction introspection, the Token-2022 extension allowlist in `utils/constraints.rs`. [mrgnlabs/marginfi-v2](https://github.com/mrgnlabs/marginfi-v2) — the receivership pattern in `liquidate_start.rs` / `liquidate_end.rs`, which is the model for Stocker's liquidation bracket. [solendprotocol/solana-program-library](https://github.com/solendprotocol/solana-program-library) — the `RateLimiter`. [solana-program/token-2022](https://github.com/solana-program/token-2022) — extension semantics.

**Oracle.** [Kamino-Finance/scope](https://github.com/Kamino-Finance/scope) — `oracles/chainlink.rs` for the multiplier application and suspension blackout, `oracles/{capped_floored,most_recent_of,twap}.rs` for the hybrid bounding patterns, and `configs/mainnet/` for the live entry indices. [Pyth Solana integration](https://docs.pyth.network/price-feeds/core/use-real-time-data/pull-integration/solana) · [Pyth Core upgrade](https://www.pyth.network/blog/the-pyth-core-upgrade) and [preparing guide](https://docs.pyth.network/price-feeds/core/upgrade/preparing) — the API-key requirement. [Extended-hours equity data moves to Pyth Pro](https://www.pyth.network/blog/extended-hours-us-equity-data-moves-to-pyth-pro) — the $5,000/month figure. [Chainlink Data Streams on Solana](https://docs.chain.link/data-streams/tutorials/solana-onchain-report-verification) — the allowlist requirement.

**AMM oracles, evaluated and not used.** [raydium-io/raydium-clmm](https://github.com/raydium-io/raydium-clmm) `states/oracle.rs` · [MeteoraAg/dlmm-sdk](https://github.com/MeteoraAg/dlmm-sdk) · [orca-so/whirlpools](https://github.com/orca-so/whirlpools) — confirming Orca has no price oracle. [Uniswap v4 truncated oracle](https://blog.uniswap.org/uniswap-v4-truncated-oracle-hook) for the clamping pattern.

**MakerDAO, for the mechanism design.** [makerdao/dss](https://github.com/makerdao/dss) · [MIP45 — Liquidations 2.0](https://github.com/makerdao/mips/blob/master/MIP45/mip45.md) · [spells-mainnet](https://github.com/makerdao/spells-mainnet), whose `archive/*/test/config.sol` files are the authoritative record of real parameter values · [Whiterabbit's Black Thursday post-mortem](https://medium.com/@whiterabbit_hq/black-thursday-for-makerdao-8-32-million-was-liquidated-for-0-dai-36b83cac56b6) · [Decrypt on the compensation vote](https://decrypt.co/42992/maker-votes-not-compensate-black-thursday-victims) · [StableSims, arXiv:2201.03519](https://arxiv.org/abs/2201.03519) on keeper incentive calibration.

**Exploits and their root causes.** [Loopscale post-mortem](https://blog.loopscale.com/posts/postmortem) — arbitrary CPI · [Chainalysis on the Drift compromise](https://www.chainalysis.com/blog/lessons-from-the-drift-hack/) — governance · [CoinDesk on Mango](https://www.coindesk.com/markets/2022/10/12/how-market-manipulation-led-to-a-100m-exploit-on-solana-defi-exchange-mango) — thin-market oracle manipulation · [the Edel Finance GOOGLx exploit](https://cryptodaily.co.uk/2026/07/tokenized-google-7700-defi-synthetic-equity) — correct oracle, corrupted wrapper rate.

**Tokenized equity.** [xStocks developer docs](https://docs.xstocks.fi/developers) and [multipliers](https://docs.xstocks.fi/developers/multipliers) · [Scaled UI Amount](https://solana.com/docs/tokens/extensions/scaled-ui-amount) · [NestUSD launch](https://solanacompass.com/news/xstocks-officially-endorses-nestusd-the-first-defi-borrowing-protocol-for-tokenized-equities-on-solana) · [Pine Analytics on Solana tokenized equities](https://pineanalytics.substack.com/p/tokenized-equities-on-solana) · [OnChain Times on Kamino's price bands and LTVs](https://www.onchaintimes.com/stocks-arriving-on-chain/) · [Adnan-Husayn/haircut](https://github.com/Adnan-Husayn/haircut) — the round-trip slippage measurements.

**Costs and tooling.** [Solana reduced rent, SIMD-0437](https://solana.com/upgrades/reduced-rent) · [Anchor 1.0 release notes](https://www.anchor-lang.com/docs/updates/release-notes/1-0-0) · [Code4rena's 0% platform fee](https://www.zellic.io/blog/code4rena-free-contests/) · [Sherlock on audit cost](https://sherlock.xyz/post/smart-contract-audit-cost).

**Regulatory.** [SEC press release 2026-90 — the Innovation Exemption](https://www.sec.gov/newsroom/press-releases/2026-90-sec-issues-innovation-exemption-facilitate-trading-tokenized-nms-stock-request-comment) · [Sullivan & Cromwell's analysis](https://www.sullcrom.com/insights/memo/2026/September/SEC-Issues-Innovation-Exemption-for-Tokenized-Securities) · [Akin on the Terraform decision](https://www.akingump.com/en/insights/alerts/are-crypto-tokens-securities-terraform-court-says-yes-in-extensive-decision).

*This document is engineering analysis, not legal advice. The securities questions it raises are real and unresolved — get counsel before launch.*
