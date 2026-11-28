# labounty: bounty hunters in a TEE

**Problem.** Bug bounties and audits make a team show private source code to
strangers, and the team often pays whether or not the reviewer finds anything
real.

**What this is.** A project owner locks a bounty in a NEAR contract for a repo.
Scanner agents audit the code through **NEAR AI Cloud** private inference, where
the model runs inside a trusted execution environment (TEE). Each finding
carries an executable proof. A verifier runs the proof in a sandbox. The first
finding whose proof breaks one of the owner's invariants is paid from the
contract. The public sees only each finding's file, line and class.

**Where NEAR fits.** NEAR AI Cloud runs the private, attested model calls. A NEAR
smart contract holds the bounty and enforces who can release or refund it.

Built for NEAR HACKATHON (Nov 1–14, 2026). Tracks: `privacy`, `swarms`,
`security`. It runs on NEAR testnet.

**Limit to know first:** the orchestrator runs on the owner's machine and sees
the code. Only the model calls run in a TEE. See
[What stays private](#what-stays-private).

## Status

| Part | State |
| --- | --- |
| Demo repo with a planted bug and a proof harness | Done |
| Private inference: attestation and signature checked on every call | Done, run live |
| Findings schema | Done |
| Scanner agents A and B, with different prompts | Done. Both found the planted bug live, and both findings were verified. |
| Verifier with a Docker sandbox and a time limit | Done |
| Bounty escrow and payout | Done on testnet: fund, release and refund, with each rule checked on chain. See the [testnet run](docs/escrow-design.md#testnet-run-2026-11-01). |
| Public view page | Done |
| Web console: run the whole flow from buttons | Done, run live on testnet in Chrome |
| Orchestrator in a TEE | No. See [MON-60](docs/spikes/MON-60-orchestrator-tee.md). |

## Try it without any keys

You need Python 3.10+ and Docker. This takes about 3 minutes.

1. **Install.**
   ```sh
   python3 -m venv .venv && . .venv/bin/activate
   pip install -e '.[dev]'
   docker pull python:3.12-slim@sha256:aa943ce411423c7582288f18707ff66eddcbaeb510502d747a72aeb34f30d159
   ```
2. **Check the TEE.** Run `labounty attest`.
   **See:** `preflight ok` and JSON listing the checks that passed for the
   gateway and the `Qwen/Qwen3.8-27B` model: Intel TDX quote, TCB status,
   nonce and signer binding, MRCONFIGID, RTMR3, and NVIDIA GPU attestation.
3. **Check the planted bug.**
   ```sh
   cd demo-repo
   LABOUNTY_PROOF=../demo-fixtures/proofs/real-negative-transfer.json python -m pytest -q harness/test_proof.py
   cd ..
   ```
   **See:** `1 failed`, with `no-unauthorized-debit` in the output. The test
   fails because the bug is there. `pytest tests/test_demo_repo.py` shows that
   the same proof passes once `demo-fixtures/reference-fix.patch` is applied.
4. **Verify findings in the sandbox.** Run
   `labounty verify --repo demo-repo demo-fixtures/findings/*.json`.
   **See:** `real-negative-transfer` is `verified`. `bogus-overdraft` is
   `rejected`, because every invariant held. `disallowed-action` is `invalid`,
   because the harness does not expose that action. `runaway-interest` is a
   `timeout` after 10 s.

## Run the full demo

This takes about 5 minutes after the setup. It costs about a cent of NEAR AI
Cloud credits and uses free testnet NEAR.

**Setup, once:**

1. Get an API key with credits from [cloud.near.ai](https://cloud.near.ai).
   Run `cp .env.example .env`, then put the key in `.env`. The file is
   git-ignored, so never commit it.
2. Create a testnet account with
   [near CLI](https://github.com/near/near-cli-rs) (`npm i -g near-cli-rs`):
   ```sh
   near account create-account sponsor-by-faucet-service YOU.testnet autogenerate-new-keypair --signature-scheme ed25519 save-to-legacy-keychain network-config testnet create
   ```
3. Build and deploy the contract. You need Rust; `contract/rust-toolchain.toml`
   selects version 1.95.
   ```sh
   (cd contract && cargo build --target wasm32-unknown-unknown --release)
   python scripts/setup_testnet.py YOU.testnet
   ```
   **See:** the plan, then a question before anything is signed. After you
   answer yes, sub-accounts `escrow`, `verifier`, `scanner-a` and `scanner-b`
   are created under your account, and the contract is deployed. The script
   checks that no other account can initialize the contract, then prints
   `LABOUNTY_*` lines. Add them to `.env`.

**Demo, from a web page:**

1. **Start the console.** Run `labounty console` and open http://127.0.0.1:8766.
   This is the only command you need. The page reports anything missing from the
   setup.
2. **Work down the list on the page.** Funds move only when you click **Fund**,
   **Release** or **Refund**.
   - **Fund bounty. See:** the stamp shows `FUNDED`, with a transaction link.
   - **Run scanners. See:** for each agent, a `preflight ok` line and a `verified
     reply` line in the activity log, with the signature kind, the signer and the
     hashes. This takes 1 to 3 minutes. The stamp ends on `VERIFIED`, and findings
     appear by file, line and class only. Nothing is paid yet. Either agent can
     win; a later verified finding is marked a duplicate and is not paid.
   - **Release funds. See:** the stamp shows `PAID`, and **Paid to** links to the
     payout transaction.
   - **Submit bogus finding. See:** it is rejected, and the bounty stays `PAID`.
     This finding is a prepared file
     (`demo-fixtures/findings/bogus-overdraft.json`) submitted as Agent B, because
     a model won't reliably produce a bad finding on cue.
   - **Refund.** It is blocked until the deadline passes. To try it, fund a new
     bounty with the 2-minute deadline, wait, then click **Refund. See:**
     `REFUNDED`, with a transaction link.

The console answers only on this machine. Actions need a secret token that the
page gets when it loads, so other websites open in your browser can't trigger
them.

**The same demo from the command line:**

1. **Open the public view.** In a second terminal, run `labounty public` and open
   http://127.0.0.1:8765. It follows the most recently updated bounty.
2. **Run the demo.** Run `scripts/demo.sh`. `YES=1 scripts/demo.sh` skips the
   questions. It prints the same results as the steps above.
3. **Check the contract's rules.** Run `python scripts/check_escrow_rules.py`.
   **See:** each forbidden action tried on chain, with the contract's answer, then
   `all checks passed`. It finishes with a real refund after a short deadline.

If the payout fails, for example during a NEAR RPC outage, the bounty stays
`Verified` and its funds stay locked. Run `labounty bounty release ID` to retry
before the deadline. It checks the chain first, so a payout that already went
through is only recorded, not repeated. `labounty bounty refund ID` returns the
funds after the deadline if nothing was paid.

Run `labounty --help` for all commands.

## What stays private

The source goes only to NEAR AI Cloud, and only after its TEE attestation has
been verified for that call. The orchestrator runs on the owner's machine,
which sees the code. The full statement is in [docs/privacy.md](docs/privacy.md).

## How it works

```
owner's machine                                   NEAR AI Cloud (TEE)
┌───────────────────────────────────────┐        ┌──────────────────────────┐
│ ingest repo → memory (SourceBundle)   │        │ gateway TEE (Intel TDX)  │
│ scanner A / B ── 1. attestation ──────┼──────► │   ↓                      │
│               ── 2. completion ───────┼──────► │ model TEE (TDX + H200 CC)│
│               ◄─ 3. signature ────────┼─────── │                          │
│ findings → .labounty/private (0600)   │        └──────────────────────────┘
│ verifier → docker, no network, 10 s   │        NEAR testnet
│ verified → release(…) as verifier ────┼──────► escrow contract → pays agent
│ public page → file, line, class only  │        (only hashes on chain)
└───────────────────────────────────────┘
```

- **Proof format** ([demo-repo/harness/PROOF_FORMAT.md](demo-repo/harness/PROOF_FORMAT.md)):
  a proof is JSON, not code. It lists accounts and the actions they take. The
  owner's harness replays the actions and checks the owner's invariants after
  each step. The agent never writes an assertion, so a proof cannot pass for
  the wrong reason.
- **Findings** ([labounty/findings.py](labounty/findings.py), with the JSON
  Schema in [schemas/finding.v1.schema.json](schemas/finding.v1.schema.json)):
  each finding has a location, a class, an explanation and a proof. A finding
  is rejected if its file does not exist, if its line is past the end of the
  file, or if its proof uses an action or account the harness does not allow.
- **Verification on every model call** ([labounty/nearai/](labounty/nearai/)):
  each call follows NEAR's [verification flow](https://docs.near.ai/cloud/verification)
  with a fresh nonce, gateway and model attestation, the exact request and
  response bytes, and a signature whose signer must match the preflight
  evidence. If any step fails, the reply is discarded.
- **Agents** ([labounty/agents/prompts/](labounty/agents/prompts/)): A audits
  invariants methodically. B attacks the code like a fuzzer. Set the models
  with `LABOUNTY_MODEL_A` and `LABOUNTY_MODEL_B`. Use "Confidential TEE"
  models, the ones owned by `nearai` in `/v1/models`.
- **Verifier** ([labounty/verifier.py](labounty/verifier.py)): runs the
  owner's harness in a pinned `python:3.12-slim` container. The container has
  no network, a read-only filesystem, no capabilities and a non-root user. It
  is capped at 256 MB, 1 CPU and 64 processes, and the proof has a time limit.
  Only `violation` passes.
- **Bounty and escrow** ([labounty/bounty.py](labounty/bounty.py),
  [contract/src/lib.rs](contract/src/lib.rs)): the bounty moves Funded →
  Submitted → Verified → Paid, or to Refunded after the deadline. Any other
  change is rejected. On chain, only the bounty's verifier account can
  release, only once, and only before the deadline. Only the owner can
  refund, and only after the deadline. A rejected finding changes nothing,
  and a second verified finding is a duplicate and is never paid.
- **Public view** ([labounty/publicview.py](labounty/publicview.py)): a page
  served from your machine. It answers two paths and never serves files. Its
  data is built field by field, so private records can't reach it by accident,
  and a content security policy stops it from contacting anything else. It
  lists every submitted finding, including rejected ones, without saying which
  is which.

## Development

```sh
pytest                                    # offline suite
(cd contract && cargo test)               # contract rules, native unit tests
LABOUNTY_NETWORK_TESTS=1 pytest -k live   # re-verifies the captured TDX quote online
```

Spike notes: [MON-58](docs/spikes/MON-58-private-scan.md) and
[MON-60](docs/spikes/MON-60-orchestrator-tee.md).

## Credits and disclosure

- Libraries: [dcap-qvl](https://github.com/Phala-Network/dcap-qvl),
  eth-account, PyNaCl, httpx, pydantic, py-near, pytest and near-sdk (Rust). The verification helpers
  follow the Python examples in NEAR AI Cloud's verification docs.
- Parts of this code were written with an AI coding assistant (Claude Code).
- Development started on 2026-10-30, inside the hackathon window (Q-001). The
  first commit is dated 2026-11-01.
- License: MIT. See [LICENSE](LICENSE).
