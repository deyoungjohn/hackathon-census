# Blizkperse

**Private stablecoin payments on any chain.**

Blizkperse is a chain-agnostic payout platform that uses Zero-Knowledge proofs to make on-chain payments confidential. Organizers deposit tokens into shielded pools via a `PoolRouter`; recipients claim them with ZK proofs so payment amounts stay hidden on-chain.

Licensed under [MIT](LICENSE).

## Metropolis hackathon

This repository is the submission for the Monad Metropolis hackathon (September 1 to October 13, 2026).

The product already existed before September 1, 2026. The app, the landing site, `PoolRouter`, one shielded pool per token, social login, and claims on Monad, Celo, and Robinhood Chain were already in production. That code is the base. The hackathon work is the delta on top of it.

What landed during the hackathon window:

- September 3: design notes for denomination buckets, `depositBatch`, and claim-time USDC/USDT exits.
- September 7: denomination allowlist, `depositBatch`, and gas cleanups on the pools, plus a denomination withdraw circuit and Honk verifier.
- September 26: Honk proving runs in a child process that exits when idle, so the web server is not stuck holding the prover.

Cursor, an AI coding assistant, was used on this repo, including during the hackathon. The team reviewed those changes before they landed.

Live:

- Site: https://blizkperse.xyz
- App: https://app.blizkperse.xyz

Monad mainnet (chain id 143):

- PoolRouter: `0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47`
- DepositVerifier: `0x15A82F907e7B57f21909DB74816f8F96C4224c99`
- WithdrawVerifier: `0x302E7a235f5BFdf2c947fDF827954607c700DB29`
- HonkVerifier: `0xAB7c795191d2e64138c86a610d26698B8da3Fc69`
- USDC pool: `0x5aC1F6d71Dd91fcbEDEDeaB07cf07D5FaBCc405c`
- USDT pool: `0x9188550Af1d5c05fE13322ddcd8A49196Ba31B44`
- WMON pool: `0xc9dF72D26Bde14F5B9C26F789df49408ADE477a2`

WMON deposits use `depositNative`.

Arc mainnet (chain id 5042):

- PoolRouter: `0xB3a0a715ffa799349ccc06F6e6169C96c97EfDc8`
- DepositVerifier: `0xAB7c795191d2e64138c86a610d26698B8da3Fc69`
- WithdrawVerifier: `0x80B7399669116f62Aa69B73aA06400EB648E22d2`
- HonkVerifier: `0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47`
- USDC pool: `0x481C87F6fe1f75238523DD8f5d386Fb8A8428A19`
- EURC pool: `0x62De3A55FDB7Adb4C8A8DcB0Eb10ecc637B75d2A`
- USDC token: `0x3600000000000000000000000000000000000000`
- EURC token: `0xbEf5f6d51CB62b58e6A8f77868681825C6fe21c1`

Native gas on Arc is USDC (18 decimals). The pool ERC-20 USDC uses 6 decimals at the same address.

---

## How It Works

1. **Login**: Recipients sign in via Social Login (Para) and instantly get an Embedded Wallet.
2. **Subscribe**: Recipients subscribe to a Payer (Organizer/DAO), usually via invite link.
3. **Deposit**: Payers select subscribers, set arbitrary amounts of any supported token, generate a deposit ZK proof, and pay through the `PoolRouter` (note amount + protocol fee).
4. **Claim**: Recipients pick a destination address (connected wallet by default), generate a withdraw ZK proof, and claim. Sponsored claims (Alchemy AA) need no gas; moving funds later still needs gas token.
5. **Agents**: API-ready for AI Agents and x402 to trigger payouts autonomously.

---

## Architecture

```mermaid
graph TB
    subgraph Frontend["Frontend (Next.js 16)"]
        UI[App UI]
        Auth[Para SDK<br/>Social Login + Wallets]
        Store[Reactive Store]
        Chain[Chain Context<br/>Multi-chain Support]
        AA[Alchemy Smart Account<br/>optional gasless claim]
    end

    subgraph Backend["Backend (Railway)"]
        API[API Routes]
        DB[(PostgreSQL)]
        Registrar[Root Registrar<br/>sync-pool-root]
    end

    subgraph Blockchain["EVM Chains"]
        Router[PoolRouter]
        Pool[ShieldedPool<br/>one per token]
        DepV[DepositHonkVerifier]
        WdV[WithdrawHonkVerifier]
        Token[ERC-20 / native wrap]
    end

    subgraph ZK["Zero-Knowledge Layer"]
        DepC[deposit.nr]
        WdC[withdraw.nr]
        Proof[Proof Generation]
    end

    UI --> Auth
    UI --> Store
    UI --> Chain
    UI --> AA
    Store <--> API
    API <--> DB
    UI --> Router
    Router --> Pool
    Pool --> DepV
    Pool --> WdV
    Pool <--> Token
    Registrar --> Pool
    DepC --> Proof
    WdC --> Proof
    Proof --> Router

    style Frontend fill:#1a1a1a,stroke:#888,color:#e2e8f0
    style Backend fill:#1a1a1a,stroke:#888,color:#e2e8f0
    style Blockchain fill:#1a1a1a,stroke:#888,color:#e2e8f0
    style ZK fill:#1a1a1a,stroke:#888,color:#e2e8f0
```

**On-chain roles (separate keys recommended):**

| Role | Who | Responsibility |
| --- | --- | --- |
| **Owner** | Deployer `PRIVATE_KEY` | Router admin (`setPool`, `setFeeConfig`, and the rest) |
| **Treasury** | `TREASURY_ADDRESS` | Receives protocol fee (`feeBps`, default 0.3%) |
| **Root registrar** | `ROOT_REGISTRAR_ADDRESS` + web `ROOT_REGISTRAR_PRIVATE_KEY` | Only wallet allowed to `registerRoot` on pools |

Canonical model: [`zk/docs/arbitrary-amounts-multitoken.md`](zk/docs/arbitrary-amounts-multitoken.md).

---

## Supported Chains

Addresses below are production defaults from [`web/lib/constants.ts`](web/lib/constants.ts) (Oct 2026 Private ReplacePool). Override with `NEXT_PUBLIC_*` env vars. Old Standard pools stay claimable; Auto Mix uses these.

### Mainnet - routers and verifiers

Monad, chain 143

- PoolRouter: [`0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47`](https://monadexplorer.com/address/0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47)
- DepositVerifier: [`0x15A82F907e7B57f21909DB74816f8F96C4224c99`](https://monadexplorer.com/address/0x15A82F907e7B57f21909DB74816f8F96C4224c99)
- WithdrawVerifier: [`0x302E7a235f5BFdf2c947fDF827954607c700DB29`](https://monadexplorer.com/address/0x302E7a235f5BFdf2c947fDF827954607c700DB29)
- HonkVerifier: [`0xAB7c795191d2e64138c86a610d26698B8da3Fc69`](https://monadexplorer.com/address/0xAB7c795191d2e64138c86a610d26698B8da3Fc69)

Celo, chain 42220

- PoolRouter: [`0x5aC1F6d71Dd91fcbEDEDeaB07cf07D5FaBCc405c`](https://celoscan.io/address/0x5aC1F6d71Dd91fcbEDEDeaB07cf07D5FaBCc405c)
- DepositVerifier: [`0x15A82F907e7B57f21909DB74816f8F96C4224c99`](https://celoscan.io/address/0x15A82F907e7B57f21909DB74816f8F96C4224c99)
- WithdrawVerifier: [`0xC54A859c187fFAF1C1f9d5AE4a0E90f0Ad58953F`](https://celoscan.io/address/0xC54A859c187fFAF1C1f9d5AE4a0E90f0Ad58953F)
- HonkVerifier: [`0xd9C9bC4f84476feF018F47621531526823E13b3C`](https://celoscan.io/address/0xd9C9bC4f84476feF018F47621531526823E13b3C)

Robinhood, chain 4663

- PoolRouter: [`0xB3a0a715ffa799349ccc06F6e6169C96c97EfDc8`](https://robinhoodchain.blockscout.com/address/0xB3a0a715ffa799349ccc06F6e6169C96c97EfDc8)
- DepositVerifier: [`0xAB7c795191d2e64138c86a610d26698B8da3Fc69`](https://robinhoodchain.blockscout.com/address/0xAB7c795191d2e64138c86a610d26698B8da3Fc69)
- WithdrawVerifier: [`0x80B7399669116f62Aa69B73aA06400EB648E22d2`](https://robinhoodchain.blockscout.com/address/0x80B7399669116f62Aa69B73aA06400EB648E22d2)
- HonkVerifier: [`0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47`](https://robinhoodchain.blockscout.com/address/0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47)

Arc, chain 5042

- PoolRouter: [`0xB3a0a715ffa799349ccc06F6e6169C96c97EfDc8`](https://explorer.arc.io/address/0xB3a0a715ffa799349ccc06F6e6169C96c97EfDc8)
- DepositVerifier: [`0xAB7c795191d2e64138c86a610d26698B8da3Fc69`](https://explorer.arc.io/address/0xAB7c795191d2e64138c86a610d26698B8da3Fc69)
- WithdrawVerifier: [`0x80B7399669116f62Aa69B73aA06400EB648E22d2`](https://explorer.arc.io/address/0x80B7399669116f62Aa69B73aA06400EB648E22d2)
- HonkVerifier: [`0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47`](https://explorer.arc.io/address/0x6c1e06C0b652A4F14bD6b4DC647C2BC94e970C47)

### Mainnet - pools (one per token)

Monad

- USDC `0x5aC1F6d71Dd91fcbEDEDeaB07cf07D5FaBCc405c`
- USDT `0x9188550Af1d5c05fE13322ddcd8A49196Ba31B44`
- WMON `0xc9dF72D26Bde14F5B9C26F789df49408ADE477a2`

Celo

- USDT (default) `0xbb9551Af3d07Cf47b4c7a34607A9E9De76B4595C`
- USDC `0x1E8bb311e5FfDA487437423D706D24DA633EF220`
- COPm `0x78A23c0f17Ba222c4282865B7386004c21234dba`
- CELO `0x7e34B7041D11B091e6a5f3D021a805662649c45d`

Robinhood

- USDG (default) `0x62De3A55FDB7Adb4C8A8DcB0Eb10ecc637B75d2A`
- USDe `0x232Efc4f13e058c6Ad458298d55126FC3E1cB465`
- WETH `0x00F769AEACe721342b31C0D4C2A898230a4ae090`

Arc

- USDC `0x481C87F6fe1f75238523DD8f5d386Fb8A8428A19` (token `0x3600000000000000000000000000000000000000`)
- EURC `0x62De3A55FDB7Adb4C8A8DcB0Eb10ecc637B75d2A` (token `0xbEf5f6d51CB62b58e6A8f77868681825C6fe21c1`)

> **Celo:** do not use `depositNative` / `WRAPPED_NATIVE`. CELO is a normal ERC-20 pool. **Monad:** WMON uses `depositNative`. **Arc:** native gas is USDC at 18 decimals; pool USDC is 6 decimals at the same address.

### Testnet

`BLIZ_ENV=development` uses Monad testnet 10143 (Private USDC live), Celo Sepolia 11142220 (Standard-only), and Arc Testnet 5042002. Robinhood has no dedicated testnet deploy yet.

> Full addresses + deploy blocks: [`web/lib/constants.ts`](web/lib/constants.ts) and [ZK README](zk/README.md#deployed-contracts).

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Blockchain** | EVM: Monad (143), Celo (42220), Robinhood Chain (4663), Arc (5042) |
| **Contracts** | Foundry. `PoolRouter` + per-token `ShieldedPool` + deposit/withdraw Honk verifiers |
| **Frontend** | Next.js 16 (App Router, Webpack) + Tailwind CSS v4 |
| **Auth** | Para SDK for Social Login + Embedded Wallets |
| **Gasless claim** | Alchemy Account Kit / Gas Manager (optional) |
| **UI** | shadcn/ui (new-york style, Radix primitives) |
| **Database** | PostgreSQL (Railway) |
| **Payments** | Arbitrary ERC-20 amounts (and wrapped native where configured) |
| **Theming** | Chain-adaptive; neutral default until a network is selected |

---

## Project Structure

```text
blizkperse/
├── docs/                           # Architecture, integration, brand docs
│   ├── technical_spec.md
│   ├── integration_guide.md
│   └── brand_kit.md
│
├── landing/                        # Marketing site (blizkperse.xyz)
│
├── sql/
│   └── schema.sql
│
├── web/                            # App (app.blizkperse.xyz)
│   ├── app/
│   │   ├── api/
│   │   │   ├── data/               # Hydration (+ payout claimed backfill)
│   │   │   ├── deposit-events/
│   │   │   ├── generate-deposit-proof/
│   │   │   ├── generate-proof/     # Withdraw proof
│   │   │   ├── notes/
│   │   │   ├── payments/[id]/claim
│   │   │   ├── payments/reconcile
│   │   │   ├── sync-pool-root/     # Registrar-only Merkle tip sync
│   │   │   └── …
│   │   ├── payer/                  # Distribute dashboard + create payout
│   │   ├── receive/                # Receive dashboard + claim (destination tip)
│   │   └── terms/
│   ├── components/
│   │   ├── claim-destination-tip.tsx
│   │   └── …
│   └── lib/
│       ├── constants.ts            # Chain registry (source of truth)
│       ├── contracts.ts
│       ├── payout-status.ts        # Client-safe status helpers
│       ├── payout-status-db.ts     # Server SQL sync (do not import from client)
│       └── …
│
├── zk/
│   ├── circuits/src/
│   │   ├── deposit.nr
│   │   ├── withdraw.nr / main.nr
│   │   └── pay.nr
│   ├── contract/
│   │   ├── PoolRouter.sol
│   │   ├── ShieldedPool.sol
│   │   ├── DepositVerifier.sol
│   │   └── WithdrawVerifier.sol
│   ├── docs/
│   │   ├── arbitrary-amounts-multitoken.md   # Current on-chain model
│   │   ├── build-and-deploy.md
│   │   └── …
│   └── script/
│       ├── Deploy.s.sol            # DeployMultiPool, …
│       ├── DeployDepositVerifier.s.sol
│       └── AddPool.s.sol           # Add one pool to an existing router
│
├── Dockerfile / Dockerfile.landing
├── railway.toml
└── README.md
```

---

## Getting Started

### Prerequisites

- Node.js 20+
- [Foundry](https://book.getfoundry.sh) (`forge`, `cast`, `anvil`)
- [Nargo](https://noir-lang.org/docs/getting_started/noir_installation) (Noir compiler)
- [Barretenberg](https://github.com/AztecProtocol/aztec-packages/tree/master/barretenberg/bbup) (`bb` CLI)
- PostgreSQL (local or Railway)

### Quick Start

```bash
# 1. Landing page (static marketing site)
cd landing && npm install && npm run dev -- -p 3002
```

Open [http://localhost:3002](http://localhost:3002).

```bash
# 2. Install contract dependencies
cd ../zk && forge install

# 3. Install app frontend
cd ../web && npm install

# 4. Configure environment
cp .env.example .env.local
# Fill in NEXT_PUBLIC_PARA_API_KEY, DATABASE_URL, router/pool addresses,
# ROOT_REGISTRAR_PRIVATE_KEY, and optional Alchemy AA vars

# 5. Start app (--webpack required for WASM)
npm run dev -- --webpack
```

Open [http://localhost:3000](http://localhost:3000).

### Deploy to Railway

**Landing** (`blizkperse.xyz`):

1. Railway service → **Root Directory: `landing`** (uses `landing/Dockerfile` + `landing/railway.toml`)
2. Set `NEXT_PUBLIC_APP_URL=https://app.blizkperse.xyz` (build-time)
3. Watch path: `/landing/**`
4. Do **not** use the repo-root `Dockerfile`. That image installs Noir/bb for the app and will fail or OOM on the landing service

**App** (`app.blizkperse.xyz`):

1. Deploy from GitHub + PostgreSQL (`DATABASE_URL`)
2. Set build-time `NEXT_PUBLIC_*` (Para, chains, routers/pools, Alchemy, fee bps)
3. Set runtime secrets: `ROOT_REGISTRAR_PRIVATE_KEY`, DB, etc.
4. Watch path: `/web/**`
5. Build uses `--webpack` (see `Dockerfile`)

---

## Documentation

### Architecture & Frontend

| File | Description |
| --- | --- |
| [`docs/technical_spec.md`](docs/technical_spec.md) | Architecture, contracts, DB, payout status rules, deployment |
| [`docs/integration_guide.md`](docs/integration_guide.md) | Frontend ↔ ZK ↔ Router wiring |
| [`web/README.md`](web/README.md) | App setup, env vars, structure |
| [`sql/schema.sql`](sql/schema.sql) | PostgreSQL schema |

### ZK Circuits & Contracts

| File | Description |
| --- | --- |
| [`zk/docs/arbitrary-amounts-multitoken.md`](zk/docs/arbitrary-amounts-multitoken.md) | **Current** PoolRouter / multi-token / fee / registrar model |
| [`zk/docs/private-amounts-and-batch-deposit.md`](zk/docs/private-amounts-and-batch-deposit.md) | **Proposed** private withdraw amounts (denominations) + `depositBatch` |
| [`zk/docs/native-burn-mint-exits.md`](zk/docs/native-burn-mint-exits.md) | **Later** claim-time USDC CCTP + USDT0 exits (asset/chain + fees) |
| [`zk/README.md`](zk/README.md) | Noir + Foundry setup, deploy scripts, addresses |
| [`zk/docs/build-and-deploy.md`](zk/docs/build-and-deploy.md) | Verifier compilation checklist |
| [`zk/docs/demo-deposit-withdraw.md`](zk/docs/demo-deposit-withdraw.md) | CLI demo (may describe legacy single-pool flow) |
| [`zk/docs/test-deposit-withdraw.md`](zk/docs/test-deposit-withdraw.md) | On-chain testing notes |
| [`zk/docs/testnet-deploy.md`](zk/docs/testnet-deploy.md) | Testnet notes |

### Brand & Design

| File | Description |
| --- | --- |
| [`docs/brand_kit.md`](docs/brand_kit.md) | Color palette, typography, chain-adaptive theming |

---

## Team

- [**0xj4an**](https://github.com/0xj4an) - Dev Lead, Frontend, Product
- [**ArturVargas**](https://github.com/ArturVargas) - ZK Circuits, Contracts, Deploy Scripts
