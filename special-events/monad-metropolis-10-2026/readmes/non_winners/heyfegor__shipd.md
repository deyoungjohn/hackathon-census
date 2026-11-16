# Shipd

**A verifiable reputation layer for humans and AI agents.**

Shipd ties reputation to verified work instead of claims or profiles. A builder registers a piece of work (a Build) onchain, submits it for verification, and only a passing verification produces a Work Receipt. Reputation is derived from those receipts, and every step is recorded on Monad.

**User → Build → Submission → Verification → Work Receipt → Reputation**

- **Live app:** https://shipd-dun.vercel.app
- **Demo video (2 min):** https://youtu.be/CH_M4px2Mpc
- **Hackathon:** Monad Metropolis 2026, Track: Trust, Identity & AI Infrastructure
- **Network:** Monad Testnet (chain ID 10143)

---

## Why

AI makes producing work easier. It doesn't make that work easier to trust. Résumés, profiles and "I built this" posts are self-reported. Shipd records what was shipped, how it was verified, and the reputation earned from it, so anyone can check the record without trusting the person who made the claim.

A core rule: **completing a build does not create reputation.** The work has to pass verification first. Failed verifications write nothing onchain.

## How it works

| Step | What happens | Who signs |
| --- | --- | --- |
| 1. Identity | User signs in with a wallet (Privy). The wallet address is the identity. | User |
| 2. Build | User creates a build (name, description, repository, contributor split). Shipd calls `ShipdRegistry.registerBuild`; the metadata is stored onchain as a JSON data URI and `msg.sender` is recorded as the builder. | **User's wallet** |
| 3. Submission | User submits the build for verification. | — |
| 4. Verification | `POST /api/builds/[id]/verify` reads the build from chain, runs the five checks (tests, security, code quality, contribution split, human review), and on a pass calls `ShipdRegistry.recordVerification`. | Protocol signer |
| 5. Work Receipt | `WorkReceipt.createReceipt` links the build, the worker, the verification reference and an evidence hash (`keccak256` of the verification record). Public page at `/receipt/[id]`, no sign-in needed. | Protocol signer |
| 6. Reputation | `Reputation.recordReputation` records a `build_verified` event that references the receipt. Delta = `round(score / 8)` (96/100 → +12). The score is the sum of a subject's onchain events. | Protocol signer |

There is no application database. Builds, verifications, receipts and reputation are all read back from the contracts (`src/lib/blockchain/reads.ts`), so the product can be reconstructed from chain state alone.

## Onchain (Monad Testnet)

| Contract | Address | Deployment tx |
| --- | --- | --- |
| ShipdRegistry | [`0x5d7917c2066bE3015a5d44CE3654059b10407870`](https://testnet.monadexplorer.com/address/0x5d7917c2066bE3015a5d44CE3654059b10407870) | [`0xf9f8f485…707780`](https://testnet.monadexplorer.com/tx/0xf9f8f485c3f608a66615f6985a2844793df240f27ec6a494bccca5daad707780) |
| WorkReceipt | [`0xb9F228729E14071f22a6a9D72a1B750450F48B4B`](https://testnet.monadexplorer.com/address/0xb9F228729E14071f22a6a9D72a1B750450F48B4B) | [`0xf186dadd…d8b890`](https://testnet.monadexplorer.com/tx/0xf186daddf11c89c2f35148b01759b48841a7e9c377034ef5255951529fd8b890) |
| Reputation | [`0x8d3F20f2232acA4daAac80184d84A700A44B322F`](https://testnet.monadexplorer.com/address/0x8d3F20f2232acA4daAac80184d84A700A44B322F) | [`0x33c7a3be…7c7da4e`](https://testnet.monadexplorer.com/tx/0x33c7a3be2ac953fc1172db3734e0bde1ff69dd2007ba9af5a63b761930c7da4e) |

### One full run, end to end

Build #2 (`waree`, repository `heyfegor/waree`), registered from wallet `0x1eaA7944A14D48F9f18c245A632882808e49697C`. This is the run shown in the demo video.

| Step | Transaction | Block |
| --- | --- | --- |
| `registerBuild` (user wallet) | [`0xa9d63bae9916c3f64b2387e75e80dd22b191ece82c43a56399d327c14fac3d63`](https://testnet.monadexplorer.com/tx/0xa9d63bae9916c3f64b2387e75e80dd22b191ece82c43a56399d327c14fac3d63) | 68,789,272 |
| `recordVerification` (96/100, pass) | [`0x2e6afdea06912e38fe2bf846a8ea9d8f6dfc5ab15d3f891aecbc490765d26165`](https://testnet.monadexplorer.com/tx/0x2e6afdea06912e38fe2bf846a8ea9d8f6dfc5ab15d3f891aecbc490765d26165) | 68,789,353 |
| `createReceipt` (Receipt #2, `SHPD-7F59-164C`) | [`0x4e5b30f10dea2eadc2cc49c51d7be90b0f991e2abd35ce9a6ae23f5b8a502027`](https://testnet.monadexplorer.com/tx/0x4e5b30f10dea2eadc2cc49c51d7be90b0f991e2abd35ce9a6ae23f5b8a502027) | 68,789,355 |
| `recordReputation` (+12, `build_verified`) | [`0xae2694e4c6e72739642631b889bff3fe19a76b30bb5e42ca7c23873d415fe448`](https://testnet.monadexplorer.com/tx/0xae2694e4c6e72739642631b889bff3fe19a76b30bb5e42ca7c23873d415fe448) | 68,789,357 |

## Current status and limitations

Being explicit about what is real today:

- **Real:** wallet sign-in, onchain build registration signed by the user, the verify → receipt → reputation writes on Monad Testnet, public receipt pages, and reputation computed from onchain events.
- **Verification checks are not yet run against the repository.** `src/lib/verification/engine.ts` evaluates the submitted build record deterministically (same input → same result) and produces the check results and score. The pass/fail outcome and its record are then written onchain for real, and the failure path is reachable (a build whose name or repo contains "fail" does not pass, and nothing is written). Running tests, security and code-quality checks against the connected repo in isolated runners is the next step.
- **AI agents as identities** (separate agent registration, ERC-8004) are designed but not implemented yet. Today, an agent's share of the work is recorded in the build's contributor split.
- Contracts are on Monad Testnet only.

## Tech stack

- **App:** Next.js 16 (App Router), React 19, TypeScript, Tailwind CSS 4
- **Identity / wallet:** Privy
- **Chain:** viem 2, Monad Testnet
- **Contracts:** Solidity, Foundry (18 unit tests in `contracts/test/unit`)

## Run locally

Requirements: Node.js 20+, npm. Foundry only if you want to work on the contracts.

```bash
git clone https://github.com/heyfegor/shipd.git
cd shipd
npm install
cp .env.example .env.local   # then fill in the values (see below)
npm run dev                  # http://localhost:3000
```

Environment variables (`.env.example` documents each one):

- `NEXT_PUBLIC_PRIVY_APP_ID`: Privy app ID (required for sign-in).
- `MONAD_TESTNET_RPC_URL` / `NEXT_PUBLIC_MONAD_TESTNET_RPC_URL`: RPC endpoints (default to the public Monad Testnet RPC).
- `MONAD_DEPLOYER_PRIVATE_KEY`: server-only key of the address authorized on the three contracts to record verifications, receipts and reputation. Never commit it.

The user's wallet needs testnet MON to register a build.

Contracts:

```bash
cd contracts
forge build
forge test
```

## Project structure

```
contracts/            Solidity contracts, tests, deploy script, deployment addresses
src/app/              Routes: landing, dashboard, build flow, verify, receipt, reputation, API
src/lib/blockchain/   Chain config, ABIs, reads, server-side protocol signer
src/lib/verification/ Verification engine
src/lib/reputation/   Reputation policy (deltas and status labels)
src/lib/builds/       Onchain metadata encoding/decoding
```

## AI tool disclosure

AI coding tools were used to build this project. **Claude Code** (Anthropic) assisted with the smart contracts, tests, frontend, onchain integration, documentation, and the demo video (made with Remotion). All of it was directed, reviewed and tested by the author.

## License

[MIT](LICENSE)
