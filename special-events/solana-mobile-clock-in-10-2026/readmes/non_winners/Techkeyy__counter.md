# Counter

Counter is a social challenge app for turning an opinion, prediction, or
friendly rivalry into an agreed 1v1 challenge. Friends and communities can
post Takes, challenge one another, agree on the terms and test stakes, settle
the result, and keep a receipt of what happened.

The owner-tested Android release is available now:

**[Download Counter v1.0.0 for Android](https://github.com/Techkeyy/counter/releases/download/v1.0.0/counter-android-v1.0.0.apk)** ·
[Release page](https://github.com/Techkeyy/counter/releases/tag/v1.0.0) ·
[SHA-256 manifest](https://github.com/Techkeyy/counter/releases/download/v1.0.0/SHA256SUMS.txt)

All economic examples in this release use Solana Devnet and test cUSD with no
cash value. Counter is about making a social agreement clear and auditable;
it is not a real-money betting product.

**[Live Duel preview](https://counter.103-195-188-198.sslip.io/d/duel_1791556649566_669d3c32)** · **[Live receipt preview](https://counter.103-195-188-198.sslip.io/r/receipt_duel_1791556649566_669d3c32)** · **[Public source](https://github.com/Techkeyy/counter)**

> "We agreed on the terms, so can anyone prove what happened and what I can
> claim?"

Counter is built for people who make predictions, challenges, and friendly
wagers in social spaces but need more than a chat message or an opaque odds
screen. It records the agreement, verifies the on-chain state, and makes the
next safe action visible.

Built for the Solana Mobile CLOCK IN Hackathon 2026.

## How Counter works

1. **Post a Take.** State a proposition, prediction, or challenge in a social
   feed.
2. **Start a rivalry.** Another person accepts the Take or counters the terms,
   including the side, amount, and timing.
3. **Agree and fund.** Both captains lock the same terms. When the Duel uses
   stakes, each participant funds the agreed test cUSD amount from a
   compatible wallet.
4. **Settle the result.** The captains or a supported deterministic resolver
   provide the result after the agreed resolution time.
5. **Claim or refund safely.** A funded winning side can claim its pool share;
   a valid half-funded expiry returns the funded principal. An uncertain
   transaction remains visible and recoverable instead of being retried
   automatically.
6. **Keep the receipt.** Duel detail, Activity, Profile, and public share links
   point to the terms, outcome, and proof for that challenge.

The Android app uses Phantom or another compatible Solana Mobile Wallet Adapter
wallet for authorization and signatures. The on-chain examples use Devnet
test cUSD only and have no cash value.

## Why this exists

Most prediction products optimize for markets, odds, or a single oracle result.
Counter focuses on the social agreement around a claim: who made the Take,
who accepted the challenge, which side each participant chose, what the
authoritative result was, and whether the next action is a payout or a
principal refund.

The differentiator is the complete social-to-settlement path:

~~~text
Take -> Challenge -> Accept or counter -> Stake -> Settle -> Claim or Refund
  \_______________________________________________________________/
                         Receipt with proof
~~~

Counter does not present itself as a trading terminal. It does not use SKR
staking to determine odds, winners, custody, settlement, or claim rights.

## What a user does

1. **Posts a Take.** A user states a proposition in a social feed.
2. **Sends a Challenge.** A challenger chooses the Take, side, amount, and
   timing. The recipient can accept or counter the terms.
3. **Accepts the Duel.** Both captains agree on the terms before funding.
4. **Stakes cUSD.** The Android app opens Phantom or another compatible Solana
   Mobile Wallet Adapter wallet. The wallet signs the Devnet transaction.
5. **Settles the result.** Both captains can submit matching decisions. The
   deterministic resolver path can settle supported crypto, sports, and
   weather criteria after the agreed resolution time.
6. **Claims or refunds.** A winning funded side claims its pool share. A valid
   half-funded expiry cancels safely and returns the funded principal. Unknown
   transaction outcomes remain recoverable and do not become an automatic
   retry.
7. **Opens the receipt.** Duel detail, Activity, Profile, and public share
   links open one canonical receipt surface with the result and proof data.

## Solana Mobile integration

The Android app uses the Solana Mobile Wallet Adapter protocol through the
official Mobile Wallet Adapter web3.js package. Wallet authorization and SIWS
authentication are separate stages:

- MWA authorizes the wallet and returns the public identity used by Counter.
- Counter requests a detached Ed25519 SIWS signature for a short-lived nonce.
- The backend verifies the exact message, wallet identity, nonce, and session
  boundary before creating an authenticated session.
- Wallet switching invalidates the prior identity instead of silently keeping
  the previous session.
- Pending wallet operations are restored only when the stored operation and
  wallet identity match. An uncertain transaction is displayed as uncertain.

The owner-tested release runs on Android package app.counter.mobile. A
compatible MWA wallet, a Devnet connection, and a personally reviewed wallet
approval are required for authenticated participation. Never put a private
key, seed phrase, bearer token, or signing password in the repository.

## On-chain program

The deployed Devnet program is a native Rust Solana program:

- Program ID: 52QgqEmxZzh2EH1gAwheMmp2ZXd9eT3WuXefSLYu6NmT
- Devnet cUSD mint: AXMB7tf5yHqPuFRTzaMgNSGPZ8iKJtFkeYdpeN7jcHWC
- Program source: [program/src/lib.rs](program/src/lib.rs)
- Program dependencies: [program/Cargo.toml](program/Cargo.toml)
- [Program account on Solana Explorer](https://explorer.solana.com/address/52QgqEmxZzh2EH1gAwheMmp2ZXd9eT3WuXefSLYu6NmT?cluster=devnet)
- [Devnet cUSD mint on Solana Explorer](https://explorer.solana.com/address/AXMB7tf5yHqPuFRTzaMgNSGPZ8iKJtFkeYdpeN7jcHWC?cluster=devnet)

Each Duel has its own account and vault. The deployed seeds are:

~~~text
Duel account:     [b"duel", duel_id]
Escrow vault:     [b"vault", duel_pda]
User position:    [b"position", duel_pda, user]
~~~

The program instructions are:

| Instruction | On-chain responsibility |
| --- | --- |
| InitializeDuel | Creates the Duel account with captains, resolver, mint, terms hash, and deadlines. |
| DepositStake | Requires a signer, checks the cutoff and open status, validates the Position PDA, and transfers cUSD into the Duel vault. |
| ResolveDuel | Requires the recorded resolver authority, rejects terminal Duels, enforces the resolution time, and accepts winner A, winner B, or cancellation. |
| ClaimPayout | Requires the claimant's signer, validates the Position and vault PDAs, rejects a losing side or second claim, and transfers the program-computed amount. |

### Enforcement boundaries

This distinction matters when reviewing the code:

| Boundary | What it enforces |
| --- | --- |
| Solana program | Signers, PDA seeds, token transfer accounts, staking cutoff, open and terminal states, resolver authority, resolution time, Position ownership, winner side, cancellation principal, and double-claim prevention. |
| Backend | SIWS sessions, participant authorization, challenge and Duel state transitions, canonical chain-account derivation, finalized signature verification, idempotent reconciliation, resolver policy, and receipt creation. |
| Android client | MWA lifecycle, wallet identity presentation, pending-operation recovery, read-only chain-status display, safe disabled states, and navigation to the authenticated API. |
| Observation only | Public share pages, receipt pages, Activity, Devnet Explorer links, and the SKR Arena feed do not replace program or backend authorization. |

The backend cannot make an invalid Solana claim valid. The client does not
decide the winner or custody outcome.

## SKR Arena

SKR Arena is a separate, limited discovery surface. It derives the official
Solana Mobile UserStake account on Solana Mainnet-Beta and displays the feed
only when active SKR stake greater than zero is verified.

- Staking program: SKRskrmtL83pcL4YqLWt6iPefDqwXQWHSw9S9vz94BZ
- SKR mint: SKRbvo6Gf7GondiT3BbTfuRDPqLWei4j2Qy2NPGZhW3
- StakeConfig PDA: 4HQy82s9CHTv1GsYKnANHMiHfhcqesYkK6sB3RDSYyqw
- GuardianPool PDA: DPJ58trLsF9yPrBa2pk6UaRkvqW8hWUYjawe788WBuqr

SKR access does not change Duel amounts, payout math, winner selection,
settlement, cancellation, custody, or claim authorization. Counter Verified is
a non-operational roadmap disclosure, not a live verification product.

## Repository architecture

| Directory | Job |
| --- | --- |
| app/ | React Native Android client, MWA wallet flow, SIWS session, Duel screens, receipts, Activity, search, and share handling. |
| server/ | Express API, sql.js persistence, authentication, challenge state, chain reads, resolver policy, reconciliation, and public share pages. |
| program/ | Rust Solana escrow program with Duel, Position, vault, resolution, and claim instructions. |
| docs/ | Architecture, security boundaries, product behavior, UAT plans, and research notes. |
| probes/ | Development and verification probes. Some probes can submit Devnet transactions and must not be run casually. |
| submission/ | Local submission runbook, audit, checklist, and editable pitch deck. |

The local director ledger is intentionally kept outside the judge-facing source
package because it contains internal operational history. It is not required
to build or understand Counter.

## Quickstart

### Prerequisites

- Node.js 20 or newer
- npm
- Rust and Cargo for program tests
- Android SDK and JDK 17 only when building Android locally
- A compatible Android wallet for physical MWA testing

### Install and run the backend

~~~bash
cd server
npm ci
~~~

Set a local-only session secret. Do not use a production value:

~~~bash
# macOS or Linux
export JWT_SECRET="local-only-counter-secret"

# PowerShell
$env:JWT_SECRET = "local-only-counter-secret"
~~~

Run the offline adversarial suite, then start the server:

~~~bash
node test/backend-adversarial-tests.js
node index.js
~~~

In a second terminal, use the health check before calling other endpoints:

~~~bash
curl http://localhost:3001/api/health
~~~

The server uses local runtime data under server/data/, which is ignored and
must not be copied into a public commit.

### Run the mobile client

~~~bash
cd app
npm ci
npm exec -- tsc --noEmit -p tsconfig.json
npm start
~~~

For a local debug APK, Android Gradle Plugin manages the ordinary local debug
signing key. Release signing requires owner-controlled environment variables
and a private keystore that is not part of this repository.

~~~bash
cd app/android
./gradlew assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
~~~

### Offline fixture path

These checks do not require a wallet, a private key, or a live backend:

~~~bash
node app/duel-state.test.js
node app/mwa-handoff.test.js
node server/test/chain-vectors.test.js
node server/test/chain-reconciliation.test.js
~~~

## How we tried to break it

The current tree contains 16 mobile contract scripts and 18 server regression
scripts, plus the 8-part backend adversarial suite. The audit ran all of them.
The first MVP lifecycle run also proved that a missing JWT_SECRET fails
closed; the complete run used an ephemeral test-only secret.

| Adversarial input | Result | Evidence |
| --- | --- | --- |
| Missing session secret | Refuses authentication instead of using a fallback | server/test/auth-boundary.test.js |
| Replay or tampered SIWS material | Rejected | server/test/auth-boundary.test.js, server/test/backend-adversarial-tests.js |
| Unknown or invalid initialization signature | No synthetic initialized state | server/test/chain-reconciliation.test.js |
| RPC uncertainty during reconciliation | Preserves uncertainty and blocks unsafe settlement | server/test/chain-reconciliation.test.js, server/test/economic-settlement-hardening.test.js |
| Only one side funded at expiry | Cancellation and principal recovery path, not winner settlement | server/test/half-funded-resolution.test.js |
| Both sides funded | Existing mutual winner path remains available | server/test/economic-settlement-hardening.test.js |
| Unauthorized resolver request | Refused before a receipt is created | server/test/resolve-route-policy.test.js, server/test/economic-settlement-hardening.test.js |
| Losing-side or second claim | Rejected by the settlement boundary and program invariants | server/test/economic-settlement-hardening.test.js, program/src/lib.rs |
| Interrupted Phantom handoff | Classified recovery state is rendered instead of silently returning to idle | app/mwa-handoff.test.js, app/white-screen-and-connect.test.js |
| Wallet identity changes mid-flow | Previous identity is invalidated | app/session.test.js, app/wallet-recovery.test.js |

**Unknown chain state never becomes a success state or an automatic economic
retry.**

## Verified Devnet proof

These are real finalized Devnet transactions from the owner-confirmed UAT.
They use Counter test cUSD and have no cash value. The transaction IDs were
independently reconciled against the production records and on-chain account
state.

| Path | Duel | Proof |
| --- | --- | --- |
| Fully funded winner payout | duel_1791293391218_38f2eb7b | [Initialize](https://explorer.solana.com/tx/2NGqt7HYsUtvsvVqCoXfAbSKrFmd7zsj87uSkbcSRdX28KKgvR76D3vvFX94iUC6saAovbmDqpk7CC36Q6gYSFr4?cluster=devnet), [resolve](https://explorer.solana.com/tx/2NnbMVwEzWjmwdWvYqnYRSFByJPsLKUmz7L64o2KByZ1hbeJu21Ph5uz6fEXbC7u7DYv4ZD2CarQ5Rspe4EcuNG6?cluster=devnet), [claim](https://explorer.solana.com/tx/4dUg3XUdDCuCTWuaNkAgeX6E1RzLou8EdHy8GcnN6ArMqKPNW4JMKWGXLW1wCfftGRJYM6ye7jd8pLWd38mEjmdP?cluster=devnet) |
| Partial-funding refund | duel_1791556649566_669d3c32 | [cancel](https://explorer.solana.com/tx/5wraUJiDZiBep4svZZMMbTMib3CUg6RQK2vUUB6YAvsDR8cKbQzFKG7hHGFUv7fyi4KbsLRTeok4CP2riUBsVdgV?cluster=devnet), [principal claim](https://explorer.solana.com/tx/sF7SG5usZJJ5keg4dcgfEPuv1HsALEH6LgkgPuhJfgTsmw7cd3zHp2RG1yF647F5sULQxax81sXFyX5HHhURJn8?cluster=devnet) |

## Published Android release

The owner-tested signed Android release is published in GitHub Release
`v1.0.0`. Download the APK from the [public release asset](https://github.com/Techkeyy/counter/releases/download/v1.0.0/counter-android-v1.0.0.apk),
or verify it with the [published SHA256SUMS.txt manifest](https://github.com/Techkeyy/counter/releases/download/v1.0.0/SHA256SUMS.txt).
The release targets the audited source snapshot at commit
`d78f5a52adb7c994282e92752ede4d8dd68d5501`.

~~~text
Path:       app/android/app/build/outputs/apk/release/app-release.apk
SHA-256:    ccd84cd0ec7f18cdcc96da4871c9d419d845a8bbe112c2eb3a16e120d72b668b
Package:    app.counter.mobile
Version:    1.0.0, versionCode 1
Certificate:a11be64307ae1ef367362d5b32d00bc43218feabfc91d68ceaf27cb46f7d7827
~~~

Install an already obtained copy with:

~~~bash
adb install -r app/android/app/build/outputs/apk/release/app-release.apk
~~~

Build provenance is intentionally explicit. This APK was built from the
tested 003-F/003-G reliability source state before the later README-only
publication improvement. The APK hash, package identity, and signing
certificate were verified locally, and the publicly downloaded release asset
was independently verified against the same SHA-256. The GitHub Release does
not contain release-signing materials.

## Known limitations

- Devnet and test cUSD are demonstration infrastructure only.
- A compatible MWA wallet is required for physical Android participation.
- If Phantom is dismissed before the MWA connection completes, Android may
  temporarily show a white Counter surface while returning from the wallet
  app. In the captured trace the Counter process stayed alive and the normal
  interface recovered automatically after about 21.6 seconds; no restart or
  economic transaction was required. Connection state and pending-operation
  handling remain safety-gated. This is a known wallet/Android handoff UX
  limitation.
- Counter Verified is not operational.
- SKR Arena is a limited, read-only, Mainnet stake-gated discovery surface.
- The deterministic resolver integrations depend on their external data
  providers and should be treated as unavailable when their evidence cannot be
  fetched.
- No screenshots are included in this source snapshot. The demo video and
  pitch-deck URLs remain owner-controlled submission fields and are omitted
  until verified public links are supplied.

## Security and custody boundaries

- Private keys, seed phrases, release keystores, release passwords, JWT
  secrets, and resolver authority keypairs stay outside the public source.
- The backend requires an explicit JWT_SECRET; it does not fall back to a
  production default.
- Wallet signatures are requested from the user's wallet and are not captured
  by Counter as private key material.
- Public receipt and share pages are previews, not authorization endpoints.
- Local SQLite runtime data, UAT captures, tunnel locators, and the director
  ledger are not required to build the product and are excluded from the
  judge-facing repository snapshot.
- The Solana program remains the final authority for custody, claim validity,
  signer checks, and terminal Duel state.

## Hackathon submission package

The judge-facing submission materials contain:

- [submission/DEMO_RUNBOOK.md](submission/DEMO_RUNBOOK.md)
- [submission/RELEASE_NOTES-v1.0.0.md](submission/RELEASE_NOTES-v1.0.0.md)
- [submission/SHA256SUMS.txt](submission/SHA256SUMS.txt)
- [submission/Counter-CLOCK-IN-Pitch-Deck-v2.pptx](submission/Counter-CLOCK-IN-Pitch-Deck-v2.pptx)

The public [GitHub repository](https://github.com/Techkeyy/counter) and
[v1.0.0 Android release](https://github.com/Techkeyy/counter/releases/tag/v1.0.0)
are available. The pitch deck is included in the public submission package;
the demo-video URL remains an owner-controlled field until a genuine public
link is supplied. Historical SQLite/director-ledger exposure was not sanitized
because the complete Git history is intentionally preserved. Internal audit
and director files are excluded from the newest judge-facing source tree but
remain local review artifacts.

## License

License pending repository-owner decision. No MIT license is claimed until a
root LICENSE file and matching README statement are approved.
