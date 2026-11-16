# Memory Passport

Scoped, revocable context sharing between AI tools. Primary Metropolis entry: **Trust, Identity & AI Infrastructure**.

[Live prototype](https://hackathon.pocketplay.win/monad/memory-passport/)

## Run

Requires Node.js 22 and npm.

```sh
npm ci
npm run dev
```

Open `http://127.0.0.1:4310/monad/memory-passport/`. The local server binds only to loopback. Do not expose its test signing interface publicly. The hosted demo uses a separate visitor isolation gateway.

```sh
npm test
npm run prepare:testnet
```

The preparation command compiles contracts and checks the network; it does **not** deploy.

## Demonstration

1. Select fields, leaving the synthetic private note unchecked.
2. Create a grant for the travel planner with purpose, expiry, and read limit.
3. Read a packet; inspect the filtered fields and receipt.
4. Try the wrong purpose; the request fails.
5. Revoke the grant; a subsequent read is denied.

The last successful packet remains visible. Revocation cannot erase data already delivered.

## Implementation

`contracts/MemoryPassport.sol` enforces grants, caller, purpose identifier, expiry and read allowance. `shared/engine.mjs` runs real transactions on an isolated Ganache EVM and implements the synthetic data gateway. `apps/memory-passport/` provides the UI and signer SDK. `tests/` covers contract and SDK behavior.

The shared laboratory also contains DepthGuard, Gather and Relay experiments because the current compiler, engine and test harness are shared. They are **not additional entries** in this submission.

## Boundaries

- Local EVM and valueless assets; interactive lab runs locally; a separate network experiment is deployed to Monad Testnet.
- Synthetic profile and deterministic example tools; no live LLM or private user data.
- The gateway enforces field filtering and remains a trust boundary.
- Purpose-string matching does not prove actual downstream use.
- Receipts bind authorization and packet hashes; they do not prove deletion or confidentiality.
- Production tool identity and encrypted storage remain next steps.
- No customer traction, production security audit, or performance improvement is claimed.

## Existing work and AI assistance

Memory retrieval, access control and provenance have existing solutions. We explore shared grant and receipt semantics, not the invention of those primitives. See [Mem0](https://docs.mem0.ai/open-source/features/overview), [Lit](https://datil.developer.litprotocol.com/sdk/access-control/quick-start), and [Reclaim](https://docs.reclaimprotocol.org/).

OpenAI Codex assisted research, code, tests, interface and documentation. See [AI disclosure](docs/ai-usage.md). The prototype was created during the September 2026 event period. Third-party packages retain their licenses.

## Recorded Monad Testnet proof

Contract: `0x2a19Bcf897552D46f3f765c7f7278ff35E4Cd0B1`, chain 10143. See [deployment and execution receipts](evidence/memory-passport-testnet.json). The deployed contract completed grant, authorized read, wrong-purpose rejection, revocation, and rejection of a subsequent read. Rejection reasons were independently checked using historical eth_call. The public interactive lab continues to use isolated local state. The recorded testnet experiment is separate, not a claim that the interactive page now uses public-chain signing.

## Submission media

[Product demo video](https://www.youtube.com/watch?v=8WCclQb-DUg) · [Founder pitch](https://www.youtube.com/watch?v=XsyOAJQjI7Y) · [Testnet proof](https://hackathon.pocketplay.win/proofs/memory-passport/)

English synthetic narration, real product recordings, no burned-in subtitles. AI assistance and prototype boundaries are disclosed.
