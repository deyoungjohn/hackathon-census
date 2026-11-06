# Coheld

**Ideas, shared. Ownership, yours.**

A Solana investing platform combining tokenized-stock discovery and trading, community research, governed basket tokens and personal Dream Vaults.

[Application](https://coheld.vercel.app/) | [Platform documentation](docs/COHELD_STOCKLANA_SUBMISSION.md) | [Mainnet program](https://explorer.solana.com/address/CFPYmdSqz3ZLG6sRffcWQadThBE41poKHoX6dQaU6bei)

## Documentation and proof

| Document | Contents |
| --- | --- |
| [Platform](docs/COHELD_STOCKLANA_SUBMISSION.md) | Consumer problem, exchange, communities, basket ownership, DBC design and Dream Vaults |
| [Community-token proof](docs/COMMUNITY_TOKEN_SIMULATION_PROOF.md) | Signed local basket, voting, DBC trading, redemption and DAMM migration execution |
| [Dream Vaults](docs/DREAM_VAULTS.md) | Goal planning, custody, 72-hour release rule and nine passing calculation/client tests |
| [Mainnet record](docs/MAINNET_DEPLOYMENT_RECORD.md) | Deployed bytecode, authorities, transaction receipts, fund reconciliation and closure simulation |

The shared program is deployed and bytecode-verified on mainnet. The community lifecycle used that same binary in a signed local simulation: 49 executed transactions and 14 expected rejections. A funded mainnet basket or Dream lifecycle is not claimed. The public website is a separate deployment and may lag this source.

## Run locally

Use Node.js 24 and Corepack:

```sh
corepack pnpm install --frozen-lockfile
corepack pnpm dev
```

Open `http://localhost:3000`. The default demo needs no credentials. For live configuration, copy `.env.example` to `.env.local` and supply values locally; never commit credentials or wallet keypairs. `.env.example` contains configuration names only.

```sh
corepack pnpm test
corepack pnpm lint
corepack pnpm build
```

`corepack pnpm test:program:svm` requires the reviewed SBF fixtures and local signer described by the proof document. It executes locally without broadcasting mainnet transactions. `corepack pnpm proof:community:readonly` reads chain state. Deployment, Dream configuration and explicit closure commands are separate financial operations; they are not required to run the demo.

## Repository layout

- `app/`, `src/`: application, APIs, domain logic and integrations.
- `programs/`: Coheld's Anchor/Rust program and locked Rust dependencies.
- `drizzle/`: database migrations and schema metadata.
- `tests/`, `scripts/`: automated validation and operational tooling.
- `docs/`: the platform document and three focused proof/reference documents.
- `docs/evidence/`: runtime results and finalized mainnet deployment receipts.

This repository is a clean source snapshot with a new history. Prior planning documents, historical test attempts, local provider settings, deployment keys, build output and agent configuration are excluded. Existing evidence remains dated to the run that produced it; local simulation is not presented as mainnet trading.
