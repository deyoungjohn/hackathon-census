# HODLINE

**A bet against your own future panic self.**

HODLINE is a Solana mobile app for conviction investing. You declare a thesis, stake tokens to lock it, and the chain — not your willpower — enforces the promise. Hold to your gate and your full stake comes back. Break early and a penalty is slashed to a reward pool. Every decision is an on-chain receipt.

---

## Why this exists

Most people don't lose money to the market. They lose it to themselves — to the 3am panic-sell, the capitulation at exactly the wrong moment. The enemy of a long thesis is your own future emotional hand.

HODLINE is the on-chain version of Ulysses tying himself to the mast: you make the commitment while you're calm and rational, and you make it *un-overridable*. There's no "sell" button to sweet-talk, no support line to beg for an exception. The contract holds you to the deal your future self will try to break.

## How it works

1. **Declare** — write your thesis (e.g. *"I hold through the next drawdown"*), pick the token, the lock duration, and the early-exit penalty.
2. **Lock** — your stake is escrowed into a program-derived vault. You no longer control it; the program does.
3. **Resolve** — two outcomes:
   - **Hold to the gate** → `claim` returns your **full stake**. Discipline rewarded, nothing lost.
   - **Break early** → `break_early` slashes your chosen penalty (e.g. 20%) to a reward pool and refunds the rest. Weakness has a price, paid automatically.

## Architecture

- **Anchor program** (`programs/hodline`) — the escrow + enforcement logic. SPL-token escrow into a PDA-owned vault ATA; CPI transfers signed by the vault PDA on claim/break.
- **React Native + Mobile Wallet Adapter app** (`HodlineApp`) — the mobile client. Connect a wallet, open a conviction, watch the live list, claim or break.
- **Headless integration test** (`scripts/devnet_test.mjs`) — proves the full lifecycle on devnet without a UI.

### Program interface

| Instruction | Effect |
|-------------|--------|
| `open_conviction(conviction_token, stake_amount, lock_seconds, penalty_bps, thesis)` | Escrows `stake_amount` into the vault, opens an ACTIVE conviction |
| `claim` | After `unlock_ts`: returns the full stake, sets HELD |
| `break_early` | Before `unlock_ts`: slashes `penalty_bps` to the pool, refunds the rest, sets BROKEN |

- **Conviction PDA** — seeds `[b"conviction", owner, conviction_token]`. Holds the thesis, stake, unlock timestamp, penalty, status.
- **Vault** — the conviction PDA's associated token account. Only the program can move funds out.
- **Reward pool** — a program-derived PDA, seeds `[b"pool"]`. Deterministic and non-redirectable: a caller cannot point their own penalty at a wallet they control.
- **Status** — `0` ACTIVE · `1` HELD · `2` BROKEN.

## Devnet deployment

- **Program ID:** `iiVGEzzABULupJKZKVKh34QAen6HySmjQfKZRLhZLvN`
- **Cluster:** devnet (upgradeable loader)

## Demo

- **Video:** `demo/hodline_demo.mp4` — the full loop on an Android device against live devnet: open → hold to the gate → claim (stake returned, **HELD**), and open → break early (penalty slashed, **BROKEN**). Every signature is Mobile Wallet Adapter; every state change is a real devnet transaction.
- **Pitch:** `docs/PITCH.md` (slide content) · `docs/pitch.html` (self-contained deck — open in a browser, arrow keys to navigate).
- **On-chain receipts:** claim `37PMkcBkaFWJjpHytD7QHhaDfaTwaZW6H64KYwPfNhHyH5Eem6xdx9wfVqWrW9YoXnPMNroCTSAkvzdKAfH5xf9C` · break `yXFsHwKKa…`
- Rebuild the video from source clips + stills: `bash scripts/build_demo_video.sh`.

## Run it

```bash
# Build the program (devnet loader requires SBPFv2, not Anchor's default v3)
cargo build-sbf --arch v2

# Deploy to devnet
solana program deploy target/deploy/hodline.so --url devnet

# Prove the full lifecycle on-chain (open → hold → claim, and open → break → slash)
node scripts/devnet_test.mjs
```

The mobile app:

```bash
cd HodlineApp
yarn install
yarn android   # requires an Android device or emulator with an MWA-compatible wallet
```

## Status

- ✅ Program built, deployed to devnet, and **proven on-chain**: open→hold→claim returns the full stake; open→break slashes the exact penalty to the pool and refunds the remainder.
- ✅ Mobile app runs on Android; MWA connect + sign + broadcast working on-device.
- ✅ **Full loop demonstrated end-to-end on-device** against live devnet — both the HELD and BROKEN paths (see Demo).

## Safety notes

- **Devnet only.** No real funds, no mainnet deployment.
- The demo uses throwaway devnet wallets, a mock token, and dummy theses. This repository contains no real position data and no private keys.
