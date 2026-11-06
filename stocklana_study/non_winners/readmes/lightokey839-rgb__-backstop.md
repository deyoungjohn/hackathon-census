# Backstop

**Evidence before acceptance.**

A Solana-native evidence and safety layer for tokenized assets. Backstop lets an application ask one question before it accepts a token:

> *Do the available on-chain and external signals currently support accepting this asset?*

![Solana](https://img.shields.io/badge/Solana-devnet-9945FF?logo=solana&logoColor=white)
![Anchor](https://img.shields.io/badge/Anchor-program-blue)
![TypeScript](https://img.shields.io/badge/TypeScript-backend-3178C6?logo=typescript&logoColor=white)
![Evidence](https://img.shields.io/badge/Pyth-PreStocks-black)

**[Live demo](https://backstop-blue.vercel.app)** · **[Demo video](https://youtu.be/LDemU2sVMZg)** · **[Demo walkthrough](docs/DEMO.md)** · **[PreStocks integration](docs/PRESTOCKS_INTEGRATION.md)**

---

## Contents

- [The problem](#the-problem)
- [What Backstop does](#what-backstop-does)
- [Demo results at a glance](#demo-results-at-a-glance)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [API](#api)
- [Downstream consumer (circuit breaker)](#downstream-consumer-circuit-breaker)
- [Trust model and limits](#trust-model-and-limits)
- [Devnet vs mainnet](#devnet-vs-mainnet)
- [Failure handling](#failure-handling)
- [Deployment details](#deployment-details)
- [Project structure](#project-structure)
- [Testing](#testing)
- [Hackathon context](#hackathon-context)
- [Roadmap](#roadmap)

---

## The problem

Tokenized stocks and other real-world assets are arriving on Solana. A token can exist on-chain, show a market price, and look completely normal while important evidence is missing, stale, or inconsistent.

A lending, trading, or portfolio application looking at a mint cannot tell on its own:

- whether the asset is the one it expects
- whether a backing attestation is still fresh
- whether live token supply is consistent with the attested backing amount
- whether the issuer actually recognizes the mint
- whether a market price is currently available
- whether a missing signal is a failure or simply not applicable

Most applications should not have to rebuild these checks independently. Backstop runs them once and returns a structured, time-bound verdict.

## What Backstop does

Backstop combines four kinds of evidence:

| Evidence | Source | What it tells you |
|---|---|---|
| **Solana on-chain state** | Backstop Anchor program | Registry, signed backing snapshot, live mint supply, freshness and expiry |
| **Market data** | Pyth | Independent live price where a valid public-equity feed exists |
| **Issuer identity** | PreStocks catalogue | Exact-mint match and issuer-side mark price for pre-IPO tokens |
| **Mainnet identity** | Solana mainnet-beta RPC | Token-2022 mint inspection and metadata cross-check |

and returns one of five verdicts:

| Verdict | Meaning |
|---|---|
| `VERIFIED` | Required Backstop checks currently pass |
| `WARNING` | Useful evidence exists, but the full verification conditions are not met |
| `DENY` | A required identity or safety check failed |
| `UNKNOWN` | The system cannot establish the required state |
| `NOT_APPLICABLE` | That check cannot legitimately run for this asset or path |

The design rule: **missing evidence is never collapsed into a pass.** Unavailable evidence is not automatically a failure, observed market data is not proof of backing, and an issuer's claim is not an independent attestation.

## Demo results at a glance

The live demo exercises two complementary paths.

| | TSLA (devnet, full path) | PreStocks, e.g. OPENAI (mainnet) |
|---|---|---|
| Backstop on-chain check | `VERIFIED` | `NOT_APPLICABLE` |
| Pyth | `OBSERVED` | `NOT_APPLICABLE` |
| PreStocks | n/a | `PASS` |
| Mainnet Solana identity | n/a | `PASS` |
| **Overall** | **`VERIFIED`** | **`WARNING`** |

**Why is PreStocks `WARNING`?** That is intentional. Identity and external market evidence were observed, but they do not independently prove SPV backing. Backstop's registry check is `NOT_APPLICABLE` because the program is on devnet and PreStocks assets live on mainnet-beta (see [Devnet vs mainnet](#devnet-vs-mainnet)).

**Note on the TSLA demo:** the snapshot is time-bound by design. If it has expired, Backstop reports it as stale rather than `VERIFIED`, which is the system working as intended. Submit a fresh one with `scripts/refresh-snapshot.ts`.

## How it works

```mermaid
flowchart TD
    APP["Downstream application<br/>lending, trading, collateral, portfolio"] -->|"GET /assets/:mint/evidence"| API["Backstop API<br/>evidence aggregation + verdict"]
    API --> PROG["Backstop Solana program<br/>registry, snapshot, supply, freshness"]
    API --> PS["PreStocks catalogue<br/>identity + mark price"]
    API --> RPC["Solana mainnet RPC<br/>Token-2022 mint identity"]
    API --> PYTH["Pyth<br/>live market price"]
    API --> V{{"VERIFIED / WARNING / DENY<br/>UNKNOWN / NOT_APPLICABLE"}}
    V --> APP
```

The on-chain verification path:

```mermaid
flowchart LR
    A["Register asset"] --> B["Attest backing"] --> C["Store snapshot on Solana"] --> D["Read current mint state"] --> E["Check freshness + supply"] --> F["Safety decision"]
```

A downstream protocol does not need to trust a screenshot, a dashboard badge, or a static JSON file. It consumes a verdict backed by Solana state.

**The TSLA path** covers a real devnet SPL mint, the Backstop asset registry, a signed backing snapshot with freshness and expiry, live token supply, supply-versus-attested-backing reconciliation, registry/mint identity checks, and a live Pyth TSLA price. Pyth is used as market-price evidence only.

**The PreStocks path** matches the exact mint against the live PreStocks catalogue, reads the issuer's mark price, inspects the actual mint account on mainnet-beta, and cross-checks Token-2022 metadata against the catalogue.

## Quick start

**Prerequisites:** Node.js and npm. Rust, the Solana CLI, and Anchor are only needed to build or test the on-chain program.

```bash
npm install
npm run backend
```

Open <http://localhost:8787>.

**Configuration**

| Variable | Required | Purpose |
|---|---|---|
| `PYTH_API_KEY` | For live Pyth evidence | Without it, Pyth is reported as unavailable (`UNKNOWN`) rather than passing |

```bash
export PYTH_API_KEY="YOUR_PYTH_API_KEY"
```

Never commit API keys or other secrets. The same variable must be set in any hosted deployment.

**Try the API**

```bash
curl -s http://localhost:8787/assets/AznKjEBysg2hQXABxfquXNTTwavMz7mFMaBjYSUUX5fR/evidence
```

<!-- Paste a real, trimmed response from the command above here as a ```json block. -->

## API

| Endpoint | Description |
|---|---|
| `GET /health` | Service health |
| `GET /assets` | Demo assets exposed to the dashboard |
| `GET /assets/:mint/evidence` | Per-source evidence plus the resulting verdict |

The evidence response keeps each source separate (Backstop on-chain, PreStocks, mainnet Solana, Pyth) alongside the overall verdict, so consumers can see why a verdict was reached.

## Downstream consumer (circuit breaker)

Backstop is meant to be consumed by applications, not just viewed in a dashboard. The repo includes a mock consumer that calls the real evidence endpoint and turns the result into an application decision:

```bash
npm run mock:consumer
```

```text
Backstop evidence  ->  consumer evaluates verdict  ->  ALLOW / BLOCK
```

If the backend cannot provide the evidence, the consumer **fails closed** and returns `BLOCK`. It never defaults to `ALLOW`.

Example uses: a lending protocol checking collateral before accepting it, a trading app gating an asset listing, a portfolio app surfacing evidence freshness, or an agent refusing to touch an asset whose evidence is stale or contradictory.

## Trust model and limits

Backstop distinguishes **observation** from **truth**.

```text
Issuer / attestor -> signed attestation -> Backstop snapshot -> freshness, expiry, live supply, identity -> safety decision
```

A signed snapshot proves that the configured attestor submitted a particular claim at a particular time. It does not, by itself, prove the attested number is economically true. **The attestor is part of the trust boundary.** A production deployment needs a legitimate attestor with real access to backing information: an issuer, custodian, or auditor.

**Backstop is**

- an evidence aggregation layer
- an on-chain asset health checker
- a freshness-aware snapshot verifier
- a market-data cross-reference layer
- a downstream circuit-breaker primitive

**Backstop is not**

- a proof of physical or legal share ownership
- a universal real-world-asset verifier
- an independent auditor of issuer reserves
- a guarantee that an issuer's attestation is truthful
- a replacement for legal or custody due diligence

Specifically, Backstop does not independently prove that an SPV owns a given number of private-company shares, that PreStocks' reported backing has been independently attested, or that a quoted price implies reserves exist. Those claims need a separate trusted attestation source, and Backstop does not manufacture one.

## Devnet vs mainnet

| | Network |
|---|---|
| Backstop program | Solana devnet |
| Real PreStocks assets | Solana mainnet-beta |

A devnet program cannot read or register a mainnet-only mint, so Backstop does not pretend the devnet registry has verified a real PreStocks asset. The result is an honest `WARNING`: mainnet identity and issuer evidence pass, and the Backstop registry check is `NOT_APPLICABLE`.

## Failure handling

Backstop degrades explicitly instead of silently passing.

| Situation | Behavior |
|---|---|
| Pyth unavailable | Pyth reports `UNKNOWN` / unavailable; the system never claims Pyth passed |
| PreStocks unavailable | Source reported as unavailable; no data is invented |
| Asset not recognized | `UNKNOWN`, never treated as safe |
| Check cannot legitimately run | `NOT_APPLICABLE` (e.g. devnet program vs mainnet-only mint) |
| Evidence unavailable to a downstream consumer | Consumer fails closed: `BLOCK` |

## Deployment details

| | |
|---|---|
| Network | Solana devnet |
| Backstop program | [`8RTR33hW32KTA2eQD92LxD5VCto6FHjzZrRADWGHFuVs`](https://explorer.solana.com/address/8RTR33hW32KTA2eQD92LxD5VCto6FHjzZrRADWGHFuVs?cluster=devnet) |
| Demo attestor | [`LeM3Dt71nbTJYZChitzaeMB2GjRRzDCnWR5VrUPnzvS`](https://explorer.solana.com/address/LeM3Dt71nbTJYZChitzaeMB2GjRRzDCnWR5VrUPnzvS?cluster=devnet) |
| TSLA demo mint | [`AznKjEBysg2hQXABxfquXNTTwavMz7mFMaBjYSUUX5fR`](https://explorer.solana.com/address/AznKjEBysg2hQXABxfquXNTTwavMz7mFMaBjYSUUX5fR?cluster=devnet) |

**Supported PreStocks assets (mainnet-beta).** Mints were taken from the live PreStocks catalogue, not guessed from names or documentation.

| Asset | Mint |
|---|---|
| ANDURIL | `PresTj4Yc2bAR197Er7wz4UUKSfqt6FryBEdAriBoQB` |
| ANTHROPIC | `Pren1FvFX6J3E4kXhJuCiAD5aDmGEb7qJRncwA8Lkhw` |
| FIGUREAI | `PreZad18qfPtbxNpMtMuAuX2zVpvkEU8DnJx56faCWd` |
| KALSHI | `PreLWGkkeqG1s4HEfFZSy9moCrJ7btsHuUtfcCeoRua` |
| NEURALINK | `PrekqLJvJ3qVdXmBGDiexvwUTF4rLFDa6HWS4HJbw9S` |
| OPENAI | `PreweJYECqtQwBtpxHL171nL2K6umo692gTm7Q3rpgF` |
| POLYMARKET | `Pre8AREmFPtoJFT8mQSXQLh56cwJmM7CFDRuoGBZiUP` |
| SPACEX | `PreANxuXjsy2pvisWWMNB6YaJNzr7681wJJr2rHsfTh` |

## Project structure

```text
backstop/
├── programs/backstop/src/lib.rs    # Anchor program
├── backend/
│   ├── server.ts                   # API + evidence aggregation
│   ├── onchain.ts                  # Solana reads
│   └── integrations/
│       ├── prestocks.ts
│       └── pyth.ts
├── frontend/                       # Dashboard (index.html, app.css, app.js)
├── scripts/                        # Snapshot refresh and helpers
├── docs/
│   ├── DEMO.md
│   ├── DEVNET_EVIDENCE.md
│   ├── PRESTOCKS_INTEGRATION.md
│   └── SUBMISSION_CHECKLIST.md
└── Anchor.toml
```

## Testing

```bash
anchor build --ignore-keys --no-idl -- --skip-tools-install
npm test
npm run test:litesvm
npx tsc --noEmit
```

| Suite | Result at submission |
|---|---|
| Rust (program) | 26/26 |
| LiteSVM | 16/16 |
| Backend (evidence aggregation, adversarial and failure cases) | 23/23 |
| TypeScript | Pass |
| Devnet deploy | Pass |

## Hackathon context

Backstop was built for the **Stocklana** challenge: make tokenized assets more useful and safer to use on Solana. The wedge is an evidence layer applications consult *before* accepting an asset.

- **PreStocks:** a real external integration, not a simulation. It consumes the live catalogue, matches by exact mint, reads issuer-side mark price, checks the mainnet Token-2022 mint, and cross-checks identity metadata. Scope is limited to PreStocks assets.
- **Pyth:** live market data inside the TSLA verification path, used as market-price evidence alongside Backstop's on-chain health. A Pyth price is never treated as proof of backing.

## Roadmap

The demo stops short of claiming independent proof of private-company backing. The production path for a real PreStocks asset:

- [ ] Deploy Backstop to mainnet-beta
- [ ] Register the actual PreStocks mint
- [ ] Establish a legitimate attestor relationship
- [ ] Receive periodic signed backing snapshots
- [ ] Reconcile snapshots against the true Token-2022 supply representation. PreStocks mints can use extensions such as Scaled UI Amount, so raw-decimal conversion is not enough

The dashboard is the visible demo. The lasting primitive is the evidence endpoint and on-chain verification model: **asset, evidence, verdict, application decision.**

---

## License

<!-- Replace with the actual license name, e.g. "MIT. See [LICENSE](LICENSE)." -->
See the repository [LICENSE](LICENSE).

*Built for the hackathon. Designed to keep running.*
