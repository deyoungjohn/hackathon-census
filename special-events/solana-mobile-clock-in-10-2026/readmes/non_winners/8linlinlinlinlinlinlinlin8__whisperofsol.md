# Whisper of Sol — Android dApp Source Code

**Encrypted, on-chain messaging for Solana Mobile.**

Whisper of Sol is a mobile-first messenger that runs entirely on a Solana
Seeker. Every message is sealed on device, written to the Solana devnet
program, and readable only by the intended recipient. There is no server-side
plaintext, no email address, and no phone number.

This repository contains the Android client source code for the app.

---

## What it does

- **End-to-end encryption on device.** X25519 key agreement (RFC 7748 /
  RFC 8032 Ed25519 to X25519 conversion) with AES-256-GCM, 12-byte nonce,
  128-bit auth tag. The plaintext never leaves the handset.
- **Real on-chain state.** Every whisper creates a program account. The
  whisper ID, nonce, fee, and the shared treasury and prize-pool balances are
  all readable on the Solana explorer.
- **Mobile Wallet Adapter.** Wallet connection, signing, and transaction
  approval run through the Solana Mobile Wallet Adapter client library. No
  seed phrase is ever handled by the app.
- **Seed Vault only.** The wallet flow is restricted to the Seeker Seed Vault,
  so the private key never enters the app process.
- **Shared prize pool.** A flat per-send fee accumulates into an on-chain
  treasury, and unlocked whispers enter a prize draw.
- **Five UI locales.** System language, English, Simplified Chinese,
  Traditional Chinese, and Japanese, switched without recreating the activity.

## On-chain program (devnet)

| | |
|---|---|
| Program ID | `CCTfaFAHLPHQJrEcfKvvbeCKoEL2S5uFogev2DUo1kKw` |
| Program version | v1.9.0 |
| Cluster | devnet |
| RPC endpoint | `https://api.devnet.solana.com` |
| Program owner | `BPFLoaderUpgradeab1e11111111111111111111111` |
| Explorer | <https://explorer.solana.com/address/CCTfaFAHLPHQJrEcfKvvbeCKoEL2S5uFogev2DUo1kKw?cluster=devnet> |

### Fee model

The program charges a flat `SEND_MESSAGE_FEE` of **3,000,000 lamports
(0.003 SOL)** per send, plus the Solana network fee and the rent for the
recipient account. The amount confirmed in the wallet is the authoritative
one.

> **Known display limitation.** The *FEE PREVIEW* card on the Send screen
> (`ui/screens/SendWhisperScreen.kt`) renders static placeholder strings and
> is not wired to the transaction builder, so the figure it shows does not
> track the amount the program actually charges. The on-chain fee is the
> correct one, and the wallet confirmation shows the real figure.

## Stack

- Kotlin + Jetpack Compose, Material 3
- Solana Mobile Wallet Adapter client library
  (`com.solana.mobilewalletadapter.clientlib`)
- Google Tink `subtle.X25519` + `javax.crypto` AES-256-GCM
- Solana JSON-RPC over HTTPS (Ktor)
- In-app locale switcher via `resources.updateConfiguration` + Compose state
  (no `activity.recreate()`)

## Build

```bash
cd dapp
./gradlew :app:assembleDebug
# output: dapp/app/build/outputs/apk/debug/app-debug.apk
```

Requirements: JDK 17, Android SDK with compileSdk 37. `minSdk` 24,
`targetSdk` 37.

| | |
|---|---|
| `applicationId` | `com.linmjt.whisperofsol` (debug variant appends `.debug`) |
| `versionName` | `3.0.22` |
| `versionCode` | `121` |

## Prebuilt APK

The binary evaluated for this submission:

| | |
|---|---|
| File | `whisperofsol-devnet-debug.apk` |
| Size | 48,285,185 bytes |
| SHA-256 | `91d218941b40f31dbb7fe17749d25c8a6441ee83d1e07adc44d30b3e2de46a11` |
| Target | Solana Seeker (physical device; the wallet flow requires the Seed Vault) |

```bash
sha256sum whisperofsol-devnet-debug.apk
adb install whisperofsol-devnet-debug.apk
```

The APK is signed with a v2/v3 signing block.

## Submission artifacts

- **Demo video** — a 3-minute (180 s) walkthrough recorded on a physical
  Seeker, covering connect, dashboard, encrypt, send, fee, approve, and
  on-chain verification.
- **Pitch deck** — submitted with the hackathon entry.

## Repository layout

```
whisperofsol/
├── LICENSE
├── README.md
└── dapp/                                  <- Android Studio project root
    ├── build.gradle.kts
    ├── settings.gradle.kts
    ├── gradle.properties
    ├── gradlew / gradlew.bat
    ├── gradle/wrapper/
    └── app/
        ├── build.gradle.kts
        ├── proguard-rules.kts
        └── src/main/
            ├── AndroidManifest.xml
            ├── kotlin/com/linmjt/whisperofsol/
            │   ├── MainActivity.kt
            │   ├── WhisperOfSolApp.kt
            │   ├── crypto/        WhisperCrypto.kt, WhisperKeyStore.kt
            │   ├── data/          WalletRepository.kt, WhisperIdRepository.kt
            │   ├── service/       WhisperService.kt, NonceAccountService.kt
            │   ├── ui/
            │   │   ├── LanguageState.kt, UiStrings.kt, AddressBook.kt
            │   │   ├── components/  BrandLogo, Christmas*, GradientButton,
            │   │   │               PostSendDialog, AddressBook*
            │   │   ├── navigation/ Routes
            │   │   ├── screens/     Main, Wallet, SendWhisper, Inbox, Rules,
            │   │   │               Settings, AddressBook, QrScanner
            │   │   ├── theme/       Color, Type, Theme, Shape, ComponentDefaults
            │   │   └── viewmodel/   HomeViewModel
            │   └── util/          Base58, Logger, SeedVaultOnlySender, WsolLog
            └── res/
                ├── drawable/
                ├── values/            (en)
                ├── values-ja/
                ├── values-zh-rCN/
                ├── values-zh-rTW/
                └── xml/
```

## What is not in this repository, and why

| excluded | reason |
|----------|--------|
| Solana program source (Anchor / Rust) | Not part of the Android client. The deployed program ID is listed above and can be verified on the devnet explorer. |
| Wallet deploy keypair | Secrets are never committed. |
| `dockerfile`, `docker-compose.yml`, `scripts/`, `wiki/` | Local development environment scaffolding, not part of the dApp. |
| `dapp/build/`, `dapp/app/build/` | Gradle build artifacts; regenerated by `./gradlew assembleDebug`. |
| `dapp/.gradle/`, `dapp/.kotlin/` | Build tool caches. |
| `dapp/output/`, `dapp/dist/` | APK and packaging output. |
| `dapp/app/src/test/` | Headless screenshot tests, useful in development, not required to build the APK. |
| PNG debug dumps and `dapp/screenshots/` | On-device debugging artefacts. |

## Commit convention

Commit messages follow Conventional Commits, scoped by app version:

```
feat(v3.0.22): add address book quick re-send
fix(v3.0.21): force Seed Vault without chooser
style(v3.0.20): tune gradient border contrast
```
