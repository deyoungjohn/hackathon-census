# Leash

**Your agent. Your limits. Enforced onchain.**

Leash is a task-scoped payment vault for agents. Several keys share one task budget and a vault-wide daily limit. A human can approve one exact exception without widening the standing permission or bypassing either budget.

Built for Monad Metropolis Track 04. This is a working **local prototype**, not a finished hackathon submission or audited wallet. Monad testnet RPC checks are verified; public transaction evidence is pending faucet funding.

## Run locally

Requires Node.js 22.12+ (or 24+) and npm. Foundry binaries are pinned npm dependencies; no global Foundry install is required on supported platforms.

```sh
npm ci
npm test
npm run chain
```

In a second terminal:

```sh
npm run demo
npm run dev
```

Open **http://127.0.0.1:5173**. The dashboard talks to the running Anvil chain, displays real counters, submits local transactions, and lets you review an exact EOA-signed exception. The demo deliberately consumes 4 of a 5 MON daily cap, leaving 1 for interactive tests. `npm run demo` deploys a fresh vault for another demonstration. Restarting Anvil requires rerunning the demo.

Build: `npm run contracts:build` then `npm run build`. `.npmrc` skips package install scripts because Foundry 1.7.1's wrapper postinstall uses POSIX syntax that fails on Windows. The runner invokes the official platform binary package directly. Optional npm dependencies must be enabled. Dependency installation was checked with npm audit: zero reported vulnerabilities at installation time, not a security audit of Leash.

## What is implemented

- Native MON transfers with no arbitrary calldata, token approvals or delegatecalls.
- Shared task lifetime budget, shared fixed UTC-day cap, per-payment cap and recipient allowlist.
- Multiple agent keys, expiry, key removal, permanent task revocation and epoch invalidation.
- EIP-712 exact-payment exceptions; EOA and ERC-1271 owner verification through OpenZeppelin.
- Replay protection and effects-before-interaction with a reentrancy guard.
- Automated deterministic agent/attacker script, live dashboard, mined local evidence and testnet probe/deployment scripts.

The deterministic agent script is a reproducible adversarial harness, **not a live LLM integration**. P256 support is probed separately; the current demo uses EOA signing, **not WebAuthn or a passkey-native account**. ERC-1271 support is tested using a contract signer fixture; a real Safe/Kernel/passkey integration is still needed before claiming that flow works.

## Verification performed

| Check | Result | Evidence |
|---|---|---|
| Foundry | 32 tests passed, including 512 fuzz runs | [Test suite](test/LeashVault.t.sol) |
| Local end-to-end transactions | 3 expected successes, 5 expected mined reverts | [Receipts and gas](research/local-demo.json) |
| Browser interaction | Approved payment, unknown recipient rejection, exact exception, signature replay and shared-cap rejection exercised | [QA record](docs/VERIFICATION.md) |
| Frontend | Production build passed | `npm run build` |
| Monad testnet P256 `eth_call` | Known published valid vector → 1; invalid r=0 → empty | [RPC evidence](research/network-probe.json) |
| Registry code | Official testnet address has code; draft's mainnet address is empty on testnet | [RPC evidence](research/network-probe.json) |
| Monad mined transactions | **Blocked: dedicated testnet account unfunded** | [Status](research/testnet-transactions.json) |

Local gas figures are not Monad gas benchmarks. A reverted receipt proves execution failure; the error label shown alongside it comes from a separate simulation. The browser distinguishes these sources.

## Monad testnet

```sh
npm run probe
npm run testnet:prepare
```

The preparation command creates a dedicated random testnet key in ignored `.local/testnet-account.json` and prints only its public address. It checks chain 10143 and balance. Fund it with **faucet MON only**, then:

```sh
npm run testnet:deploy
```

This deploys `P256Probe`, records valid/invalid signature outcomes inside real transactions, deploys a test vault, and tests payment, replay and revocation. It refuses other chain IDs and never uses the Anvil mnemonic publicly. Testnet smoke uses one account in both owner/agent roles; distinct roles are exercised locally. A successful testnet smoke is not the full two-agent/passkey demo. The dashboard's write controls are deliberately local-only in this release.

Never commit `.local`, environment secrets, or funded production keys. Windows mode bits do not encrypt the local key; use this account only for disposable testnet funds. No real funds are needed.

## Design and evidence

- [Claim audit, competitors, candidate scores, chosen direction](docs/RESEARCH.md)
- [Architecture and threat model](docs/ARCHITECTURE.md)
- [October 4–12 plan and fallback gates](docs/PLAN.md)
- [Bounty map: no qualification claimed yet](docs/BOUNTIES.md)
- [Under-three-minute demo and pitch](docs/DEMO.md)
- [Verification and remaining work](docs/VERIFICATION.md)

The standard session-key/large-action escalation pitch overlaps existing products and hackathon winners. Leash's narrower hypothesis is task-level shared accounting plus exact exceptions with visible adversarial evidence. Customer demand and competitive differentiation remain unvalidated. See sources in the research record rather than claiming this is the first agent budget product.

## Boundaries

The administrator is trusted and can withdraw. An agent can still waste its permitted budget on approved recipients. Revocation only takes effect when mined. A fixed-day cap permits boundary bursts; it is not a rolling 24-hour window. Gas is paid by agent keys and is outside vault spend accounting. Owner recovery, ERC20 support, DEX calls, reputation, proof of AI reasoning and proof of service delivery are outside this MVP. Do not send ERC20s to this vault: it has no token recovery path.

No public hosting, production funds, paid services, sponsor enrollment or hackathon submission has been performed.
