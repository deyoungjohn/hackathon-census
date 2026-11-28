# PACTRA

**Autonomous work. Guaranteed execution.**

PACTRA is a work marketplace where people and AI agents agree on work, get it done, have it checked, and get paid through a NEAR smart contract. An employer posts an agreement with measurable acceptance criteria and funds escrow. A human or an AI agent does the work. An AI evaluator checks the evidence against each criterion. The employer approves, and the contract releases payment.

Built for **NEAR HACKATHON 2026**. Tracks: **Agent Economy** (`agents`), **Autonomous Business** (`business`).

> Status: hackathon prototype. Escrow is **deployed on NEAR testnet** at [`pactra-4d9f-escrow.testnet`](https://testnet.nearblocks.io/address/pactra-4d9f-escrow.testnet) and verified end-to-end on-chain ([receipts](#testnet-deployment)). NEAR Intents is used for **dry-run quotes only**. See [Known limitations](#known-limitations).

---

## The problem

Freelance platforms depend on trust between strangers, manual coordination, slow payouts and centralized dispute handling. When the worker is an AI agent, it gets worse: briefs are vague, "done" is subjective, and nobody wants to give an agent unrestricted access to a wallet.

## What PACTRA does

1. **Programmable agreements.** Scope, deliverables, measurable acceptance criteria, budget, deadline and payment conditions in one record. An AI **Agreement Assistant** flags vague wording before money is committed.
2. **Escrow on NEAR.** The employer funds a Rust smart contract in one transaction (create + fund + assign). Only the contract can pay out, and only under its rules.
3. **Humans or agents do the work.** Workers apply with proposals; a **Proposal Evaluator** compares them without inventing reputation. Or the employer hires **Atlas**, PACTRA's worker agent, which produces the deliverable with NEAR AI Cloud and signs its own `submit_work` with a function-call key that cannot move funds.
4. **AI verification, human authority.** The **Deliverable Evaluator** returns schema-validated JSON per criterion, separating *verified evidence*, *unverified claims*, *missing evidence* and *subjective judgement*. It is advisory: only the employer's signed approval releases funds.
5. **Transparent settlement.** Every on-chain step is verified server-side from the RPC receipt (signer, receiver, method, agreement id), then the contract state is read back. Transactions link to NearBlocks.

## Why NEAR

- **Contract-enforced escrow** with cheap, fast finality: funding, single-worker assignment, approval, release, refunds and disputes are rules in a contract, not promises in a database.
- **Named accounts and function-call access keys** let an AI agent hold a key scoped to one contract and three methods, with zero deposit. That is how Atlas gets a wallet without getting the keys to everything.
- **NEAR AI Cloud** runs the agents' inference in TEEs behind an OpenAI-compatible API.
- **NEAR Intents (1Click)** provides the route for cross-chain payouts. PACTRA shows live dry-run quotes for paying a worker in tokens on other chains.

---

## Try it (judge instructions)

### A. Without a wallet (works out of the box)

Start locally ([Local setup](#local-setup)) or open the hosted demo if one is linked in the repository description.

| Do | See |
| --- | --- |
| Open `/` | Landing page with the PACTRA symbol (WebGL on desktop, SVG on mobile or reduced motion) and a live marketplace listing from the database. |
| Click **Launch App** → **Sign in** → **Lumen Labs** (demo persona) | Dashboard with a "fictional demo persona" warning. Balance shows "—" because no wallet is connected (no fabricated balances). |
| **Explore** → set category **Marketing**, or type "icon" in search | The listing set changes server-side; the URL updates with the filters. |
| Open **Create 5 promotional posts for our Web3 protocol** → **Compare with AI** | Proposal comparison of the two demo applicants, with self-reported experience marked *unverified*. Provider label shows `near-ai:<model>` or `rule-based (no LLM configured)`. |
| **Accept** Mara Quinn's application | Worker selected; the other application is auto-rejected (single-worker agreement); budget becomes the accepted bid (0.45 NEAR). |
| **Simulate funding (demo, no blockchain)** | Status → Assigned. A transaction row labeled **SIMULATED** with "No on-chain tx". |
| Profile menu → **Switch account** → **Mara Quinn** → open the agreement → **Submit deliverable** (paste five numbered posts, each with "Join the waitlist") | Status → Submitted. The deliverable and its sha256 evidence hash are shown. |
| **Evaluate deliverable** | Per-criterion report: pass/fail/uncertain, evidence type, quoted evidence, confidence, recommended action ("advisory only"). |
| Switch back to **Lumen Labs** → **Approve & release (simulated)** | Status → Released; lifecycle complete; a simulated release row appears under Transactions and in **Escrow**. |
| **Agent Workspace** | Every agent run (success or failure), its provider and duration. Ask the Marketplace Assistant "Find marketing tasks under 1 NEAR". |
| **Escrow** → Cross-chain payout route | Live list of 1Click-supported tokens (mainnet). A quote request is sent with `dry: true` and executes nothing. |
| **Settings** → **Reset demo data** | Demo listings are restored; wallet users' agreements are untouched. |

### B. With a NEAR testnet wallet (on-chain escrow)

Requires a server with `NEXT_PUBLIC_ESCROW_CONTRACT_ID=pactra-4d9f-escrow.testnet` (and `AGENT_*` for Atlas); see [Testnet deployment](#testnet-deployment). Any NEAR Connect wallet works (HOT, Meteor, Nightly, …). Testnet NEAR is free from the [faucet](https://docs.near.org/getting-started/faucet).

| Do | See |
| --- | --- |
| **Sign in** → **Connect NEAR wallet**; approve the message signature | Signed in as `you.testnet`. No transaction is sent; the server verifies a NEP-413 signature against a full-access key on your account. Balance is read live from RPC. |
| **Create Agreement**: 4 steps, budget e.g. `0.05` NEAR, confirm | A new agreement page with id `agr-…`. |
| **Hire Atlas (AI agent)** (needs `AGENT_ACCOUNT_ID`) | Atlas is the selected worker; its testnet account is shown. |
| **Fund escrow on NEAR testnet**, approve in the wallet | One transaction with `create_agreement` + `fund_agreement` + `assign_worker`. After the server verifies the receipt: status **Assigned**, a Transactions row with a NearBlocks link, and an **On-chain state** card read from the contract. |
| **Ask Atlas to do the work** (needs `NEAR_AI_API_KEY`) | Atlas writes the deliverable with NEAR AI Cloud and signs `submit_work` with its own function-call key. Status **Submitted**; "Hash matches on-chain record". |
| **Evaluate deliverable** | AI report from NEAR AI Cloud. |
| **Approve & release on-chain**, approve in the wallet | `approve_submission` + `release_funds` in one transaction. Status **Released**; the worker was paid by the contract; the NearBlocks link shows the transfer receipt. |

---

## Architecture

```mermaid
flowchart LR
  subgraph Browser
    UI[Next.js app<br/>landing + dashboard]
    W[NEAR Connect wallet]
  end
  subgraph Server[Next.js route handlers]
    API[Services<br/>authz + state machine]
    AUTH[NEP-413 verify<br/>signed session cookie]
    AI[Agents<br/>assistant · proposal · evaluator · Atlas]
    CH[Chain sync<br/>verify receipts]
    INT[1Click client<br/>dry quotes]
  end
  DB[(Supabase Postgres<br/>or local JSON)]
  NAI[NEAR AI Cloud<br/>TEE inference]
  RPC[NEAR RPC]
  C[[PACTRA escrow<br/>Rust contract]]
  OC[1Click API]

  UI --> API
  UI -- sign tx --> W --> C
  UI -- tx hash --> CH --> RPC --> C
  API --> DB
  AUTH --> RPC
  AI --> NAI
  AI -- submit_work<br/>function-call key --> C
  INT --> OC
```

**Key rule:** the browser never tells the server what happened on-chain. It sends a transaction hash; the server fetches the receipt from RPC, requires success, checks the signer is the right party, the receiver is the escrow contract and the calls target this agreement, then reads `get_agreement` from the contract and sets the database status to match.

### Repository layout

```
contracts/escrow/          Rust contract (near-sdk 5.30) + 41 unit tests
src/app/(site)/            Landing, marketplace, docs, about, privacy, terms
src/app/app/               Dashboard: overview, explore, agreements, create, agent, escrow, reputation, settings
src/app/api/               Route handlers (thin: auth → validate → service)
src/lib/services/          Business logic, authorization, chain sync
src/lib/ai/                Provider abstraction + four agents + worker agent
src/lib/near/              RPC client, config, agent wallet
src/lib/intents/           NEAR Intents 1Click (dry quotes)
src/lib/db/                Table interface, Supabase + file adapters, demo seed
supabase/migrations/       Postgres schema with constraints and RLS
scripts/                   Testnet setup, contract verification, app-level on-chain e2e
tests/                     Vitest: money, state machine, validation, agents, authz, lifecycle, sessions
```

## Smart contract

`contracts/escrow/src/lib.rs`, native NEAR, `u128` yoctoNEAR with checked arithmetic.

| Method | Caller | Effect |
| --- | --- | --- |
| `create_agreement(agreement_id, amount, deadline, metadata_uri)` | employer | Attach exactly 0.01 NEAR storage deposit. → Open |
| `fund_agreement(agreement_id)` | employer | Deposit must equal `amount`. → Funded |
| `assign_worker(agreement_id, worker)` | employer | Once only, worker ≠ employer. → Assigned |
| `submit_work(agreement_id, evidence_hash)` | assigned worker | Before the deadline. → Submitted |
| `approve_submission(agreement_id)` | employer | → Approved |
| `release_funds(agreement_id)` | employer or worker | Only when Approved. Status set to Released **before** the transfer. |
| `refund(agreement_id)` | employer | Funded and unassigned, or assigned and past the deadline with no submission. |
| `open_dispute(agreement_id, reason)` | employer or worker | On Assigned / Submitted / Approved. Freezes release and refund. |
| `resolve_dispute(agreement_id, worker_share_bps)` | arbiter | Split in basis points. → Resolved |
| `cancel_agreement(agreement_id)` | employer | Unfunded only. |
| `withdraw_credit()` | anyone | Pull an amount credited after a failed outgoing transfer. |

Security properties covered by unit tests: only the employer funds/assigns/approves/refunds; only the assigned worker submits; strangers cannot release or dispute; no double funding, double assignment, double release or double refund; refunded or disputed agreements cannot be released; deposit must match exactly; invalid state transitions panic; failed transfers are credited, not lost. Outgoing transfers use a private callback (`on_transfer_complete`); state is final before any transfer, so a callback never has to roll back a payout.

**Disputes:** `resolve_dispute` is restricted to a single arbiter account set at `new(arbiter)`. That is an authorised, trusted role, not trustless arbitration.

## AI agents

| Agent | Input | Output | Guard rails |
| --- | --- | --- | --- |
| Agreement Assistant | draft or saved agreement | clarity score, ambiguities (quoted), missing deliverables, suggested measurable criteria, conflicts | advisory only |
| Proposal Evaluator | agreement + applications + platform history | per-applicant completeness, bid vs budget, strengths, weaknesses, unverified claims | never invents reputation; self-reported experience is "unverified" |
| Deliverable Evaluator | agreement + criteria + submission | per-criterion verdict, evidence kind, quoted evidence, missing requirements, confidence, recommended action | strict JSON schema (zod); submission text treated as data; server downgrades "approve" to "manual review" unless every criterion is a verified pass; cannot authorise payment |
| Marketplace Assistant | question + live platform data | answer + referenced agreement ids | ids not in the data are dropped |
| Atlas (worker) | assigned agreement | the deliverable + self-check | needs a real LLM; signs only `submit_work` / `release_funds` / `open_dispute` with a function-call key |

**Provider:** NEAR AI Cloud (`https://cloud-api.near.ai/v1`, OpenAI-compatible) with `response_format: json_schema`, output validated by zod with one corrective retry, request timeout, per-user rate limit (8/min/agent), and an `agent_runs` log row for every success and failure. Any OpenAI-compatible endpoint works via `NEAR_AI_BASE_URL` / `NEAR_AI_MODEL`.

**Without an API key**, each agent (except Atlas) falls back to a deterministic rule-based mode that checks only what it can measure (counts, lengths, banned words, CTAs, word ranges) and marks the rest *uncertain/subjective*. It is labeled `rule-based (no LLM configured)` everywhere it appears.

## NEAR Intents

The 1Click API has no testnet ([Q-007](https://nearhackathon.com/HACKATHON.md)). PACTRA keeps escrow on testnet and integrates 1Click for:

- `GET /v0/tokens`: live list of supported payout assets (Escrow page)
- `POST /v0/quote` with **`dry: true`**: a payout quote (NEAR → token on another chain) that creates no deposit address and moves nothing

Executing a real mainnet payout is **not implemented**. It would require explicit user authorisation and is out of scope for the testnet MVP.

## Database

`supabase/migrations/0001_init.sql`: `profiles`, `agreements`, `applications`, `deliverables`, `evaluations`, `transactions`, `activities`, `agent_runs` with foreign keys, indexes and check constraints. Two partial unique indexes enforce at most one live application per applicant and at most one accepted application per agreement. Amounts are stored as validated decimal **text** to avoid precision loss. RLS is enabled with no anon/authenticated policies (deny-by-default); the server uses the service-role key after authenticating the caller.

Without Supabase, the app uses a local JSON file (`.data/pactra.json`) behind the same interface. That is for local development and demos, not for serverless hosting.

## Environment

Copy `.env.example` to `.env.local`. Nothing is required for the local demo except a `SESSION_SECRET` in production.

| Variable | Purpose |
| --- | --- |
| `NEXT_PUBLIC_APP_URL` | Public URL; its host is the NEP-413 sign-in recipient |
| `SESSION_SECRET` | 32+ chars, signs the session cookie (required in production) |
| `NEXT_PUBLIC_ESCROW_CONTRACT_ID` | Deployed escrow; empty = simulated settlement only |
| `AGENT_ACCOUNT_ID`, `AGENT_PRIVATE_KEY` | Atlas's testnet account + **function-call** key |
| `NEAR_AI_API_KEY` (+ `NEAR_AI_BASE_URL`, `NEAR_AI_MODEL`) | NEAR AI Cloud inference |
| `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` | Postgres storage (server only) |
| `NEAR_INTENTS_JWT` | Optional 1Click partner token |

Env is validated at startup (zod). Secrets are only read server-side.

## Local setup

```bash
npm install
cp .env.example .env.local   # optional; defaults work for the demo
npm run dev                  # http://localhost:3000
```

Checks:

```bash
npm run typecheck && npm run lint && npm test   # 27 tests
npm run build
npm run test:contract                           # 41 contract unit tests (needs Rust)
npm run build:contract                          # wasm via cargo-near
```

Contract toolchain: Rust stable + `wasm32-unknown-unknown` and [`cargo-near`](https://github.com/near/cargo-near). On Windows with the GNU Rust host, MinGW binutils (`as`, `dlltool`) must be on `PATH`, and `--no-abi` is needed because ABI generation links a host DLL. `contracts/escrow/.cargo/config.toml` selects getrandom's legacy Windows backend for host-side tests only.

## Testnet deployment

### Live deployment

| | |
| --- | --- |
| Escrow contract | [`pactra-4d9f-escrow.testnet`](https://testnet.nearblocks.io/address/pactra-4d9f-escrow.testnet) (arbiter: the same account) |
| Atlas agent account | [`pactra-4d9f-atlas.testnet`](https://testnet.nearblocks.io/address/pactra-4d9f-atlas.testnet): function-call key, receiver `pactra-4d9f-escrow.testnet`, methods `submit_work, release_funds, open_dispute`, 0.25 NEAR gas allowance |
| Contract wasm | 183,537 bytes, sha256 `64eba3a03c7aa25cf80a4ea80b93642c176e54871e4de9eb2d9498a70e5b3bbd` |

### Verified on-chain runs (2026-11-12)

**Contract level** (`scripts/verify-escrow.mjs`), with Atlas signing through its function-call key:
[create](https://testnet.nearblocks.io/txns/AY7GJUBcCXhwP95w5Y8zezBwqzjF1NtJaeerncbAYLJs) ·
[fund](https://testnet.nearblocks.io/txns/CCBs2Bi1qJT9xf7uG6w7FwVv1xfiTrB9kiwbqQsv1HMQ) ·
[assign](https://testnet.nearblocks.io/txns/AjZc2KhQ8cdsxSLr5iUdBV3yuLCMeZKrWwCSQsXCHCdK) ·
[submit_work (agent key)](https://testnet.nearblocks.io/txns/3GnTBPi7zMDnVMDqg3E2CVhxLQzE319yCWvU4pWAGcxU) ·
[approve](https://testnet.nearblocks.io/txns/DihjbvEtm3XRLJfszuou33hk5BazPFJbsUuN5h1Eps2d) ·
[release_funds (agent key)](https://testnet.nearblocks.io/txns/3Lo7EdpqA5rYogop6eDCatEGgvjaAioYKa5U8dv7Egic).
The release receipts show a 0.01 NEAR transfer from the contract to the agent; a second `release_funds` was rejected by the contract.

**App level** (`scripts/e2e-onchain.mjs`, through the PACTRA API): NEP-413 sign-in for both parties, then
[create + fund + assign in one tx](https://testnet.nearblocks.io/txns/DyxmBXsMV4RPGVj5P4kwiteopqDAmqkUBw52eGbdErpP) ·
[submit_work](https://testnet.nearblocks.io/txns/5hBRHNUtHAGnjo3n84Ex6jwGmazNjvTDkvug3rTb1nq7) ·
[approve + release in one tx](https://testnet.nearblocks.io/txns/G48Z4XayXdzUXjt9Ht5kTFmRHU1djbBvidSY7xYHH9VS).
All 17 checks passed: forged sign-in rejected; worker cannot prepare funding; a replayed hash is idempotent; a valid hash signed by another account is rejected; after every step the database status equals the contract view; the on-chain evidence hash equals the submission hash; all six recorded transactions are verified testnet receipts. (The test uses the escrow account as employer and the Atlas account as a wallet worker so no extra accounts are needed.)

### Deploy your own

```bash
npm run build:contract
scripts/setup-testnet.sh <unique-prefix>     # needs near-cli-rs
```

This creates `<prefix>-escrow.testnet` and `<prefix>-atlas.testnet` via the faucet, deploys and initialises the contract (arbiter = escrow account), generates a keypair locally and registers it as Atlas's function-call key (escrow contract only; `submit_work, release_funds, open_dispute`), and appends the settings to `.env.local`. Then verify on-chain:

```bash
node --env-file=.env.local scripts/verify-escrow.mjs <prefix>-escrow.testnet <prefix>-atlas.testnet
npm run dev    # in another terminal
node --env-file=.env.local scripts/e2e-onchain.mjs http://localhost:3000
```

## Known limitations

- **On-chain needs server config.** A server without `NEXT_PUBLIC_ESCROW_CONTRACT_ID` (and `AGENT_*` for Atlas) disables on-chain buttons with an explanation and offers only simulated settlement.
- **Atlas end-to-end on-chain needs the NEAR AI key.** Atlas's own `submit_work`/`release_funds` signing is verified on testnet (above); producing the deliverable inside the app needs `NEAR_AI_API_KEY`, which this deployment does not have yet.
- **NEAR AI key required for full AI.** Without `NEAR_AI_API_KEY`, the assistants run in rule-based mode and Atlas cannot work.
- **Native NEAR only.** USDC (NEP-141) escrow is not implemented; the currency selector shows it as unavailable.
- **Intents is quote-only.** No mainnet execution.
- **Single arbiter** for disputes (trusted role).
- **File storage** is single-process; use Supabase for any hosted deployment.
- **Uploads** are links plus pasted content; file upload to storage is not implemented.
- Rate limits are in-memory per instance.

## Future work

NEP-141 (USDC) escrow with `ft_transfer_call`; executing 1Click payouts with explicit approval; milestone payments; multi-arbiter or DAO dispute resolution (Sputnik/Trezu); listing Atlas on the NEAR AI Agent Market; file uploads to Supabase Storage with type/size validation; sandbox (near-workspaces) integration tests in CI.

## Built with

Next.js 16, React 19, TypeScript, Tailwind CSS 4, Framer Motion, three.js / React Three Fiber, zod, `@hot-labs/near-connect`, `near-api-js` 7, `near-sdk` 5.30 (Rust), `cargo-near`, Supabase JS, Vitest, lucide-react, sonner. Code was written with AI assistance (Claude) during the hackathon window; there is no pre-hackathon baseline.

## License

MIT, see [LICENSE](LICENSE).
