# Proofly Mobile

Proofly Mobile is an Expo/React Native app designed for RWA (real-world asset) verification experiences on Solana. The project demonstrates a mobile-first workflow for asset discovery, issuer trust checks, wallet interaction, evidence review, and verification status display.

This README provides a clear developer workflow for running the app in development mode and preparing it for submission to a Solana dApp storefront or similar app marketplace.

## 1. Overview

The app includes:

- Expo Router-based mobile screens
- Onboarding and dashboard flows
- Asset discovery and passport views
- Solana verification logic and demo-trust modeling
- Demo data clearly labeled as non-production records
- Mobile-first UI for a premium crypto-fintech experience

## 2. Prerequisites

Before running the app, make sure the following are installed:

- Node.js 20+ recommended
- npm (or Bun if preferred)
- Expo CLI via the local project toolchain
- Android Studio and Android Emulator, or Xcode for iOS development
- A connected physical device or emulator

Verify your environment:

```bash
node -v
npm -v
```

## 3. Project Setup

From the project root:

```bash
cd apps/mobile
npm install
```

If you need to align dependencies to Expo SDK 57, use Expo's package manager flow instead of raw npm installs for Expo packages:

```bash
npx expo install
```

If dependency mismatches appear, run:

```bash
npx expo install --fix
```

## 4. Development Mode

Follow these steps to run the app locally in development mode.

### Step 1: Start the Expo development server

```bash
cd apps/mobile
npx expo start
```

This starts the Metro bundler and shows a QR code in the terminal.

### Step 2: Run on Android

If you are using an Android emulator or connected Android device:

```bash
cd apps/mobile
npx expo start --android
```

### Step 3: Run on iOS

If you are on macOS and have an iOS simulator available:

```bash
cd apps/mobile
npx expo start --ios
```

### Step 4: Use Expo Go or a dev build

For normal development:

- Scan the QR code with the Expo Go app on your phone, or
- Use a simulator connected to the Metro bundler

For native modules or wallet-related features that require custom native support:

```bash
npx expo run:android
```

or

```bash
npx expo run:ios
```

### Step 5: Verify the app is healthy

Before shipping or continuing development, run:

```bash
cd apps/mobile
npx expo lint
npx tsc --noEmit
npx vitest run src/services/solana.test.ts
```

Optional health check:

```bash
npx expo-doctor
```

## 5. Local Development Workflow

Recommended day-to-day workflow:

1. Open the app in a simulator or device.
2. Start Expo with `npx expo start`.
3. Make changes in `src/`.
4. Reload the app using the development tools.
5. Validate TypeScript and linting after major changes.
6. Test the Solana validation and demo verification logic separately.

## 6. Project Structure

```text
apps/mobile/
├── app.json
├── index.ts
├── package.json
├── README.md
├── src/
│   ├── app/
│   ├── components/
│   ├── data/
│   ├── services/
│   ├── types.ts
│   └── ...
├── jest.config.js
├── jest.setup.js
├── eslint.config.js
└── tsconfig.json
```

Key folders:

- `src/app/` — Expo Router screens
- `src/components/` — reusable UI building blocks
- `src/data/` — demo asset and issuer records
- `src/services/` — validation and Solana-related business logic
- `src/types.ts` — shared data types

## 7. Solana and Trust Model Notes

This app intentionally uses a conservative trust model:

- On-chain facts are validated separately from issuer claims.
- Address, cluster, and evidence checks are validated with defensive logic.
- Demo assets are clearly marked as not legal title proof.
- Legal disclaimers are displayed to prevent users from mistaking demo data for real legal evidence.

This is important for real-world compliance and user trust.

## 8. Production Build Preparation

Before deploying to a marketplace or dApp storefront, complete the following checklist:

### Required items

- Replace placeholder assets and metadata
- Confirm wallet support for your target wallet providers
- Review and validate all Solana addresses and cluster logic
- Remove or clearly separate demo data from production data
- Ensure privacy policy, terms, and support links are available
- Add screenshots and app descriptions for listing pages
- Confirm the app works on the target mobile platforms

### Production build commands

```bash
cd apps/mobile
npx expo export --platform android
```

For full native builds, use EAS:

```bash
npx eas-cli@latest login
npx eas-cli@latest build --platform android --profile production
```

For iOS:

```bash
npx eas-cli@latest build --platform ios --profile production
```

If you do not yet have EAS configured, initialize it first:

```bash
npx eas-cli@latest build:configure
```

## 9. Deployment to the Solana dApp Store

The exact submission flow may vary depending on the storefront or ecosystem partner. Use the following step-by-step checklist for a Solana dApp Store or dApp marketplace submission.

### Step 1: Prepare the app metadata

Create the following before submission:

- App name and short description
- Full product description
- Category (for example: DeFi, Wallet, Identity, RWA, Utility)
- App icon and feature graphics
- Screenshots for mobile devices
- Privacy policy URL
- Support email or contact page
- Website or landing page
- GitHub or source link (if applicable)

### Step 2: Validate wallet and Solana compatibility

Confirm the app supports the wallet flows your users need:

- Phantom
- Solflare
- Backpack
- Wallet adapter-compatible flows

Check:

- session handling
- secure signing flows
- safe RPC or cluster configuration
- fallback behavior when wallets are unavailable

### Step 3: Review security and compliance requirements

Before submission, review the following:

- No hardcoded secrets or private keys
- Secure handling of wallet connections
- Clear indication of demo vs production data
- Clear legal/privacy language
- Platform-specific privacy requirements
- Proper API and RPC endpoint configuration

### Step 4: Build a production package

Use EAS or the Expo build pipeline to generate the production artifact:

```bash
cd apps/mobile
npx eas-cli@latest build --platform all --profile production
```

This creates the build artifacts required for app store or marketplace review.

### Step 5: Create the dApp submission package

Prepare the submission bundle with:

- final app binary or build artifact
- app icon and screenshots
- listing description and metadata
- privacy policy and support details
- screenshots showing wallet flows and verification screens
- any required Solana ecosystem identifiers

### Step 6: Submit to the dApp store

Submit the application through the target platform’s dashboard or listing portal. Provide:

- store listing content
- technical metadata
- app bundle or build artifact
- wallet and security notes
- support and contact information

### Step 7: Wait for review and resolve issues

Once submitted:

- monitor the reviewer feedback
- fix compliance, security, or app-quality issues
- re-submit only after validation passes
- update screenshots and metadata if required

### Step 8: Publish and monitor

After approval:

- publish the listing
- track adoption, wallet activity, and crash logs
- monitor reviews and support issues
- plan the next update cycle based on feedback

## 10. Recommended Commands Summary

```bash
cd apps/mobile
npm install
npx expo start
npx expo start --android
npx expo start --ios
npx expo lint
npx tsc --noEmit
npx vitest run src/services/solana.test.ts
npx expo-doctor
npx eas-cli@latest build --platform all --profile production
```

## 11. Notes

This project is a demo MVP and should not be treated as a production legal or financial platform without additional compliance, legal review, and production-grade backend integration. The app is intended to demonstrate polished onboarding, asset verification UX, and Solana-aware trust flows in a realistic mobile product environment.
