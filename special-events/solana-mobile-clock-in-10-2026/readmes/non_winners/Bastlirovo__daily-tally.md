# Daily Tally (Solana Seeker, Expo / React Native)

Formerly "SKR Dashboard" — renamed for the dApp Store to avoid brand confusion with Solana Mobile's
SKR token / Seeker names. The repo folder keeps its old name.

Read-only wallet dashboard for the Solana Seeker phone:

- connect the Seeker's Seed Vault Wallet via Mobile Wallet Adapter (MWA),
- SOL balance + USD, liquid SKR + USD, staked SKR (Solana Mobile staking program) + USD,
- per period (today / yesterday / this week / last week / current month / previous month, in the
  phone's time zone or a zone chosen in Settings): number of transactions touching the wallet,
  volume moved (|net SOL| + |net SKR|, USD at today's price) and fees paid,
- **Refresh** = balances, stake, prices and today's transactions (cheap); **Load more history** =
  fills the store back to the start of the previous month (needed once — afterwards Refresh keeps
  every period current because only new signatures are fetched),
- the last result is persisted and shown immediately on the next start, also offline / before
  the wallet is connected,
- **Settings**: appearance (dark by default, light, or follow the phone), optional Helius API key
  (stored on the phone, never in the binary), custom RPC URL, a manual wallet address (read-only mode
  without connecting), and a **daily notification**: after
  a chosen hour a background task counts today's transactions and notifies only when the count is
  below a threshold (default 50) — as a local notification and, optionally, as a message from the
  user's own Telegram bot.

Built on the official `expo-web3js-minimal` template from `npx solana-mobile@latest create`
(Expo SDK 57, React Native 0.86, `@wallet-ui/react-native-web3js` 4.3, `@solana/web3.js` 1.99).

## Project layout

```
app/index.tsx                       entry screen
components/app-providers.tsx        MobileWalletProvider (mainnet via Helius) + react-query
constants/app-config.ts             RPC URL, tuning knobs
constants/app-styles.ts             light/dark palettes + makeAppStyles(palette); no colour literals elsewhere
constants/solana.ts                 SKR mint, staking program id, account layouts
features/theme/theme-context.tsx    ThemeProvider/useTheme (Settings.theme + OS scheme); components/themed-text.tsx
features/dashboard/                 screen + useDashboard() hook (manual refetch)
features/account/                   Connect / Disconnect buttons (MWA)
lib/time-periods.ts                 period boundaries for a zone (Monday weeks); Prague closed-form rule for tests
lib/time-zone.ts                    Intl-based zone offsets, device zone detection, override validation
lib/prices.ts                       Jupiter Price v3, CoinGecko fallback
lib/balances.ts                     SOL + SKR token accounts
lib/staking.ts                      decodes UserStake / StakeConfig, computes staked SKR
lib/transactions.ts                 sync orchestration, fee-payer resolution (Helius enhanced API), bucketing
lib/history-store.ts                persistent signature store + incremental forward/backward sync
lib/helius-enhanced.ts              POST /v0/transactions (100 signatures per call)
lib/storage.ts, storage-async.ts    key-value persistence contract; AsyncStorage adapter
lib/settings.ts                     user settings + RpcConfig derivation (public / Helius / custom)
lib/daily-check.ts                  background daily transaction check (pure decision + I/O)
lib/telegram.ts                     Telegram Bot API: sendMessage / getUpdates (chat-id detection)
features/notifications/dispatch.ts  fan-out: local notification + Telegram
features/settings/                  SettingsProvider/useSettings + Settings screen (app/settings.tsx)
features/notifications/             expo-notifications helpers, background task definition
tasks/register.ts                   headless-safe global registrations, imported from index.js
lib/__tests__/                      vitest unit tests (npm test)
scripts/smoke.ts                    node smoke test of the data layer against mainnet (npm run smoke -- <ADDRESS> [today|full])
```

## Setup

```bash
npm install
cp .env.example .env         # OPTIONAL developer default for the Helius key (leave empty for release builds)
npm test                     # unit tests (period logic, staking decode, bucketing)
npm run smoke -- <YOUR_WALLET_ADDRESS> today   # data layer end-to-end from Node, no phone needed
npm run smoke -- <YOUR_WALLET_ADDRESS> full    # + full history; state persists in .smoke-store.json
```

## Run on the emulator (MWA needs a wallet app inside the emulator)

```bash
npx -y solana-mobile@latest doctor              # checks JDK / Android SDK / adb
npx solana-mobile@latest emulator create --start   # or create an AVD in Android Studio (API 36, Google APIs/Play, x86_64 on Intel / arm64 on Apple Silicon)
npx solana-mobile@latest device install fakewallet  # reference MWA wallet for testing
npm run android                                    # builds the dev client and installs it
```

## Run on the Seeker

Enable Developer options + USB debugging on the phone, plug in, `adb devices` shows it, then
`npm run android` (with the emulator stopped, or `npx expo run:android --device` to pick).
Tap **Connect** → the Seed Vault Wallet asks for approval → tap **Refresh**.

## RPC access model

- No key configured → keyless `https://api.mainnet-beta.solana.com`. Everything works; the
  per-transaction lookups behind fees/volume run at ~2 tx/s, so "Load more history" for a
  60 tx/day wallet takes 15+ minutes. Limits are per client IP — on mobile data that IP is shared
  (carrier NAT), so 429s are expected: detail resolution stops for that refresh, the counts are
  still complete, unpriced rows show `*`, and the missing details are fetched next time.
- Key in Settings (or `.env` during development) → Helius RPC + Enhanced Transactions API
  (100 fee payers per call).
- Custom RPC URL in Settings overrides the endpoint; a Helius key is still used for the enhanced API.
- **Release builds: keep `.env` empty.** `EXPO_PUBLIC_*` values are inlined into the JS bundle and
  are trivially extractable from the APK.

## Daily notification (background)

`expo-background-task` (Android WorkManager, ≥ 15 min inexact interval) runs `lib/daily-check.ts`:
once per local day, after the configured time, it syncs today's signatures (no fee payers) and
posts a notification via `expo-notifications` if the count is below the threshold. Timing is
approximate by design (Android decides when periodic work runs; Doze can delay it). The Settings
screen shows the last background run and has a "run now" test button (a test run does not consume
the day's scheduled check). Both packages are native modules → `npm install` + `npx expo run:android`
(Gradle rebuild) after pulling.

## Telegram delivery (optional)

`lib/telegram.ts` talks to the Bot API directly (`sendMessage`, `getUpdates`, `getMe`). Each user
creates a bot with @BotFather, pastes the token in Settings ("Check token" = `getMe`) and enters the
chat ID by hand (a bot cannot message a chat first; the ID comes from `getUpdates` in a browser or
a helper bot). The app never calls `getUpdates`: that acknowledges updates and would break another
program polling the same bot. The daily message goes to every enabled channel independently; a
Telegram failure is reported in the Settings diagnostics, never thrown. The token is stored in
expo-secure-store.

## dApp Store release checklist

Verified against docs.solanamobile.com/dapp-store (Sep 2026): publishing goes through the web
Publisher Portal (publish.solanamobile.com) — account + KYC/KYB, a browser-extension publisher
wallet with ~0.2 SOL (Arweave upload + App/Release NFT mints), APK upload, 3–5 business days review.

Code side (done in this repo):

- `app.json`: name **Daily Tally**, package `cz.bastlirovo.dailytally`, `versionCode` (bump per release),
  arm64-only + R8 release, `expo-notifications` icon/color, `./plugins/with-release-signing`.
- Icons in `assets/images/` (generated tally glyph), store icon `store/icon-512.png`.
- Permissions trimmed via `android.blockedPermissions` in `app.json`: no overlay
  (`SYSTEM_ALERT_WINDOW`), storage, biometric, FCM, install-referrer or launcher-badge permissions —
  what remains is INTERNET, POST_NOTIFICATIONS, VIBRATE and the WorkManager set (WAKE_LOCK,
  RECEIVE_BOOT_COMPLETED, FOREGROUND_SERVICE, ACCESS_NETWORK_STATE) for the daily check.
- Credentials in `expo-secure-store`; "Delete all app data" in Settings (policy requires a
  deletion means; credentials count as Regulated Data → encrypted at rest).
- `site/` = static site for **https://dailytally.bastlir.cz** (upload its contents to the subdomain's
  document root; see `site/README-upload.txt`): one-pager, privacy policy, EULA, MWA identity icon,
  `.well-known/assetlinks.json`.
- `store/listing.md` = listing text, review notes, screenshot plan.

Still to do by hand:

1. `scripts/create-keystore.sh` → back up keystore + passwords; put the SHA-256 into
   `site/.well-known/assetlinks.json`; export the `DAILY_TALLY_*` env vars before release builds.
2. Upload `site/` to dailytally.bastlir.cz (see `site/README-upload.txt`). Source code is public at
   github.com/bastlirovo/daily-tally (`git push`).
3. Empty `.env`, then `npx expo prebuild -p android --clean && npm run android:release`;
   `apksigner verify --print-certs` must show your key, not the debug key. Test Connect (Seed
   Vault) on the minified release build.
4. Screenshots (≥ 1080 px, same orientation): put `EXPO_PUBLIC_DEMO_DATA=1` in `.env`, `npm run android`,
   the dashboard shows fixed synthetic numbers (`lib/demo-data.ts`); `adb exec-out screencap -p > 1.png`.
   Remove the flag again before the release build. Then Portal: add dApp → New Version → sign all prompts.

## Known issues / notes

- Expo Go does **not** work — MWA uses native Kotlin modules, only dev builds (`expo run:android`).
- If the app throws `The mobile wallet adapter protocol must be used in a secure context (https)`,
  you hit solana-mobile/mobile-wallet-adapter#1302 (Metro picking the browser build). Check that
  issue for the current Metro workaround.
- Staked SKR is computed from the staking program's `UserStake` accounts (shares × global share
  price). Rewards compound into the share price; there is no separate claimable-rewards balance.
- Transaction history uses `getSignaturesForAddress` for the wallet **and** its SKR token account
  (incoming SPL transfers only reference the token account). Other tokens' incoming transfers are
  not included. Pagination stops after `AppConfig.maxSignaturePages` × 1000 signatures.
- Fee payers come from Helius Enhanced Transactions (100 per call, 1 credit each); anything it
  does not answer falls back to `getTransactions`. Results live in the signature store forever.
- History store per wallet in AsyncStorage: signatures since the start of the previous month with
  time / failed / fee payer, plus per-address cursors. Refresh uses `until = newestSig` (new
  signatures only); "Load more history" uses `before = oldestSig`. Periods whose start lies before
  the covered range show "—" instead of a partial count.
- Sizing for ~60 tx/day: full window ≈ 3 700 signatures ≈ 0.6 MB of JSON; cold start ≈ 40
  enhanced calls ≈ 25 s; a daily refresh ≈ 1 signature page + 1 enhanced call.
