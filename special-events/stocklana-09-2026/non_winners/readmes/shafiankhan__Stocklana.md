# Stocklana

## Programmable investment strategies for tokenized equities on Solana.

[![Solana Devnet](https://img.shields.io/badge/Solana-Devnet-purple?style=flat-square&logo=solana)](https://explorer.solana.com/address/48HgJ1fGNKbLyF1r1eySvNPPK8fWZa4LnmKELrqSjmpP?cluster=devnet)
[![Anchor Framework](https://img.shields.io/badge/Anchor-v0.30.1-blue?style=flat-square)](https://github.com/coral-xyz/anchor)
[![Pyth Network](https://img.shields.io/badge/Pyth_Network-Hermes_Oracle-darkgreen?style=flat-square)](https://pyth.network)
[![Next.js](https://img.shields.io/badge/Next.js-v14.2-black?style=flat-square&logo=nextdotjs)](https://nextjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-v5.6-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

Stocklana converts natural-language investment preferences into structured portfolio policies that can be validated, signed, and stored as machine-enforceable strategy state on Solana. Rather than relying on rigid off-chain trading bots or manual monitoring, Stocklana treats portfolio strategy as a transparent, programmable on-chain policy layer.

[Live App](https://stocklana-livid.vercel.app/) • [GitHub Repository](https://github.com/shafiankhan/Stocklana) • [Solana Devnet Program](https://explorer.solana.com/address/48HgJ1fGNKbLyF1r1eySvNPPK8fWZa4LnmKELrqSjmpP?cluster=devnet) • [Verified Strategy Vault PDA](https://explorer.solana.com/address/HQeGHZUi769KT7vzXqPKHVWuAX2HEeEJ3V6xA6LNzm4v?cluster=devnet)

---

## 🎯 The Problem

Traditional investment tools lock users into static, manual workflows:

$$\text{Select Asset} \longrightarrow \text{Manual Execution} \longrightarrow \text{Manual Monitoring} \longrightarrow \text{Manual Rebalancing}$$

The emergence of tokenized equities on Solana (such as xStock assets like AAPLx, NVDAx, SPYx, and QQQx) enables continuous, programmable asset ownership. However, users still lack an intent-driven mechanism to express and enforce structured portfolio rules—such as:

> *"Allocate 40% to AAPLx, 30% to QQQx, and 30% to SOL. Maintain at least a 10% USDC cash reserve, limit any single position to 30%, and rebalance whenever any allocation drifts more than 5%."*

Without an on-chain policy layer, executing these rules requires either entrusting private keys to opaque third-party trading bots or constantly calculating drift manually across volatile price updates.

---

## 💡 The Core Idea: Strategy as an On-Chain Policy

Stocklana introduces **Strategy as an On-Chain Policy**.

Stocklana is **not** an autonomous trading bot. An AI engine parses natural-language prompts into structured strategy parameters, but the resulting policy is deterministically validated off-chain, reviewed by the user, and signed via a browser wallet before being stored in an on-chain Solana Program Derived Address (PDA).

```mermaid
flowchart TD
    A["User Intent Prompt"] --> B["AI Strategy Compiler"]
    B --> C["Deterministic Zod & BPS Validation"]
    C --> D["Pre-Flight Strategy Review"]
    D --> E["Browser Wallet Signature (Phantom / Solflare)"]
    E --> F["Solana Strategy Vault PDA"]
    G["Pyth Network Market Data"] --> H["Deterministic Drift Engine"]
    F --> H
    H --> I["Rebalance Calculation Engine"]
    I --> J["Execution Adapter Boundary"]
```

### Key Architectural Invariant
> **Stocklana separates strategy policy enforcement from asset execution.** The Solana Devnet program stores and validates portfolio constraints (risk profiles, allocation basis points, position limits, drift thresholds). Real asset execution is handled via an explicit adapter boundary, keeping policy validation transparent, non-custodial, and verifiable.

---

## 🔄 End-to-End Product Flow

1. **Describe Intent**: The user inputs a strategy prompt in plain English (e.g., *"Create an aggressive tech strategy with 20% cash reserve"*).
2. **Compile Intent**: The server-side AI compiler converts the prompt into structured target weights and policy parameters expressed in Basis Points ($\text{BPS}$, where $10,000 \text{ BPS} = 100.00\%$).
3. **Validate Deterministically**: Zod schemas and mathematical invariants enforce strict policy bounds:
   - Target weights must sum to exactly $10,000 \text{ BPS}$.
   - Individual positions cannot exceed `maxPositionBps`.
   - Cash allocation must meet or exceed `minCashBps`.
   - Asset list must contain no duplicate mint addresses.
4. **Human Review**: The user reviews the compiled strategy, target weight breakdown, and invariant audit report on the review screen.
5. **Wallet Signature**: The user signs an Anchor transaction (`initialize_strategy_vault` or `update_strategy`) using their connected Solana browser wallet (Phantom or Solflare).
6. **Store Policy on Solana**: The strategy policy state is stored inside a canonical `StrategyVault` PDA on Solana Devnet derived from `[b"strategy_vault", owner_pubkey]`.
7. **Monitor Allocation Drift**: Market price data is ingested from Pyth Network or market feeds to compute current portfolio weights against target weights.
8. **Calculate Rebalance**: When max drift exceeds `rebalanceThresholdBps` (or a position limit is breached), the rebalance engine deterministically calculates trade orders required to restore target allocations.
9. **Execution Adapter**: Rebalance trade orders pass to an execution adapter boundary, distinguishing policy enforcement from trade routing.

---

## ⚡ Why Solana?

Solana provides the necessary infrastructure for on-chain strategy management:

- **Programmable Account State**: Portfolio rules exist as verifiable on-chain account state (`StrategyVault` PDA) rather than local application configuration.
- **Wallet-Based Authorization**: Every policy mutation (`initialize_strategy_vault`, `update_strategy`, `execute_rebalance`) requires explicit cryptographic signature from the vault owner.
- **Sub-Second State Finality**: Strategy state updates and rebalance receipts confirm within milliseconds on Solana Devnet.
- **Low-Cost Policy Enforcement**: Initializing a 243-byte strategy vault PDA requires minimal rent-exempt SOL deposits, allowing cost-effective policy management.
- **Transparent Auditability**: Any third-party client can read raw strategy state directly from Solana RPC nodes and verify policy compliance on-chain.

---

## 🔮 Pyth Network Market Data Integration

Stocklana relies on **Pyth Network** oracle feeds as the pricing layer for valuation, allocation drift detection, and threshold rebalancing.

### Pyth Feed Registry Mappings

Stocklana distinguishes **Tokenized Equity Feeds** (Crypto xStock feeds) from **Underlying US Equity Reference Feeds**:

| Asset Symbol | Asset Type | Pyth Feed Symbol | Pyth Feed ID | Underlying US Equity Reference Feed |
| :--- | :--- | :--- | :--- | :--- |
| **AAPLx** | Tokenized Equity | `Crypto.AAPLX/USD` | `978e6cc68a119ce066aa830017318563a9ed04ec3a0a6439010fc11296a58675` | `Equity.US.AAPL/USD` (`49f6b65c...`) |
| **NVDAx** | Tokenized Equity | `Crypto.NVDAX/USD` | `4244d07890e4610f46bbde67de8f43a4bf8b569eebe904f136b469f148503b7f` | `Equity.US.NVDA/USD` (`b1073854...`) |
| **SPYx** | Tokenized Equity | `Crypto.SPYX/USD` | `2817b78438c769357182c04346fddaad1178c82f4048828fe0997c3c64624e14` | `Equity.US.SPY/USD` (`19e09bb8...`) |
| **QQQx** | Tokenized Equity | `Crypto.QQQX/USD` | `178a6f73a5aede9d0d682e86b0047c9f333ed0efe5c6537ca937565219c4054d` | `Equity.US.QQQ/USD` (`9695e2b9...`) |
| **TSLAx** | Tokenized Equity | `Crypto.TSLAX/USD` | `47a156470288850a440df3a6ce85a55917b813a19bb5b31128a33a986566a362` | `Equity.US.TSLA/USD` (`16dad506...`) |
| **SOL** | Crypto | `Crypto.SOL/USD` | `ef0d8b6fda2ceba41da15d4095d1da392a0d2f8ed0c6c7bc0f4cfac8c280b56d` | — |
| **USDC** | Crypto / Cash | `Crypto.USDC/USD` | `e62df6e5098a00635485b53d63276460657a1804b96651a291682855f8c2300b` | — |

> [!IMPORTANT]
> Stocklana maps tokenized stock assets directly to Pyth `Crypto.*X/USD` oracle price feeds rather than generic equity indices, ensuring accurate price tracking for on-chain tokenized representations.

### Why Pyth is Essential to Stocklana
Pyth is not an optional UI widget in Stocklana; it provides the real-time financial market data required by the rebalance engine:

1. **Normalized Quotes**: Fetches quotes via Pyth Hermes API (`https://hermes.pyth.network/v2/price_feeds`) with price, confidence intervals, and timestamps.
2. **Freshness & Staleness Handling**: Quotes are cached locally for 10 seconds to avoid API throttling. If a feed is unavailable or stale (>120s old), the system flags the quote status as `PYTH_STALE` or `PYTH_UNAVAILABLE` and falls back gracefully.
3. **Threshold-Based Rebalance Logic**: Current position values are computed using Pyth prices:
   $$\text{CurrentWeightBps}_i = \left( \frac{\text{Amount}_i \times \text{PythPrice}_i}{\text{TotalPortfolioValueUsd}} \right) \times 10,000$$
   $$\text{DriftBps}_i = \left| \text{CurrentWeightBps}_i - \text{TargetWeightBps}_i \right|$$
   Rebalancing is triggered when:
   $$\max(\text{DriftBps}_i) \ge \text{rebalanceThresholdBps} \quad \lor \quad \text{PolicyViolations} > 0$$

---

## 🖥️ Product Walkthrough & Application Routes

| Route | Page Name | Core Functionality |
| :--- | :--- | :--- |
| `/` | **Dashboard** | High-level strategy health overview, portfolio valuation, Pyth live price widget, allocation charts, and recent activity log. |
| `/builder` | **Strategy Builder** | Natural-language prompt interface for AI strategy compilation, risk preset controls, and target allocation sliders. |
| `/review` | **Strategy Review** | Pre-flight audit screen showing BPS validation checks, position cap compliance, and wallet deployment actions. |
| `/vault` | **Onchain Vault** | Direct RPC inspect tool reading raw byte state from the user's `StrategyVault` PDA on Solana Devnet. |
| `/rebalance` | **Rebalance Center** | Drift detection monitor, market shock simulation controls (e.g. NVDA +40% surge), and rebalance trade execution button. |
| `/activity` | **Activity Audit** | Audit log displaying verified Devnet transaction signatures alongside simulated demo executions. |

---

## 🔬 Product Preview & Architecture Workflows

### 1. Intent Compilation & Validation Workflow
```
[User Input] "Moderate growth with 20% USDC cash"
       │
       ▼
[AI Compiler / API] (LLM / Fallback Heuristic)
       │
       ▼
[Zod Schema & BPS Normalizer]
       ├── Ensure Allocations Sum == 10,000 BPS (100.00%)
       ├── Enforce minCashBps >= 1,000 BPS (10.00%)
       └── Cap Single Position <= maxPositionBps (e.g. 2,500 BPS)
       │
       ▼
[Pre-Flight Audit Passed] ──> Render Review Screen
```

### 2. On-Chain Devnet Vault State Layout (243 bytes)
```
┌─────────────────────────────────────────────────────────────────────────┐
│ StrategyVault PDA Account (Seed: ["strategy_vault", owner_pubkey])       │
├──────────────────────┬─────────────┬────────────────────────────────────┤
│ Field                │ Type        │ Value / Description                │
├──────────────────────┼─────────────┼────────────────────────────────────┤
│ discriminator        │ [u8; 8]     │ sha256("account:StrategyVault")[..8]│
│ owner                │ Pubkey      │ 32-byte Owner Wallet Public Key    │
│ vault_bump           │ u8          │ Canonical Bump Seed                │
│ risk_level           │ u8          │ 0=Conservative, 1=Moderate, 2=Aggr │
│ min_cash_bps         │ u16 (LE)    │ Minimum USDC Reserve (e.g. 1000)   │
│ max_position_bps     │ u16 (LE)    │ Maximum Position Cap (e.g. 5000)   │
│ rebalance_thresh_bps │ u16 (LE)    │ Drift Trigger Threshold (e.g. 500) │
│ asset_count          │ u8          │ Number of Active Assets (max 8)    │
│ total_weight_bps     │ u16 (LE)    │ Enforced Sum (must equal 10000)    │
│ is_active            │ bool        │ Vault Active Status Flag           │
│ created_at           │ i64 (LE)    │ Unix Timestamp of Initialization   │
│ last_rebalanced_at   │ i64 (LE)    │ Unix Timestamp of Last Rebalance   │
│ assets               │ [Asset; 8]  │ Fixed 8x (32B Mint + 2B Weight)    │
└──────────────────────┴─────────────┴────────────────────────────────────┘
```

---

## ⚖️ Live Devnet vs. Demo Mode

To ensure complete transparency for hackathon reviewers, Stocklana provides two operational modes:

| Capability | Live Solana Devnet Mode | Demo / Simulation Mode |
| :--- | :--- | :--- |
| **Wallet Connection** | Real browser wallet (Phantom / Solflare) | Mock / simulated wallet address |
| **On-Chain Transactions** | Real Devnet transactions signed & confirmed on-chain | Offline simulated transaction IDs |
| **Strategy State Storage** | Real `StrategyVault` PDA created on Devnet RPC | Local browser state store |
| **On-Chain Policy Rules** | Enforced by Anchor smart contract binary | Enforced by TypeScript validation engine |
| **Market Data** | Live Pyth Network Hermes feeds | Controlled demo price simulation |
| **Rebalance Execution** | On-chain timestamp & trade count logged via `execute_rebalance` | Simulated trade execution adapter |
| **Token Custody** | ❌ **None** (contract does not hold user funds) | ❌ **None** |

> [!WARNING]
> Stocklana currently separates strategy enforcement from asset execution. The Devnet program manages strategy policy state; trade execution is represented by an adapter layer and simulated in the demo where live DEX liquidity is unavailable. Stocklana does **not** hold user funds or execute real stock settlement swaps.

---

## 📜 Verified Devnet Evidence & Transaction Proof

The Stocklana Anchor program is deployed and fully verified on Solana Devnet:

- **Deployed Program ID**: [`48HgJ1fGNKbLyF1r1eySvNPPK8fWZa4LnmKELrqSjmpP`](https://explorer.solana.com/address/48HgJ1fGNKbLyF1r1eySvNPPK8fWZa4LnmKELrqSjmpP?cluster=devnet)
- **Verified Strategy Vault PDA**: [`HQeGHZUi769KT7vzXqPKHVWuAX2HEeEJ3V6xA6LNzm4v`](https://explorer.solana.com/address/HQeGHZUi769KT7vzXqPKHVWuAX2HEeEJ3V6xA6LNzm4v?cluster=devnet)

### Live Devnet Transaction Audit Log

All transaction signatures below were submitted live to Solana Devnet and can be inspected on Solana Explorer:

| Action | Instruction | Transaction Signature / Result | Solana Explorer Link |
| :--- | :--- | :--- | :--- |
| **Initialize Vault** | `initialize_strategy_vault` | `25qP4S4cCJ4cHgTXQZ5tBAE8NDiqE29kghoHrSR6LConxxWKCXeserTwLwKN2mhjQWWYcqg1UDGotqujLUZnQs2W` | [View Transaction](https://explorer.solana.com/tx/25qP4S4cCJ4cHgTXQZ5tBAE8NDiqE29kghoHrSR6LConxxWKCXeserTwLwKN2mhjQWWYcqg1UDGotqujLUZnQs2W?cluster=devnet) |
| **Update Strategy** | `update_strategy` | `bjwkBiUDSeWBvEFS5GnSK1jFgRJuukdrL7aUcMBmW8JYzgKUFrDGiDPWL1nGRCW7hJDoWRTrMHPnz4LGcdMtPz8` | [View Transaction](https://explorer.solana.com/tx/bjwkBiUDSeWBvEFS5GnSK1jFgRJuukdrL7aUcMBmW8JYzgKUFrDGiDPWL1nGRCW7hJDoWRTrMHPnz4LGcdMtPz8?cluster=devnet) |
| **Validate State** | `validate_strategy` | `4VSUTyrzzm2CWkyTTaRZ7quqkFwrBMq7qyVuoQXaXHwTyenYznKQAYtimNxX8c8A1CxRbQCisJhNLuSta6LwPkVr` | [View Transaction](https://explorer.solana.com/tx/4VSUTyrzzm2CWkyTTaRZ7quqkFwrBMq7qyVuoQXaXHwTyenYznKQAYtimNxX8c8A1CxRbQCisJhNLuSta6LwPkVr?cluster=devnet) |
| **Rebalance Log** | `execute_rebalance` | `4XQrVkfSeQ3qhoECJWVQuYw95NKYfJLEGL4wku9YyEaj8ozboh8fSjeebmZVtTs9GY7rA1KMy1E2nnPGGFyjNKMK` | [View Transaction](https://explorer.solana.com/tx/4XQrVkfSeQ3qhoECJWVQuYw95NKYfJLEGL4wku9YyEaj8ozboh8fSjeebmZVtTs9GY7rA1KMy1E2nnPGGFyjNKMK?cluster=devnet) |
| **Negative Validation** | `update_strategy` (110% sum) | **Rejected on-chain** with Anchor error `TotalWeightMustEqual100Percent` (`0x1774` / `6004`) | On-chain constraint enforced |

> [!NOTE]
> **On-Chain Negative Test Proof**: Attempting to initialize or update a strategy vault with allocation weights summing to 110% (11,000 BPS) fails on-chain with Anchor custom error `TotalWeightMustEqual100Percent` (code `6004` / `0x1774`), proving that policy bounds are strictly enforced by the Solana program binary.

---

## 🏗️ Architecture Overview

Stocklana is built as a multi-tier decoupled web3 application:

```
┌────────────────────────────────────────────────────────────────────────┐
│                          Next.js Frontend UI                           │
│  (Dashboard, Strategy Builder, Strategy Review, Vault, Rebalance, Activity)│
└───────────────────┬────────────────────────────────┬───────────────────┘
                    │                                │
                    ▼                                ▼
┌──────────────────────────────────────┐ ┌───────────────────────────────┐
│     AI Strategy Compiler API         │ │   Pyth Hermes Oracle Client   │
│ (Gemini 1.5 / Groq / Fallback Engine)│ │ (Tokenized Equity Price Feeds)│
└───────────────────┬──────────────────┘ └───────────────┬───────────────┘
                    │                                    │
                    ▼                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                 Client Validation & Rebalance Engine                   │
│   (Zod Policy Schema, Invariant Checks, Deterministic Drift Calculation)│
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│             Solana Web3 & Wallet Adapter Integration                   │
│          (Phantom / Solflare Wallet Signing on Devnet RPC)             │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│             Stocklana Anchor Smart Contract (Devnet)                   │
│   (PDA Vault Account, Policy Invariant Verification, Accounting Logs)  │
└────────────────────────────────────────────────────────────────────────┘
```

For comprehensive technical specifications, account memory layouts, and byte offsets, refer to [`ARCHITECTURE.md`](ARCHITECTURE.md).

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend Framework** | Next.js 14 (App Router), React 18, TypeScript, Tailwind CSS |
| **Blockchain / Web3** | Solana Web3.js (`@solana/web3.js`), Anchor Framework (`@coral-xyz/anchor` v0.30.1), Solana Wallet Adapter |
| **Smart Contract** | Rust, Anchor v0.30.1, Solana CLI |
| **Market Data** | Pyth Network Hermes Client (`@pythnetwork/hermes-client`, `@pythnetwork/price-service-client`) |
| **AI / Intent Compiler**| Serverless API handlers supporting Google Gemini 1.5 Flash, Groq Llama-3.3-70B, or Fallback Deterministic Engine |
| **Validation & Testing**| Zod, Vitest (25/25 unit tests passing) |
| **Deployment** | Vercel (Frontend), Solana Devnet (Program) |

---

## 🔒 Security & Key Handling Architecture

- **Browser Wallet Security Boundary**: All transaction signing takes place locally inside the user's browser wallet (Phantom or Solflare). The web application never requests, accesses, or transmits private keys or seed phrases.
- **AI Compiler Isolation**: The AI strategy compiler operates as an unprivileged transformation engine. It has zero transaction signing capabilities, wallet access, or custody authority.
- **Deterministic Off-Chain & On-Chain Defense**: Output from the AI compiler must pass deterministic Zod validation off-chain and Anchor constraint checks on-chain before any strategy state can be created or updated.
- **Zero Exposed Secrets**: The repository contains no exposed API secrets, private keys, or wallet keypairs in tracked code.
- **Non-Custodial Architecture**: The smart contract does not take custody of user tokens or SOL reserves.

For full security policy details, refer to [`SECURITY.md`](SECURITY.md).

---

## 📋 Current Scope & Limitations

### Fully Implemented & Working
- Natural-language strategy prompt compilation to BPS parameters.
- Deterministic Zod policy validation and allocation normalization.
- Anchor smart contract deployed to Solana Devnet (`48HgJ1fGNKbLyF1r1eySvNPPK8fWZa4LnmKELrqSjmpP`).
- Canonical Strategy Vault PDA derivation (`[b"strategy_vault", owner_pubkey]`).
- Live browser wallet transaction signing (Phantom / Solflare).
- On-chain instruction execution (`initialize_strategy_vault`, `update_strategy`, `validate_strategy`, `execute_rebalance`).
- On-chain policy enforcement (rejection of allocation sums $\ne 10,000 \text{ BPS}$).
- Live RPC state read-back and raw binary account parsing.
- Pyth Network Hermes API integration for real-time tokenized equity pricing.
- Deterministic allocation drift computation and trade order generation.

### Not Implemented / Scope Boundaries
- **Token Custody**: The Anchor contract does not hold user funds.
- **SPL Token CPI Transfers**: `deposit` and `withdraw` instructions do not perform SPL Token CPI transfers.
- **Live Stock Swap Settlement**: Real DEX trade routing (e.g. Jupiter v6 Mainnet swaps) is not connected on Devnet due to missing tokenized equity Devnet DEX liquidity. Execution is represented by an adapter layer and simulated in demo mode.

---

## 🚀 Running Locally

### Prerequisites
- **Node.js**: v18.x or v20.x
- **npm**: v9.x or higher

### Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/shafiankhan/Stocklana.git
   cd Stocklana
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Configure Environment Variables**:
   Copy the example environment template to `.env.local`:
   ```bash
   cp .env.example .env.local
   ```
   *Optional*: Add a `GEMINI_API_KEY` or `GROQ_API_KEY` to enable live LLM compilation. If omitted, Stocklana automatically uses the Fallback Deterministic Compiler.

4. **Start Development Server**:
   ```bash
   npm run dev
   ```
   Open [http://localhost:3000](http://localhost:3000) in your browser.

### Verification & Testing Commands

```bash
# Run unit test suite (25/25 passing)
npx vitest run

# Run production Next.js build
npm run build

# Run linter
npm run lint

# Run Solana Devnet Program Verification Script
node scripts/devnet-verify.js

# Run Real Devnet PDA Lifecycle Verification Script
node scripts/devnet-lifecycle.js
```

---

## 🎮 How to Test the Live Application

### Option A: Demo Mode (No Wallet Required)
1. Open the [Live Application](https://stocklana-livid.vercel.app/).
2. Keep the app in **Demo Mode** (default).
3. Navigate to **Strategy Builder** (`/builder`) and enter a prompt:
   > *"Create an aggressive portfolio with 20% USDC cash reserve and limit any single stock to 25%."*
4. Click **Generate Strategy with AI**.
5. On **Strategy Review** (`/review`), review the compiled target weights ($10,000 \text{ BPS}$ total) and pre-flight audit results.
6. Click **Confirm & Deploy Strategy Vault**.
7. Navigate to **Rebalance Center** (`/rebalance`) and click **Simulate Market Shock (NVDA +40%)**.
8. Observe the calculated drift, policy violation warning, and trade order list.
9. Click **Execute Rebalance** to view the simulated execution summary.

### Option B: Live Solana Devnet Mode (Requires Wallet)
1. Switch your browser wallet (Phantom or Solflare) to **Solana Devnet**.
2. Ensure your wallet has Devnet SOL (obtain from [faucet.solana.com](https://faucet.solana.com) if needed).
3. Open the [Live Application](https://stocklana-livid.vercel.app/) and click **Connect Wallet**.
4. Navigate to **Strategy Builder** (`/builder`), compile a strategy, and proceed to **Strategy Review** (`/review`).
5. Click **Sign & Deploy Strategy Vault (Solana Devnet)**.
6. Approve the transaction in your Phantom/Solflare wallet popup.
7. Once confirmed, copy the transaction signature and view it on [Solana Explorer](https://explorer.solana.com/?cluster=devnet).
8. Navigate to **Onchain Vault** (`/vault`) to inspect raw PDA state read directly back from Solana Devnet RPC.

---

## 📚 Project Documentation

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — Technical architecture, PDA derivation, and 243-byte account layout.
- [`DEMO.md`](DEMO.md) — 2-minute hackathon judge demo walkthrough script.
- [`SECURITY.md`](SECURITY.md) — Key management, client security boundaries, and secret scan results.
- [`TECHNICAL_AUDIT.md`](TECHNICAL_AUDIT.md) — Deployed smart contract audit log and transaction signatures.

---

## 🏆 Hackathon Context

Built for the **Solana Hackathon 2026**.

Stocklana addresses the **Programmable Equity & Tokenized Financial Assets** track by creating an on-chain strategy policy layer for tokenized equities on Solana. By utilizing Pyth Network oracle data, Stocklana demonstrates how intent compilation, on-chain Anchor state management, and deterministic drift detection can bring structured portfolio management to tokenized financial markets.

---

## 🛣️ Future Roadmap

- **Production Execution Routing**: Integrate Jupiter v6 Aggregator API routes on Solana Mainnet for automated trade execution.
- **SPL Token Custody CPIs**: Implement vault deposit/withdrawal CPIs for SPL token custody.
- **Delegated Execution Authority**: Allow users to delegate rebalancing authority to a session key while retaining policy enforcement on-chain.
- **Multi-Asset Vault Composability**: Support custom SPL token mints and expanded tokenized equity universes.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
