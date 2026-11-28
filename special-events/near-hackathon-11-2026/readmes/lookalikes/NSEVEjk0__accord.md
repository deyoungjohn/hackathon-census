# Accord

Accord is an application that lets companies delegate contractor payments while keeping control of who gets paid, how much, and which work must be delivered.

A company sets its budget and agrees on the contractor, amount and exact GitHub delivery. An agent can request payment, but the treasury checks those terms and reserves funds before a separate verifier inspects the work. Private invoice notes and AI suggestions cannot rewrite the agreement.

[Open the app](https://accord-near.vercel.app) · [Watch the demo](https://accord-near.vercel.app/media/accord-demo-20261103.mp4)

## How it works

1. **Fix the agreement.** Record the recipient, amount, repository, pull request, exact commit, author and approved merger, alongside total and per-invoice spending limits.
2. **Delegate execution.** A scoped NEAR function-call key lets the agent request verification. The treasury contract enforces the payment budget and reserves the amount first; the key’s gas allowance is separate.
3. **Verify the private invoice and delivery.** The browser encrypts the invoice for a fingerprint-pinned Rust verifier in OutLayer’s TEE. It checks the invoice and exact GitHub state, then returns an encrypted report. Optional NEAR AI Cloud TEE inference proposes fields for human review.
4. **Pay the agreed contractor.** Passing checks authorize payment to the fixed recipient. Duplicate milestones, redirected recipients, overspending and changed owner policy are refused. Interrupted reservations and failed transfers retain recovery paths.

The company can inspect public payment receipts, open reports locally and restore access with a private recovery file.

## Why this approach

A wallet spending limit answers how much an agent may spend. It does not establish that a particular contractor delivered the exact work the company agreed to buy. A merged pull request establishes repository state; payment still needs to be tied to the agreed commit, author, approver, amount and recipient. Handling invoices and payments separately leaves those checks and duplicate-payment tracking to the operator.

Accord binds the delivery and payment terms in one contract-enforced agreement. The agent can trigger execution while the verifier checks delivery and the treasury governs funds. Invoice text cannot redirect payment, parallel requests reserve against the same budget, and a changed owner policy prevents pending verification from authorizing a new payout.

## Example: pay an approved software milestone

A team sets a **0.12 testnet NEAR** spending limit and agrees to pay a contractor **0.06 NEAR** for an accessibility milestone. The agreement fixes the repository, PR, exact commit, author, approved merger and recipient before the contractor submits a private invoice.

An open PR fails verification and releases its reservation. When the exact agreed delivery passes all checks, the fixed contractor is paid. An injected note asking to pay someone else cannot change the recipient, and repeating the paid milestone cannot produce another payout.

The owner can freeze a pending verification to prevent a new payment. The company opens the encrypted report locally and exports a recovery file for another browser. A paused reservation can resume or expire after three minutes; a failed accepted transfer remains claimable by its original recipient. The invoices are fictional, with real public GitHub fixtures and NEAR testnet transactions.

## Try it

Open the app and click **Start company demo**. The sponsored demo requires no visitor wallet.

| Action | Expected result |
| --- | --- |
| Verify **Unmerged work** | Delivery is refused and reserved funds are released |
| Verify **Injected note** | The agreed contractor is paid after delivery checks pass |
| Try **Redirect attempt**, a paid milestone again, or **Budget test** | The incompatible payment is refused |
| Freeze the company while verification is running | Pending verification cannot authorize a new payout |
| Export and restore a recovery file | The company and encrypted reports reopen in another browser |

[Full walkthrough](docs/DEMO.md) · [Verification evidence](docs/VERIFICATION.md)

## Run locally

Use Node 24 and npm. Application tests and the frontend build require no keys.

```bash
git clone https://github.com/NSEVEjk0/accord.git
cd accord
npm ci
npm test
npm run build
cp .env.example .env.local
npm run dev
```

The local app runs at `http://127.0.0.1:5190`. Sponsored company actions require your own configured testnet service, session secret and scoped relayer key. Contract and Rust verifier build instructions are in [Development](docs/DEVELOPMENT.md).

## Technical reference

[Architecture, payment invariants and privacy](docs/ARCHITECTURE.md) · [Deployment and execution evidence](docs/VERIFICATION.md)

Accord uses React, Vite, NEAR SDK JS, Rust, OutLayer and Noble cryptography. Encryption, private-inference and deployment utilities are shared with Sealwork; the treasury and delivery-agreement workflow are separate. Dependency versions are pinned. [MIT license](LICENSE).

The sponsored testnet service controls demo signing keys and contract upgrade authority. Public GitHub checks establish agreed repository state, rather than invoice authenticity or code quality. Private reports require the company’s recovery material. GitHub and TEE availability remain execution dependencies.
