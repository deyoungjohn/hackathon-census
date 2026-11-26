# Solana Mobile Bootcamp

An interactive Expo + React Native onboarding app for the Solana Mobile Stack.
Eight chapters, each running real SDK code on-device.

```
01 · Overview          – the stack at a glance
02 · Connect Wallet    – MWA transact + authorize/reauthorize
03 · Account & RPC     – cluster switching, getBalance, getSlot
04 · Sign Message      – off-chain signatures (login with Solana)
05 · Airdrop           – devnet faucet
06 · Send Transaction  – versioned tx via the Memo program
07 · Ecosystem         – Seed Vault, dApp Store, Solana Pay, deep links
08 · Next Steps        – Anchor, Metaplex, scaffolds, dApp Store submit
```

## Why this app exists

Reading the docs for Solana Mobile is fine. **Watching the same MWA call land
on a real device is faster.** This app is a single APK that lets you tap
through every primitive (connect, sign, airdrop, send) and copy the snippet
straight out of the chapter you just ran into your own project.

## Architecture

```
index.js                  polyfills (Buffer, getRandomValues, URL) – MUST run first
App.tsx                   stack navigator + providers
src/providers/
  ConnectionProvider      web3.js Connection + cluster state
  AuthorizationProvider   MWA auth_token + selectedAccount lifecycle
src/screens/              one file per chapter
src/components/           Card, Button, CodeBlock, ChapterCard, …
src/lib/                  alertAndLog, format helpers
src/theme/colors.ts       brand palette
```

The two providers are the **only thing you need to lift into a real project**.
They’re ~150 lines combined and encode the whole MWA session pattern.

## Prerequisites

- **Node 20+** and **pnpm**
- An **Android device** or emulator (this app is Android-only. MWA depends on
  Android intents)
- A wallet you can target. Easy options:
  - **Phantom**, **Solflare**, or **Backpack** (install on the device)
  - The **fakewallet** APK from
    [`solana-mobile/mobile-wallet-adapter`](https://github.com/solana-mobile/mobile-wallet-adapter)
    Best for development: it logs every MWA message.
- An **Expo account** for cloud builds, *or* a working Android SDK + JDK 17 for
  local builds

## Why a dev client (and not Expo Go)?

MWA needs native Android intent handling that Expo Go does not include. You
build a custom dev client APK once, install it, and from then on `expo start
--dev-client` connects to it just like Expo Go.

## Setup

```bash
cd /Users/mikail/Desktop/solana-mobile-bootcamp
pnpm install
```

## Build the dev client

**Cloud build (easiest):**

```bash
# one-time login + project link
pnpm dlx eas-cli@latest login
pnpm dlx eas-cli@latest init   # links the project, may add `extra.eas.projectId` to app.json

pnpm build:dev                 # → builds on EAS, returns an install URL
```

Open the URL on your Android device, install the APK.

**Local build (no EAS account):**

```bash
# requires JDK 17 + Android SDK + ANDROID_HOME
pnpm build:dev:local
```

The output APK lands at `./build-*.apk`; sideload with `adb install`.

## Run

With the dev client installed and the device on the same Wi-Fi as your laptop:

```bash
pnpm start
```

Open the dev client app on the device. It will auto-connect to the Metro
bundler. Hot reload works as expected.

## Using the app

1. Chapter 02: tap **Connect wallet**. Pick your wallet from the OS sheet.
2. Chapter 03: switch cluster to `devnet`.
3. Chapter 05: request an airdrop (1 SOL).
4. Chapter 06: type a memo, tap **Sign & send**.
5. Chapter 04: sign a message, copy the base64 signature out.

Every chapter shows a `copy` button on the code block. Press it to put the
canonical snippet into your clipboard.

## Notes for production

- Replace public RPCs (devnet/mainnet) with **Helius / Triton / QuickNode**.
- Persist `auth_token` to **expo-secure-store** so users don’t reauthorize on
  every cold start.
- Set a real **APP_IDENTITY.uri** (your https URL) and host an icon at
  `<uri>/<icon>`. Wallets fetch and display it.
- Submit signed APKs to the **Solana dApp Store** via
  `@solana-mobile/dapp-store-cli`.

## License

MIT. Copy anything you want into your own builds.
