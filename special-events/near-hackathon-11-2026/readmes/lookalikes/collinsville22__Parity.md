<p align="center">
  <img src="docs/assets/hero-banner.svg" alt="PARITY — Options Instead of Debt" width="100%" />
</p>

<p align="center">
  <a href="https://parity-protocol.vercel.app"><strong>Launch Live App</strong></a>
  &nbsp;·&nbsp;
  <a href="https://youtu.be/KQKdHz4cgfk?si=BK924UuHjTgerN9Z"><strong>Watch 4:42 Live Mainnet Demo</strong></a>
  &nbsp;·&nbsp;
  <a href="https://nearblocks.io/address/parity-core.near"><strong>NEAR Mainnet Contract (<code>parity-core.near</code>)</strong></a>
  &nbsp;·&nbsp;
  <a href="https://parity-protocol.vercel.app/api/tdx/attestation"><strong>Live TDX Hardware Proof</strong></a>
</p>

---

## Watch the 4:42 Live NEAR Mainnet Demo

[![Watch the PARITY 4:42 Live Mainnet Demo](docs/assets/demo-video-thumbnail.png)](https://youtu.be/KQKdHz4cgfk?si=BK924UuHjTgerN9Z)

Jump straight to any live proof in the film:

| Timestamp | Chapter | What You Will See Live on NEAR Mainnet |
| :--- | :--- | :--- |
| [**`0:00`**](https://youtu.be/KQKdHz4cgfk?t=0s) | **The 3 AM Wick & `Never ($0)` Reveal** | Real `$3.21B` flash-wick cascade vs. scrubbing PARITY's `$63,000` floor down to `$42,000` with **`Liquidation price: Never ($0)`** |
| [**`0:24`**](https://youtu.be/KQKdHz4cgfk?t=24s) | **Options Instead of Debt (`P + N = 1 Coin`)** | Vitalik Buterin's complementary payoff split and how `parity-core.near` operates with **`0` runtime oracle calls** |
| [**`0:46`**](https://youtu.be/KQKdHz4cgfk?t=46s) | **Gaussian `pm-AMM` & `0.12ms` Floor Drag** | Paradigm's time-aware curve in integer Rust + client `BigInt`, off-pool **`$64,500`** routing, and snapping to **`$63,000`** |
| [**`1:38`**](https://youtu.be/KQKdHz4cgfk?t=98s) | **Live Mainnet `Borrow` → Arbitrum USDC** | Multi-wallet connect (`EVM`, `NEAR`, `Solana`, `Passkey`), `~12s` Arbitrum cash quote, and live Mainnet settlement |
| [**`2:12`**](https://youtu.be/KQKdHz4cgfk?t=132s) | **`Multiply` Upside & Auto-Rolling `Earn`** | Liquidation-free leveraged upside plus fixed option-discount yield in auto-rolling `zpBTC` vaults |
| [**`2:42`**](https://youtu.be/KQKdHz4cgfk?t=162s) | **39-Chain `1Click` QR Rails & Shared Pools** | Native cross-chain deposits across `231` tokens, supplying pool liquidity, and pro-rata Mainnet LP withdrawal |
| [**`3:14`**](https://youtu.be/KQKdHz4cgfk?t=194s) | **`Close Early` & `$0` Cashless Exercise** | Unwinding `50%` back to BTC anytime, plus settling an expired in-the-money loan with **`$0.00` upfront USDC** |
| [**`3:48`**](https://youtu.be/KQKdHz4cgfk?t=228s) | **On-Chain Solvency & Phala Intel TDX** | Auditing `nearblocks.io` receipts, `100%` reserve backing, and Phala Cloud hardware `MRTD` / `RTMR3` quotes |

---

## Why Crypto Loans Break at 3 AM

Everyone in crypto has seen this play out.

You believe Bitcoin is heading higher, so you lock `1 BTC` into a standard lending market or perp exchange to unlock cash. At 3:14 AM while you are asleep, thin orderbooks give way and BTC drops `18%` on a four-minute wick. Continuous price oracles fire, keeper bots force-sell your BTC at the exact bottom and charge a liquidation penalty, and twenty minutes later Bitcoin bounces right back where it started — without your coin.

You were right about where Bitcoin was going. **Hair-trigger debt and runtime price oracles wiped you out anyway.**

<p align="center">
  <img src="docs/assets/liquidation-vs-parity.svg" alt="Standard Crypto Loan vs PARITY Options Instead of Debt" width="100%" />
</p>

---

## The Core Idea: Options Instead of Debt

What if your loan had **no liquidation price at all**?

Instead of issuing variable-rate debt policed by continuous price feeds, **PARITY** splits `1` physical coin into two complementary option claims that always add back up to **`1.00000000` coin** locked inside `parity-core.near`:

- **`P` (Protected Floor):** Worth `min(Spot, Floor)` at expiry — the downside-protected slice sold to unlock cash today or held for fixed yield.
- **`N` (Upside Claim):** Worth `max(0, Spot - Floor)` at expiry — the pure upside above your floor, which you keep.

### Concrete Example: Borrowing Against `1 BTC`

Suppose Bitcoin is trading at **`$65,500`**. You lock **`1 BTC`** on PARITY at the **`$63,000` 30-day floor**:

- **Today:** PARITY splits your `1 BTC`, sells only the `$63,000` floor slice (`P`) for instant **`USDC`** (delivered straight to **Arbitrum, Base, Solana, Ethereum, or NEAR**), and leaves the full `1 BTC` upside above `$63,000` (`N`) in your wallet.
- **Mid-Term Volatility (`Day 12`):** Suppose BTC flash-crashes `39%` to **`$40,000`** overnight. **Nothing happens.** There is no health factor, no margin call, no keeper bot, and zero runtime price oracle inside `parity-core.near`. Your liquidation price is **`Never ($0)`**.
- **At Expiry (`Day 30`), only the final market price matters:**
  1. **BTC finishes above `$63,000` (say `$72,000`):** Repay `$63,000 USDC` to unlock your full `1 BTC`, **or** click **Cashless Exercise** with **`$0.00` upfront cash in your wallet** — PARITY settles the `$63,000` floor internally from your position's upside and sends the **`$9,000` net gain** straight to you.
  2. **BTC finishes below `$63,000` (say `$52,000`):** Walk away cleanly. You keep every dollar of `USDC` you borrowed on Day 1, with zero bad debt, zero clawbacks, and zero penalty fees.

> **Changed your mind before Day 30?** You are never locked in. Click **Close Early** at any time to unwind `25%`, `50%`, or `100%` of your position back to physical collateral in one NEAR Mainnet transaction.

<details>
<summary><strong>Walk through a real 1 BTC loan under 3 market scenarios</strong></summary>

<br />

Assume you start with **`1.00 BTC`** at **`$65,500` spot** and open a 30-day zero-liquidation loan at the **`$63,000` floor** (receiving **`~$56,400 USDC`** upfront after option time-value, while keeping **`1.00 N`** upside above `$63,000`):

| Market Scenario | Traditional `85% LTV` Debt Loan | PARITY `$63,000` Fixed-Floor Loan |
| :--- | :--- | :--- |
| **Scenario A: 3 AM Wick to `$40,000`, Rebounds to `$72,000` by Day 30** | **Liquidated on the wick** below `~$57,600`. Keeper sells your BTC at the bottom + `5–10%` penalty. You miss the entire rebound to `$72,000`. | **Untouched during the `$40,000` wick.** On Day 30 at `$72,000`, click **Cashless Exercise** with `$0` upfront cash: collect **`+$9,000`** net upside on top of the **`~$56,400 USDC`** you already pocketed (`~$65,400` total value + full rally participation). |
| **Scenario B: Calm Rally Straight to `$78,000` by Day 30** | Pay variable borrow APR; must source full `$55,675+ USDC` principal + interest from outside wallet to unlock `1 BTC`. | Repay `$63,000` to reclaim `1.00 BTC` (`$78,000`), **or** click **Cashless Exercise** with **`$0.00` wallet USDC** and receive **`$15,000` net upside** automatically. |
| **Scenario C: Bear Drop to `$52,000` at Day 30** | Liquidated on the way down with penalty fees; collateral forcibly auctioned. | **Walk away cleanly.** Keep 100% of the `USDC` you borrowed on Day 1. No liquidation fee, no deficit, and `P` holders receive `1.00 BTC` physical backing (`100%` solvent). |

*What if you forget to check your wallet when an in-the-money position expires?* After the direct exercise window (`Phase 1`), PARITY opens a competitive **Phase-2 Solver Surplus Auction**: solvers pay the full `$63,000` strike in USDC (making `P` holders whole) and compete to rebate the intrinsic profit in physical BTC straight back to passive `N` holders (`claim_passive_n_surplus`).

</details>

---

## Three Ways to Use One Shared Pool

Because every position on PARITY is built from the exact same `P` (floor) and `N` (upside) tokens, **Borrowers**, **Multipliers**, and **Fixed-Yield Earners** all trade against **one shared pool per strike** instead of thin, disconnected orderbooks.

<p align="center">
  <img src="docs/assets/three-ways-to-use.svg" alt="Three Ways to Use PARITY: Borrow, Multiply, and Earn in One Shared Pool" width="100%" />
</p>

| Mode | Who It Is For | How It Works in Plain English | Liquidation Risk |
| :--- | :--- | :--- | :--- |
| **1. Borrow** | Holders who want instant cash (`USDC`) without giving up upside or risking a 3 AM wick | Lock `BTC`, `ETH`, `SOL`, or `ZEC`. Sell the floor (`P`) for spendable `USDC` on Arbitrum, Base, Solana, Ethereum, or NEAR; keep `1:1` upside (`N`) above your chosen strike. | **`Never ($0)`** |
| **2. Multiply** | Traders who want `5×–15×` spot upside without perp funding bleed or margin calls | Swap collateral straight into pure upside (`N`) — or toggle **Roll automatically** (`zN` vault). Even if spot drops `50%` mid-week, your position stays alive until expiry. | **`Never ($0)`** |
| **3. Earn** | Savers & LPs seeking fixed option-discount yield or swap fees | Deposit **`USDC`** or native collateral into protected floors (`P` / auto-rolling `zpBTC`) to earn fixed discount yield to strike par, or supply liquidity to open shared `pm-AMM` pools from `$10`. | **100% Backed** |

---

## Live Mainnet Product Tour

Every screen below is captured directly from PARITY running against **NEAR Mainnet (`parity-core.near` + `intents.near`)** and our **Phala Cloud Intel TDX Enclave (`parity-solver.near`)**:

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-borrow-arbitrum.png" alt="Zero-Liquidation Borrow to Arbitrum USDC" width="100%" />
      <p><strong>1. Zero-Liquidation Borrow &amp; Cross-Chain Cash</strong><br />Drag your protection floor directly on the horizon (`0.12ms` local `BigInt` math), route `USDC` to Arbitrum in `~12s`, and settle in one signature.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-multiply-earn.png" alt="Multiply Upside and Auto-Rolling Earn Vaults" width="100%" />
      <p><strong>2. Convex Multiply &amp; Auto-Rolling Earn (<code>zpBTC</code>)</strong><br />Capture multi-x upside with zero funding bleed, or lock fixed option-discount yield from `USDC` or `BTC` with automatic epoch rollovers.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-oneclick-deposit.png" alt="39-Chain NEAR 1Click QR Deposits and Shared Pools" width="100%" />
      <p><strong>3. 39-Chain <code>1Click</code> QR Deposits &amp; Shared Pools</strong><br />Fund from `231` tokens across `39` chains via live QR deposit rails, and supply or withdraw shared `pm-AMM` pool liquidity anytime.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-cashless-exercise.png" alt="Close Early and $0 Upfront Cashless Exercise" width="100%" />
      <p><strong>4. Close Early &amp; <code>$0.00</code> Cashless Exercise</strong><br />Unwind `50%` back to BTC mid-epoch, or net in-the-money profit at expiry with `$0.00` upfront `USDC` in your wallet.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-tdx-solvency-proof.png" alt="On-Chain Solvency and Phala Intel TDX Hardware Attestation" width="100%" />
      <p><strong>5. On-Chain Solvency &amp; Phala Intel TDX Proof</strong><br />Inspect live `100%` reserve backing, `0` contract oracle calls, NearBlocks transaction receipts, and hardware `MRTD` / `RTMR3` quotes inside the app.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/screen-light-and-mobile.png" alt="Archival Daylight Mode and Zero-Overflow Mobile UI" width="100%" />
      <p><strong>6. Daylight Paper Mode &amp; Mobile Precision</strong><br />Switch between dark titanium and warm cotton-paper light themes (`⌘\`), command palette (`⌘K`), and responsive mobile layouts in a `196 KiB` bundle.</p>
    </td>
  </tr>
</table>

---

## Where the Research Comes From

PARITY turns three peer-reviewed ideas in market design into a fast, practical everyday interface:

### 1. Vitalik Buterin's *"Options Instead of Debt"* Insight
In June 2026 on EthResearch (*"Building index-tracking assets on top of options instead of debt"*), Vitalik Buterin pointed out why DeFi lending breaks during flash crashes: debt contracts promise a fixed payout backed by volatile collateral, forcing continuous price oracles to liquidate users mid-wick. Replacing debt with **complementary fixed-term payoffs** (`P = min(S_T, K)` and `N = max(0, S_T - K)`) guarantees `P + N = 1 Coin` at every price from `$0` to `$1,000,000`. PARITY pushes that design all the way to **`0` runtime oracle calls** inside `parity-core.near` by settling matured claims physically through incentives rather than oracle feeds.

### 2. Put-Call Parity (`C - P = S - K`) in One Unified Pool
Put-Call Parity says that holding `1 BTC` with a `$63,000` downside floor is economically identical to holding discounted `$63,000` cash today plus a `$63,000` call option (`N`). On most platforms, borrowers, option buyers, and structured-yield depositors sit in isolated silos with thin liquidity. On PARITY, a **Borrower** selling `P` for cash is naturally matched against an **Earn** depositor buying `P` for fixed yield, or a **Multiplier** swapping `P` into `N` — concentrating every dollar of depth into a single shared pool.

### 3. Paradigm's Gaussian `pm-AMM` (`LVR = σ² · L · φ(z)`) & Off-Pool Strike Routing
Standard constant-product (`xy = k`) AMMs lose money to arbitrageurs as expiry approaches because binary/capped payoffs become far more sensitive to small price moves near maturity. PARITY implements **Moallemi & Robinson's (Paradigm) Dynamic Gaussian `pm-AMM`** in pure integer `U256` WAD (`10^18`) Rust (`contracts/parity-core/src/pm_amm.rs`), paired with an exact `0`-wei TypeScript `BigInt` mirror (`packages/parity-intents-sdk/src/pmAmmClient.ts`) in the browser:

- **Time-Aware Liquidity Decay:** Effective liquidity scales with remaining time $L_t = L_0 \sqrt{(T - t)/(T - t_0)}$, keeping loss-versus-rebalancing uniform per unit of variance while auto-merging decayed `min(P, N)` pairs back into risk-free collateral for LPs.
- **Instant `<0.15ms` Client Physics & Custom Off-Pool Strikes:** Dragging the protection floor handle solves the exact contract curve locally in `~0.12ms` (`0` mid-drag network calls). If you drag your floor between active pools — say to **`$64,500`** — PARITY routes directly through attested solver quotes or lets you seed and open a new `$64,500` shared pool from `$20`.

<details>
<summary><strong>Under the hood: Put-Call Parity &amp; Gaussian pm-AMM math</strong></summary>

<br />

#### Exact Physical Conservation (`P + N ≡ 1 Collateral`)
For any collateral asset $C \in \{\text{BTC}, \text{ETH}, \text{SOL}, \text{ZEC}\}$ with strike floor $K$ and terminal spot $S_T$:

$$\frac{\min(S_T, K)}{S_T} + \frac{\max(0, S_T - K)}{S_T} = \min\!\left(1, \frac{K}{S_T}\right) + \max\!\left(0, 1 - \frac{K}{S_T}\right) \equiv 1.000000000000000000\text{ Collateral}$$

Every split locks `1` physical unit of collateral inside `parity-core.near` (`locked_collateral_wad`), rounding inflows **up** and outflows **down** (`math_wad.rs`), verified across **1,000,000 randomized property-based test cases** (`proptest_solvency.rs`) with `0` wei insolvency.

#### Gaussian Score Invariant & Complementary Marginal Pricing
With active liquidity $L_t = L_0 \sqrt{(T - t)/(T - t_0)}$ and probit skew $z = (R_P - R_N)/L_t$, `pm_amm.rs` enforces the Gaussian invariant in pure integer WAD math (zero floating-point instructions in WASM):

$$(R_N - R_P)\,\Phi(z) + L_t\,\phi(z) - R_N = 0$$

Marginal prices satisfy exact complementarity at every state:

$$p_N(z) = \Phi(z), \qquad p_P(z) = \Phi(-z) = 1 - \Phi(z) \implies p_P(z) + p_N(z) \equiv 10^{18}\text{ WAD}$$

Single-transaction zaps (`zap_zero_liq_loan`, `zap_to_n`, `zap_to_p`) converge in $\le 14$ iterations via a monotone **Illinois–Newton hybrid root solver** (`solve_g_n_le`) in `< 18 TGas`.

</details>

---

## Security & Trust Boundaries: *The Enclave Quotes Prices. The Smart Contract Holds Your Funds.*

<p align="center">
  <img src="docs/assets/solvency-architecture.svg" alt="PARITY Solvency and Hardware Attestation Architecture" width="100%" />
</p>

PARITY separates fast off-chain quoting from on-chain asset custody so you never have to trust an operator with your principal:

1. **100% On-Chain Reserve Vault (`parity-core.near`):** Holds physical collateral and enforces `P + N = 1` conservation in immutable Rust. `has_admin_key` is `false`, `has_pause_switch` is `false`, and `total_oracle_calls_ever` is `0`. No operator or enclave can withdraw user collateral.
2. **Multi-Curve Intent Clearing & 39-Chain Rails (`intents.near` + NEAR `1Click`):** Users sign standard `MultiPayload` intents natively with **EVM (`ERC-191`)**, **NEAR / Solana (`NEP-413` / `Ed25519`)**, or **Hardware Passkeys (`WebAuthn P-256`)**. `intents.near` verifies every signature and settles `token_diff` swaps atomically; NEAR `1Click` handles cross-chain deposits and `USDC` payouts across `39` networks and `231` tokens.
3. **Hardware-Attested Quote & Rollover Engine (`Phala Cloud Intel TDX`):** `services/parity-shade-agent` runs inside an Intel TDX Confidential VM (`dstack-pha1-prod5.phala.network`) as `parity-solver.near`. Its hardware `MRTD` and `RTMR3` SHA-384 measurements are registered on `parity-core.near`, with `report_data[0..32] == sha256("parity-solver.near")` binding the enclave identity on-chain and `[0.65×, 1.15×]` TWAP strike bounds guarding autonomous `zP`/`zN` epoch rollovers.

---

## Live NEAR Mainnet & Phala Cloud Intel TDX Registry

Full machine-readable deployment metadata is checked into [`deployments/mainnet.json`](./deployments/mainnet.json).

### Core Production Infrastructure

| Component | Network / Host | Identifier / Endpoint | On-Chain / Public Proof |
| :--- | :--- | :--- | :--- |
| **Web Application** | Vercel Edge | [`https://parity-protocol.vercel.app`](https://parity-protocol.vercel.app) | Public zero-gate SPA + `/api/*` TDX proxy |
| **Core Vault & `pm-AMM`** | **NEAR Mainnet** | [`parity-core.near`](https://nearblocks.io/address/parity-core.near) | [Deploy Tx `8Uufr5HW...`](https://nearblocks.io/txns/8Uufr5HWvBVsUBDy2v4Zd6camFBQ8djML9jWzWA6B8At) · [Init Tx `4jJHiawp...`](https://nearblocks.io/txns/4jJHiawpog4fAQpfV7RZRdMznzA9FvCLQmMffKbxRYYr) |
| **Canonical Intents Verifier** | **NEAR Mainnet** | [`intents.near`](https://nearblocks.io/address/intents.near) | Multi-curve `execute_intents` & `simulate_intents` (`salt: 252812b3`) |
| **Attested Solver & Operator** | **NEAR Mainnet** | [`parity-solver.near`](https://nearblocks.io/address/parity-solver.near) | Enclave pubkey `ed25519:4c3MMkxNxWEyyUetbTTpoTPoqQ9SwDJKTtJmR4mP37Qs` |
| **Intel TDX Quote Verifier** | **NEAR Mainnet** | [`tee-verifier-2026-11-11.near`](https://nearblocks.io/address/tee-verifier-2026-11-11.near) | On-chain TD10 quote & `UpToDate` TCB verification |
| **Chain Signatures MPC** | **NEAR Mainnet** | [`v1.signer`](https://nearblocks.io/address/v1.signer) | `v3.18.0` (`secp256k1` domain `0`, `ed25519` domain `1`) |
| **Spot Reference Feed (UI/Solver)** | **NEAR Mainnet** | [`aggregate-oracle.near`](https://nearblocks.io/address/aggregate-oracle.near) | UI & solver reference only (`0` reads inside `parity-core.near`) |
| **Phala Cloud Intel TDX CVM** | Phala `dstack-pha1-prod5` | [`CVM 3525dbe7-dced-4a0f-8238-dc08590fddb8`](https://cloud.phala.com/dashboard/cvms/3525dbe7-dced-4a0f-8238-dc08590fddb8) | [Live JSON Attestation (`/api/tdx/attestation`)](https://parity-protocol.vercel.app/api/tdx/attestation) |

### All 8 Live NEAR Mainnet Shared Pools (`parity-core.near`)

| Asset | Tenor | Protection Floor (Strike) | Series ID | Mainnet Seed Transaction |
| :--- | :---: | :---: | :--- | :--- |
| **BTC** (`nep141:btc.omft.near`) | `30d` | **`$63,000`** | `btc-63000-30d-1794635793` | [`GTDEFFZSkoNmSEiaNCWGQMvUgrXL6kstiLDoT95uZ9Lo`](https://nearblocks.io/txns/GTDEFFZSkoNmSEiaNCWGQMvUgrXL6kstiLDoT95uZ9Lo) |
| **BTC** (`nep141:btc.omft.near`) | `7d` | **`$65,000`** | `btc-65000-7d-1794635793` | [`Gye9jzdU2T1wp3JzWsDKgRgukyqafytasESenAUXF8CZ`](https://nearblocks.io/txns/Gye9jzdU2T1wp3JzWsDKgRgukyqafytasESenAUXF8CZ) |
| **ETH** (`nep141:eth.omft.near`) | `30d` | **`$1,775`** | `eth-1775-30d-1794635793` | [`HGgFGubtmndYB4o9zRbLEHYNyqgfiX7XVhpUKj6CEYTG`](https://nearblocks.io/txns/HGgFGubtmndYB4o9zRbLEHYNyqgfiX7XVhpUKj6CEYTG) |
| **ETH** (`nep141:eth.omft.near`) | `7d` | **`$1,850`** | `eth-1850-7d-1794635793` | [`6HnfWN7jdSofkQDEXMubkfe1FEGNNKV5Ct3cYerzu127`](https://nearblocks.io/txns/6HnfWN7jdSofkQDEXMubkfe1FEGNNKV5Ct3cYerzu127) |
| **SOL** (`nep141:sol.omft.near`) | `30d` | **`$71`** | `sol-71-30d-1794635793` | [`8TjhTcRuRGGmTKSAxaYioke2oxS2i5A4kWavAm8qTmBt`](https://nearblocks.io/txns/8TjhTcRuRGGmTKSAxaYioke2oxS2i5A4kWavAm8qTmBt) |
| **SOL** (`nep141:sol.omft.near`) | `7d` | **`$73`** | `sol-73-7d-1794635793` | [`HApWzh1PnumJz2aZyihbJpk6VCeRaWWa723j1C5J3QRn`](https://nearblocks.io/txns/HApWzh1PnumJz2aZyihbJpk6VCeRaWWa723j1C5J3QRn) |
| **ZEC** (`nep141:zec.omft.near`) | `30d` | **`$860`** | `zec-860-30d-1794635793` | [`BChAFCT1cAW5aK4kn9the9ECv1waVrFac1z86DgEJLtq`](https://nearblocks.io/txns/BChAFCT1cAW5aK4kn9the9ECv1waVrFac1z86DgEJLtq) |
| **ZEC** (`nep141:zec.omft.near`) | `7d` | **`$885`** | `zec-885-7d-1794635793` | [`5xCN6ePmFPbyNvD2gTvLmdJ4CPh7DvYxtcffkiv6jLtT`](https://nearblocks.io/txns/5xCN6ePmFPbyNvD2gTvLmdJ4CPh7DvYxtcffkiv6jLtT) |

### Phala Cloud Intel TDX Hardware Measurements

| Field | Verified Value |
| :--- | :--- |
| **`parity-core.near` WASM SHA-256** | `1ab3e7fa0435315e0c9c7484fcb3b180c1ee1ae054979b276345df70131d37ac` |
| **TDX `mrtd_hex` (SHA-384)** | `7fe60787222bd394cb516abca2435f22f035ab2cc9c0a4b4b3b148e46297f3d931a237b72f359052c6e657d8c1409173` |
| **TDX `rtmr3_hex` (SHA-384)** | `1d0ebbd3b8aad607f46b6af97c03e4e7772c0e1943bfad73d5f4812ed2fd9a052b5d3baf913605137ba68cf0f0501971` |
| **Compose Hash (`SHA-256`)** | `753c2e66d4f3ba123d5a843e15e78fe2ece0b563de5d64323e3647b14164a7a6` |
| **TD10 Quote Digest (`SHA-256`)** | `a7995999b34c4e8c4a20b3308fcd2a4fa25fe82dd57b31e416d7ca3b04b71928` |
| **On-Chain Measurement Approval** | [`7Bu4D1yZ3nF8mJ918qTBLtcaMBGH8dzZpVBPjG6eFLVY`](https://nearblocks.io/txns/7Bu4D1yZ3nF8mJ918qTBLtcaMBGH8dzZpVBPjG6eFLVY) |
| **On-Chain Agent Attestation** | [`D1NTMVt1ga8PTLhVLPTGzPxCp24GmtnPnNjuS9hVzZ4r`](https://nearblocks.io/txns/D1NTMVt1ga8PTLhVLPTGzPxCp24GmtnPnNjuS9hVzZ4r) |

<details>
<summary><strong>Verify on-chain solvency &amp; Phala Intel TDX quotes in 30 seconds with curl</strong></summary>

<br />

Run these three read-only commands from any terminal — no API keys or wallets needed:

```bash
# 1. Query parity-core.near directly on NEAR Mainnet RPC:
#    Confirms all_series_solvent: true, total_oracle_calls_ever: 0, has_admin_key: false
curl -s https://free.rpc.fastnear.com \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": "parity-invariants",
    "method": "query",
    "params": {
      "request_type": "call_function",
      "finality": "final",
      "account_id": "parity-core.near",
      "method_name": "get_protocol_invariants",
      "args_base64": "e30="
    }
  }' | jq -r '.result.result | map(chr) | add | fromjson'

# 2. Inspect live Phala Cloud Intel TDX hardware quote & on-chain RTMR3 match:
curl -s https://parity-protocol.vercel.app/api/tdx/attestation | jq '{
  mode,
  hardware_tee_active,
  solver_account_id,
  mrtd,
  rtmr3,
  onchain_attested_agents: .attested_agents
}'

# 3. Request a live competing solver + Gaussian pm-AMM quote on the BTC $63,000 30d pool:
curl -s -X POST https://parity-protocol.vercel.app/api/quote \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "UNLOCK_CASH_N",
    "series_id": "btc-63000-30d-1794635793",
    "input_token_id": "nep141:btc.omft.near",
    "input_amount_raw": "10000000",
    "destination_chain": "arb",
    "auto_roll": false
  }' | jq '{series_id, mode, headline}'
```

</details>

---

## Monorepo Architecture

```text
parity-protocol/
├── apps/
│   └── web/                             # React 19 + Base UI + Motion web interface (:5173)
│       ├── src/components/              # TopBar, PayoffHorizon, ExecutionSheet, AccountDrawer, ProofDrawer
│       ├── src/lib/                     # Client BigInt physics, multi-curve signers, intent builders, QR SVG
│       └── src/styles/                  # tokens.css & atelier.css (Dark Titanium & Cotton Paper Light)
├── contracts/
│   ├── parity-core/                     # Immutable NEAR Mainnet vault, Gaussian pm-AMM, 2-phase settlement & TDX guard
│   │   └── src/
│   │       ├── lib.rs                   # Core entrypoints, physical settlement, zP/zN vaults & views
│   │       ├── pm_amm.rs                # Dynamic Gaussian pm-AMM + Illinois-Newton root solver
│   │       ├── math_wad.rs              # Pure integer U256 WAD Gaussian PDF/CDF/InvCDF (zero floats)
│   │       ├── tee_guard.rs             # Intel TDX SHA-384 MRTD/RTMR3 & REPORTDATA account binding
│   │       ├── nep245.rs                # Multi-token event & balance accounting
│   │       ├── auth_and_nep245.rs       # Gasless on_auth intent router & ledger hooks
│   │       ├── lp_and_views.rs          # Canonical asset registry, LP views & vault state
│   │       ├── rollback_and_lp_ops.rs   # Atomic callback safety & permissionless LP operations
│   │       └── proptest_solvency.rs     # 1,000,000-case randomized solvency & conservation suite
│   └── intents-clearing/                # Spec-exact MultiPayload (ERC-191/NEP-413/WebAuthn P-256) clearinghouse
│       └── src/lib.rs
├── packages/
│   └── parity-intents-sdk/              # TypeScript SDK: <0.15ms BigInt pmAmmClient, MultiPayload signers & 1Click
│       ├── src/                         # pmAmmClient.ts, signers.ts, intents.ts, oneclick.ts, oracle.ts, rpc.ts
│       └── test/                        # 0-wei Rust/TS equivalence & live RPC verification tests
├── services/
│   └── parity-shade-agent/              # Bun + @phala/dstack-sdk Intel TDX solver & API server (:4200)
│       ├── docker-compose.tdx.yml       # Phala Cloud Confidential VM deployment manifest
│       └── src/                         # server.ts, quoteEngine.ts, agentLoop.ts, tdx.ts, oneclickService.ts
├── deployments/
│   ├── mainnet.json                     # Live NEAR Mainnet contract IDs, 8 pool seeds & Phala TDX proofs
│   └── testnet.json                     # Optional NEAR Testnet sandbox manifest for offline/CI test suites
├── docs/
│   ├── assets/                          # Hero banner, architecture SVGs, video card & live Mainnet screenshots
│   ├── how-it-works.md                  # Everyday walkthrough of Borrow, Multiply, Earn & Cashless Exercise
│   └── architecture-and-security.md     # Deep dive into contract invariants, Intents clearing & TDX bounds
├── scripts/                             # Deployment & end-to-end verification scripts
├── PROTOCOL_ABI_SPEC.md                 # Full contract, WAD math & HTTP/SSE API specification
├── Dockerfile                           # Reproducible container build for parity-shade-agent
└── vercel.json                          # Production SPA & Phala Cloud TDX Edge routing config
```

---

## Quickstart: Run, Build & Test Locally

### Prerequisites
- [**Bun**](https://bun.sh) `1.2+`
- [**Rust**](https://rustup.rs) `1.86+` with `rustup target add wasm32-unknown-unknown` (for smart contract builds/tests)

### 1. Install Dependencies & Launch the App
```bash
# Install workspace packages
bun install

# Option A: Point the local frontend directly at the live Mainnet Phala TDX backend
VITE_SOLVER_ORIGIN=https://parity-protocol.vercel.app bun run --cwd apps/web dev

# Option B: Run both the local Shade Agent (:4200) and Web App (:5173)
PARITY_NETWORK=mainnet bun run --cwd services/parity-shade-agent start
bun run --cwd apps/web dev
```
Then open **`http://localhost:5173`** in your browser.

### 2. Build & Run Verification Suites
```bash
# Typecheck & build the production web bundle (< 200 KiB gzipped)
cd apps/web && bun run build

# Run TypeScript SDK & 0-wei BigInt pm-AMM equivalence tests
cd packages/parity-intents-sdk && bun test

# Run Shade Agent quote engine & Mainnet hardening tests
cd services/parity-shade-agent && bun test

# Run Rust contract unit tests & randomized solvency property tests
cargo test --workspace --release
```

---

## Further Documentation

- [**How PARITY Works (`docs/how-it-works.md`)**](./docs/how-it-works.md) — Step-by-step examples of fixed-floor loans, Cashless Exercise, Phase-2 passive protection, and custom strike pools.
- [**Architecture & Security (`docs/architecture-and-security.md`)**](./docs/architecture-and-security.md) — On-chain reserve invariants, `intents.near` multi-curve signing, NEAR `1Click` cross-chain flows, and Phala Intel TDX attestation.
- [**Protocol & System ABI Specification (`PROTOCOL_ABI_SPEC.md`)**](./PROTOCOL_ABI_SPEC.md) — Exact Rust contract methods, `10^18` WAD fixed-point rules, and HTTP/SSE JSON schemas.

---

## License

Released under the [MIT License](./LICENSE).
