# NEAR SENTINEL 🛡️
### AI Agent Security Command Center & Deterministic Transaction Policy Firewall
**Built for the NEAR Hackathon 2026**

![NEAR Sentinel Dark Theme](https://img.shields.io/badge/NEAR-Testnet-00F0FF?style=for-the-badge&logo=near&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-14-black?style=for-the-badge&logo=next.js)
![TypeScript](https://img.shields.io/badge/TypeScript-5-blue?style=for-the-badge&logo=typescript)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38B2AC?style=for-the-badge&logo=tailwind-css)
![Vitest](https://img.shields.io/badge/Tests-19%20Passing-emerald?style=for-the-badge)

---

## ⚡ Executive Summary

As autonomous AI agents manage decentralized finance portfolios, arbitrage, and treasury operations on the NEAR Protocol, they face hostile adversarial environments:
- **Prompt Injection & Hijacking:** Malicious inputs tricking an autonomous agent into draining treasury reserves.
- **Phishing & Drainer Spoofing:** Typosquatted smart contracts and sweeper scripts mimicking legitimate DEX liquidity pools.
- **Privilege Escalation:** Hostile calls attempting to add `FullAccessKeys` or self-destruct agent accounts (`DeleteAccount`).
- **Runaway Agent Loops & MEV Griefing:** Recursive transaction loops and zero-slippage swaps that exhaust balances.

**NEAR SENTINEL** is a dedicated security command center and deterministic policy firewall that sits between autonomous AI agents and the NEAR blockchain. It provides:
1. **Pre-Flight Deterministic Firewall:** Invariant checks with `ALLOW`, `REVIEW`, and `DENY` decisions.
2. **Transaction Simulation Engine:** Predicts state balance deltas, gas usage, and receiver status against live NEAR testnet RPC.
3. **Escrowed Human-in-the-Loop Review Queue:** Routes questionable or edge-case transactions to supervisors with 1-click clearance or rejection.
4. **Agent Quarantine Shield:** Instant isolation of compromised or erratic agents with zero unsigned key leaks.

---

## 🏗️ Architecture & Security Pipeline

```mermaid
flowchart LR
    A["🤖 Autonomous AI Agent"] -->|"1. Unsigned Intent (NearTx)"| B["🛡️ NEAR SENTINEL Firewall"]
    B --> C{"Deterministic Policy Matrix"}
    C -->|"Exceeds Limits or Threat Intel"| D["❌ DENY (Drop & Alert)"]
    C -->|"Flagged for Supervision"| E["⚠️ REVIEW (Escrow Queue)"]
    C -->|"Passed All Invariant Rules"| F["✅ ALLOW (Simulated / Broadcast)"]
    
    E -->|"Supervisor Clears"| F
    E -->|"Supervisor Rejects"| D
    
    F --> G["🌐 NEAR Testnet RPC (Simulation/Explorer)"]
```

### Invariant Decision Rules
| Verdict | Action | Trigger Condition |
| :--- | :--- | :--- |
| **`ALLOW`** | Authorized | 0 critical/high violations, risk score < 30, within single-tx and daily budget caps, verified testnet recipient. |
| **`REVIEW`** | Held in Escrow | Approaching daily spend quotas, unverified third-party recipients, non-standard contract methods, or velocity throttles. Requires supervisor clearance. |
| **`DENY`** | Terminated | Known threat actor match (drainers, sweepers), per-tx spending ceiling breach, `FullAccessKey` privilege escalation, `DeleteAccount` action, or quarantined agent status. |

---

## 🔒 Security Principles: Zero Wallet Exposure

> [!IMPORTANT]
> **NEAR Sentinel never asks for, stores, or handles wallet private keys.**
> Autonomous agents submit **unsigned transaction intents** to the Sentinel evaluation endpoint. Sentinel acts as a pre-flight policy verifier and transaction simulator. Real funds are never at risk during simulation.

---

## 🚀 Key Features

### 1. Deterministic Transaction Policy Engine
- **Per-Transaction Spending Limits:** Enforces strict ceilings (e.g. 25 NEAR per tx) to prevent catastrophic instant drains.
- **Rolling Daily Cumulative Caps:** Tracks 24-hour agent spend history and triggers review or deny upon budget exhaustion.
- **Threat Actor & Phishing Guard:** Integrates live threat intelligence (`drainer-bot.testnet`, `fake-ref-finance.testnet`, `suspicious-stealer.testnet`).
- **Privilege Escalation Blocker:** Blocks unauthorized `AddKey` calls that do not restrict method allowances or full access permissions.
- **Account Self-Destruction Guard:** Detects and blocks `DeleteAccount` actions designed to transfer agent balances to exploiters.
- **Velocity Throttling:** Detects runaway recursive loops exceeding the transaction-per-minute threshold.

### 2. Live Transaction Interceptor & Interactive Simulator
- Interactive UI supporting 6 preset attack and safety test scenarios:
  1. *Safe DEX Swap on Ref Finance* (ALLOW)
  2. *Drainer Phishing Exploit* (DENY)
  3. *Per-Transaction Spending Breach* (DENY)
  4. *Privilege Escalation FullAccessKey Addition* (DENY)
  5. *Destructive Contract Method Invocation* (DENY)
  6. *Unverified Recipient Transfer* (REVIEW)
- Custom payload builder allowing modification of signer, receiver, action type, deposit, and contract arguments.
- Pre-flight simulation output showing state balance deltas, estimated TGas, and risk index (0–100).
- Mock execution receipts with links to the NearBlocks Testnet Explorer.

### 3. Forensic Audit Log Trail & Human-in-the-Loop Review
- Complete searchable forensic ledger of all agent transactions.
- Filter by decision (`ALL`, `ALLOW`, `REVIEW`, `DENY`).
- Dedicated **Human-in-the-Loop Approval Queue** for pending review items with operator commentary.
- Forensic Drawer displaying raw unsigned JSON payload, matched rule mitigations, and execution receipts.

### 4. Autonomous Agent Fleet Directory & Quarantine
- Multi-agent directory (DexArb Alpha, Treasury Keeper Beta, Social Bot Gamma, Sandbox Red Team).
- 1-click **Quarantine / Isolation Switch**: Instantly neutralizes compromised agents from executing any further transactions.
- Dynamic registration of new autonomous agents with dedicated API keys and custom security policies.

### 5. Live NEAR Testnet RPC Inspector
- Real-time querying against `https://rpc.testnet.near.org`.
- Inspects any `.testnet` account to verify on-chain balance, storage usage in bytes, and smart contract bytecode hash.

---

## 🧪 Automated Test Suite

NEAR Sentinel includes 19 comprehensive unit and integration tests powered by Vitest, testing:
- Accurate parsing of standard NEAR amounts and yoctoNEAR (24 decimal precision).
- Gas parsing into TGas units.
- Strict NEAR account ID validation (standard `.testnet` and 64-character implicit hex accounts).
- Deterministic policy enforcement (`ALLOW`, `REVIEW`, `DENY` rules).
- State store lifecycle, human review approvals/rejections, and agent quarantine isolation.
- Pre-flight simulation engine.

Run tests using:
```bash
npm test
```

Test Results Summary:
```
 ✓ src/lib/__tests__/policyEngine.test.ts (12 tests)
 ✓ src/lib/__tests__/apiEndpoints.test.ts (5 tests)
 ✓ src/lib/__tests__/nearClient.test.ts (2 tests)

 Test Files  3 passed (3)
      Tests  19 passed (19)
```

---

## 🛠️ Installation & Getting Started

### Prerequisites
- Node.js `v18+` or `v20+` (tested on Node v24)
- npm `v9+` or `v10+`

### Installation Steps

1. Navigate to the project directory:
   ```bash
   cd near-sentinel
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the automated test suite:
   ```bash
   npm test
   ```

4. Launch the Next.js development server:
   ```bash
   npm run dev
   ```

5. Open [http://localhost:3000](http://localhost:3000) in your browser to access the NEAR SENTINEL Command Center.

6. Build for production:
   ```bash
   npm run build
   npm start
   ```

---

## 📡 REST API Specification for AI Agents

Autonomous agents can integrate with Sentinel directly via standard HTTP REST calls:

### 1. Evaluate Transaction Intent
`POST /api/sentinel/evaluate`

**Headers:**
```http
Content-Type: application/json
x-sentinel-api-key: sk_live_sentinel_arb99281a8b
```

**Request Body:**
```json
{
  "payload": {
    "signerId": "arb-sentinel-agent.testnet",
    "receiverId": "ref-finance-101.testnet",
    "actions": [
      {
        "type": "FunctionCall",
        "params": {
          "methodName": "swap",
          "deposit": 2.5,
          "gas": "45",
          "args": { "pool_id": 1, "min_amount_out": "2400000" }
        }
      }
    ],
    "metadata": {
      "purpose": "Arbitrage rebalance: NEAR -> USDC"
    }
  }
}
```

**Response (ALLOW):**
```json
{
  "id": "eval-1730779200000-482",
  "decision": "ALLOW",
  "riskScore": 10,
  "violations": [],
  "status": "PROCESSED",
  "txHash": "sentinel_4f81c9...",
  "explorerUrl": "https://testnet.nearblocks.io/txns/sentinel_4f81c9...",
  "simulation": {
    "predictedSuccess": true,
    "gasEstimateTgas": 45,
    "totalDepositNear": 2.5,
    "receiverStatus": "VERIFIED_TESTNET"
  }
}
```

### 2. Human-in-the-Loop Clearance
`POST /api/sentinel/review`

**Request Body:**
```json
{
  "evaluationId": "eval-1730779200000-482",
  "action": "APPROVE",
  "comment": "Supervisor manual authorization",
  "reviewer": "Security Officer Alpha"
}
```

---

## ⚠️ Limitations & Future Roadmap

- **Mock Transaction Broadcasts:** Real testnet transactions require cryptographic key signing. Sentinel simulates execution receipts and queries live testnet state via public RPC (`rpc.testnet.near.org`) without exposing private keys.
- **Decentralized Multi-Sig Integration:** Future iterations will support on-chain MPC (Multi-Party Computation) and NEAR Chain Signatures to enforce Sentinel policies directly at the validator/threshold level.
- **AI-Powered Threat Classifier:** Roadmap includes embedding fine-tuned LLM agents to detect multi-turn social engineering and complex smart contract bytecode obfuscation in real time.

---

## 🏆 NEAR Hackathon 2026

**NEAR SENTINEL** empowers developers to deploy fearless autonomous AI agents on NEAR Protocol with enterprise-grade cybersecurity guardrails.
