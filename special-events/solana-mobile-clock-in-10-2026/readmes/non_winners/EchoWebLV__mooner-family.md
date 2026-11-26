<p align="center"><img src="assets/mooner.svg" width="120" alt="Mooner logo"></p>

# Mooner

Mooner is a token launchpad on Solana where a coin launches together. People chip in SOL to a pool before the coin exists. When the pool fills, one transaction creates the coin's Meteora pool and makes a single buy for everyone, so every member pays the same price and gets tokens in proportion to their SOL. A bot that buys right after launch pays a snipe tax that starts at 98.95%.

It runs on the web and as a native Android app, which also supports the Solana Seeker.

- Website: [mooner.family](https://mooner.family)
- Web app: [app.mooner.family](https://app.mooner.family)
- Android app: [mooner.apk](https://github.com/EchoWebLV/mooner-family/releases/latest/download/mooner.apk) from the latest release
- Presale program on mainnet: [`6iCH5T57amKEmbxU7sNrfnYC5BYyjGWTW8mayEAz7Lpa`](https://solscan.io/account/6iCH5T57amKEmbxU7sNrfnYC5BYyjGWTW8mayEAz7Lpa)

## How a launch works

1. A creator opens a pool for a new coin and takes the first seat.
2. Others join. Joining moves your SOL into the program on Solana. After that, how much of it you commit is tracked on a MagicBlock Ephemeral Rollup, where changing it costs no fee.
3. When the pool is full, the keeper sends one transaction. It creates the coin's Meteora Dynamic Bonding Curve pool and buys with all the pooled SOL in one top-level buy, which pays Meteora's 1% minimum fee.
4. The tokens land in the program's vault. The keeper sends each member their share once the snipe tax is over: 98.95% in the first second, 21.39% at 1 s, 4.63% at 2 s, then 1% from 3 s.
5. A pool that doesn't fill within an hour, or doesn't launch within 15 minutes of filling, fails, and everyone takes their SOL back.

After launch, the Android app trades the coin through Jupiter, which routes into its Meteora pool.

While we test, the mainnet build uses a 0.5 SOL pool with seats of 0.1 to 0.5 SOL (`programs/presale/src/consts.rs`).

## What's in the repo

| Folder | What it is |
|---|---|
| `programs/presale` | The on-chain program, native Rust on `solana-program` 4. LiteSVM tests in `litesvm/`. |
| `engine` | Node: transaction builders and decoders, the server (gate co-signer, mint issuer, keeper, API) and the devnet canary. |
| `web` | The web app: React and Vite, with Privy sign-in. The engine server serves its build. |
| `mobile` | The Android app: Expo and React Native, with Mobile Wallet Adapter and Seed Vault. |
| `site` | The waitlist site at mooner.family (Node and SQLite). |
| `deploy` | Dockerfiles and scripts for Railway. |
| `launch-test` | The first Meteora launch scripts and MagicBlock speed runs. |
| `docs/superpowers` | Specs, plans and the pitch deck. |
| `assets`, `art` | The logo and artwork. |

## Run it

The program needs the Solana CLI (`cargo build-sbf`). Build it, then run the LiteSVM tests against the build:

```bash
cd programs/presale && cargo build-sbf
```

```bash
cd programs/presale/litesvm && cargo test
```

Engine tests run against a fake chain:

```bash
cd engine && npm install && npm test
```

The server needs `MOONER_RPC` and `PINATA_JWT` in `engine/.env` and the deployment files in `engine/.mainnet/`. Setup is in [`engine/server/README.md`](engine/server/README.md), and the devnet canary in [`engine/CANARY.md`](engine/CANARY.md).

```bash
cd engine && npm run server:check && npm run server
```

The web app needs `VITE_PRIVY_APP_ID` in `web/.env`:

```bash
cd web && npm install && npm run dev
```

The Android app runs on a device or emulator:

```bash
cd mobile && npm install && npm run android
```

```bash
cd mobile && npm test
```

The waitlist site is described in [`site/README.md`](site/README.md):

```bash
node --disable-warning=ExperimentalWarning site/server.mjs
```

## Built with

Solana, MagicBlock Ephemeral Rollups, Meteora Dynamic Bonding Curve, Jupiter, Solana Mobile Stack (Mobile Wallet Adapter, Seed Vault), Expo and React Native, React and Vite, Privy, Node.js, SQLite and Pinata (IPFS).
