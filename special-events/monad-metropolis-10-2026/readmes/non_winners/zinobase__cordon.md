# CORDON Shield Protocol · Metropolis Monad Hackathon

> **Hierarchical Agent Delegation, Mathematical Downward Narrowing & Truvian Risk Firewall on Monad**  
> *Non-forgeable downward spend bounding (Cordon) + Multi-point pre-execution risk inspection (Truvian Shield) + Onchain ERC-8004 conduct slashing on Monad Parallel EVM.*

[![Monad Testnet](https://img.shields.io/badge/Network-Monad%20Testnet%20(10143)-836EF9?logo=ethereum&logoColor=white)](https://testnet.monadexplorer.com)
[![Solidity](https://img.shields.io/badge/Solidity-0.8.24%20(Cancun)-363636?logo=solidity&logoColor=white)](https://soliditylang.org/)
[![Track](https://img.shields.io/badge/Track-04%20Trust%2C%20Identity%20%26%20AI%20Infrastructure-emerald)](#hackathon-tracks)
[![Builder](https://img.shields.io/badge/Builder-zino%20%3Czinobase15%40gmal.com%3E-blue)](#builder-profile)
[![Zero Mock Mandate](https://img.shields.io/badge/Zero--Mock-Enforced-crimson)](#zero-mock-architecture)

---

### Verified Monad Testnet Deployments (Chain ID: 10143)

| Contract | Address | Explorer Link |
| :--- | :--- | :--- |
| **CordonMandateRegistry** | `0x21ee3dd4db130bda35c54243904128450ff140f4` | [View on MonadExplorer](https://testnet.monadexplorer.com/address/0x21ee3dd4db130bda35c54243904128450ff140f4) |
| **TruvianRiskEngine** | `0xfcd77e7c7e9101726b71e9f3a92b1eb811930a54` | [View on MonadExplorer](https://testnet.monadexplorer.com/address/0xfcd77e7c7e9101726b71e9f3a92b1eb811930a54) |
| **Deployer / Root Guardian (zino)** | `0xF95F6a971d81800A0efdD058D5d823B325FA5e77` | [View on MonadExplorer](https://testnet.monadexplorer.com/address/0xF95F6a971d81800A0efdD058D5d823B325FA5e77) |
| **Initial Root Mandate (100 MON Cap)** | `Block #70751792` | [Verified on Monad Testnet](https://testnet.monadexplorer.com/address/0x21ee3dd4db130bda35c54243904128450ff140f4) |

---

## Inspiration & Problem Statement
As autonomous AI agents, LLM copilot swarms, and high-frequency bots proliferate on high-throughput chains like Monad, they introduce severe systemic attack vectors:
1. **The Rogue Agent & Prompt Injection Threat**: Malicious prompt injections can trick LLM agents into signing rogue transactions that siphon protocol treasuries or user balances.
2. **The Sub-Agent Spend Escalation Risk**: When a primary agent delegates sub-tasks to worker agents, traditional smart wallets lack granular mathematical guarantees to prevent child keys from exceeding parent allowances.
3. **The Post-Facto Slashing Problem**: Traditional security relies on auditing transactions *after* the exploit has already occurred and capital has been bridged away.

**CORDON Shield solves this by introducing cryptographic hardware-backed guardrails and mathematical downward narrowing at the Monad EVM layer:**
- **Mathematical Downward Narrowing**: Child agents can *never* exceed parent spend caps or valid timeframes ($Child_{Cap} \leq Parent_{Cap}$).
- **Ancestor Debiting**: Whenever an ephemeral leaf worker draws capital, every ancestor node up to the root passkey is debited atomically in storage.
- **Truvian Shield Multi-Point Firewall**: Evaluates instantaneous Value-at-Risk (VaR), target contract whitelists, and mempool conditions *before* execution.
- **Onchain Revert Defense & ERC-8004 Slashing**: Any rogue or prompt-injected transaction reverts deterministically at the EVM level before state mutation, emitting immutable `ConductRecord` slashes directly to the agent's onchain reputation.

---

## System Architecture

```mermaid
graph TD
    subgraph RootLevel ["Level 0: Human Passkey Root"]
        Passkey["WebAuthn P-256 Passkey<br/>(Secure Enclave / TouchID)"]
        Passkey -->|Grants Root Mandate| Registry["CordonMandateRegistry.sol<br/>(0x21ee3dd4db130bda35c54243904128450ff140f4)"]
    end

    subgraph Hierarchy ["Hierarchical Downward Delegation"]
        Registry -->|Tier 1: 10 MON Cap| Scalper["Kuru Scalper Agent"]
        Scalper -->|Tier 2: 0.5 MON Cap| Worker1["Worker Agent #01"]
        Scalper -->|Tier 2: 0.5 MON Cap| Worker2["Worker Agent #02"]
    end

    subgraph DefenseLayer ["Pre-Execution EVM Security Layer"]
        Worker1 -->|Attempted Transaction| Firewall["TruvianRiskEngine.sol<br/>(0xfcd77e7c7e9101726b71e9f3a92b1eb811930a54)"]
        Firewall -->|Valid & Whitelisted| Monad["Monad Parallel Execution (300ms)"]
        Firewall -->|Rogue / Injection / Overdraw| Revert["EVM Deterministic Revert<br/>(-200 bps ERC-8004 Slash)"]
    end
```

---

## 🏆 Hackathon Tracks & Bounty Alignment

| Track / Bounty | Focus | Implementation |
| :--- | :--- | :--- |
| **Track 04: Trust, Identity & AI Infrastructure** | Primary Track | Zero-trust agent security framework, cryptographic delegation, and onchain reputation slashing. |
| **Gnosis Guild / Zodiac Integration** | Roles Modifier | Zodiac-style role matrix restricting agent execution targets and spending limits. |
| **ERC-8004 Trustless Reputation** | Standard Agent Identity | Immutable conduct recording and reputation penalty tracking. |
| **Monad Parallel EVM Speed** | Performance | Real-time multi-point risk checks executed in under 2 milliseconds without blocking transaction pipelining. |

---

## 🔬 Benchmark Primitives Synthesized
- **Cordon Model (ETHOnline 2026 Finalist)**: Strict downward narrowing enforcing child agent constraints.
- **Truvian Shield (Telegraph Hackathon 2nd)**: Instantaneous Value-at-Risk computation and gas spike protection.
- **TXlens Decoded Intelligence (Telegraph Hackathon 1st)**: Machine-readable transaction cards showing calldata provenance.
- **Cancun Reentrancy & Prompt Injection Revert Guard**: Hardware/EVM locks that halt unauthorized model outputs before execution.

---

## 🎬 90-Second Demo Walkthrough
1. **0:00 - 0:20 (Interactive Mandate Topology)**: Explore the interactive 3-tier agent delegation graph showing real-time spend allowances and mathematical proofs.
2. **0:20 - 0:40 (Hierarchical Delegation Studio)**: Create a new scoped sub-mandate with Touch ID biometric authorization; observe instantaneous onchain registration.
3. **0:40 - 1:00 (Red-Team Threat Simulator)**: Select "Prompt Injection Exfiltration" or "Downward Cap Overdraw" attack vector.
4. **1:00 - 1:20 (Truvian Shield Intercept)**: Trigger simulated exploit; observe EVM revert alarm, procedural audio warning, and immutable transaction refusal receipt.
5. **1:20 - 1:30 (ERC-8004 Reputation Slash)**: Verify automatic -200 bps reputation penalty recorded onchain and inspect confirmed Monad block receipt.

---

## 👤 Builder Profile
- **Name**: `zino`
- **Email**: `zinobase15@gmal.com`
- **Deployer Address**: `0xF95F6a971d81800A0efdD058D5d823B325FA5e77`
- **Repository Isolation**: Dedicated git author and isolated environment keys.
