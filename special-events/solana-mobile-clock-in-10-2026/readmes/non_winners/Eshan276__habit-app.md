# habiT

**Good habit, great yield.** Lock money behind a habit. Prove it every day with your phone's camera or sensors. AI and the community check your proof. Every miss sends part of your pledge to a charity (or an anti-charity) of your choice. Finish and you get your money back, plus the yield it earned while locked.

## How it works

1. **Pledge.** Pick a habit, a schedule (e.g. gym 5×/week), a duration (2–8 weeks), an amount, a difficulty mode and where forfeits go.
2. **Lock.** Your USDC goes into an on-chain vault. On mainnet it's held as USDY (tokenized US T-bills, ~4.65% APY) so it earns while locked.
3. **Clock in.** Each required day, submit proof from inside the app: **Auto** (steps from Health Connect), **Place** (be at your gym) or **Snap** (in-app camera with a random prompt).
4. **Verify.** AI checks every proof instantly. The community jury checks anything the AI isn't sure about, and anyone can challenge a pass.
5. **Miss → forfeit.** How much a miss costs depends on the mode you chose. It's paid out on-chain the night you miss.
6. **Finish.** You get back your deposit minus forfeits, plus all the yield, a badge for your mode and an SKR bonus.

## Difficulty modes

| Mode | Rest days | A miss costs |
|---|---|---|
| 🌱 Chill | 2 | one slice |
| 🔥 Strict | 0 | one slice |
| 💀 Hardcore | 0 | everything left, pledge ends |
| Custom | 0–5 | slice, double slice, or everything |

slice = pledge ÷ number of required check-ins.

## Try it

- **Android APK (devnet):** https://expo.dev/artifacts/eas/or_w4iEiqQwIUH-I8p1Ridh4_Pf8Q3qblD7Rmx1yHOs.apk
- Install a Solana wallet (Solflare works well), switch it to **Devnet**, open habiT, connect, tap **Get test USDC**, and make a **demo pledge** (3-minute days).
- The app talks to the verifier at `https://habit-verifier.vercel.app` (see `server/`).

## Docs

- [docs/PRODUCT_DESIGN.md](docs/PRODUCT_DESIGN.md): rules, modes, forfeit maths, verification flow, jury, edge cases
- [docs/IMPLEMENTATION.md](docs/IMPLEMENTATION.md): architecture, on-chain accounts and instructions, verifier service, app screens, build plan
- [docs/HACKATHON.md](docs/HACKATHON.md): where to submit, judging fit, prize strategy, risks

## Repo layout

```
habit/
├── anchor/programs/habit/   # Anchor program: pledges, proofs, jury, forfeits, settlement (+ unit tests in logic.rs)
├── anchor/scripts/          # devnet.ts (setup + e2e), smoke.ts (drives the verifier like the app), ops.ts
├── server/                  # Serverless verifier for Vercel: same API + /tick crank, Vercel Blob storage, deploy.sh
├── verifier/                # Long-running local verifier (Node): challenges, Claude vision check, jury, crank
├── src/                     # Expo app: Today, New pledge, Snap (camera), Pledge detail, Jury, Wallet
└── docs/
```

## Devnet deployment

| | Address |
|---|---|
| Program | `9dhsYeptMgQDcKuHmrHqLgwU7KhB3EYEBMQfrTtirhzZ` |
| Config PDA (mint authority for both test mints) | `5aBxox4VBAKVBLPKbxLmapiyX4tztJdPP8Et72PeRHk6` |
| Test USDC (Token-2022, "USD Coin", 6 dp) | `AzzczbuR3bPwN4hhN8fwZtCtjpZjqaNEo9hZPovyxKGV` |
| Test SKR (Token-2022, "Seeker (test)", 6 dp) | `34Wjw7yGgz6j2jqamSsJVjoAfXnC8aWwEZJVXzSp7oat` |
| Verifier | `Dc3pB4aVtYHcXuvDUqkxyrJMHUVumDLyUsski7coSwVw` |

Faucet: 100 test USDC per wallet per hour. Juror reward 2 SKR. Appeal fee 1 USDC. Completion bonus 10 / 25 / 60 SKR (Chill / Strict / Hardcore).
Four demo charities (2 charity, 2 anti-charity) and five practice jurors are registered. Their keys live in a local, git-ignored `credentials/` folder and are not part of this repository.

## Running it

```bash
pnpm install
cargo test -p habit --lib --manifest-path anchor/Cargo.toml   # pledge maths (modes, rest days, jury verdicts)
npx tsx anchor/scripts/devnet.ts e2e                         # full pledge on devnet with 60 s days (~4 min)

# Verifier (needs ANTHROPIC_API_KEY for the AI check; without it every proof goes to the jury)
ANTHROPIC_API_KEY=... npx tsx verifier/server.ts             # :8787
ngrok http 8787                                              # public URL for phones
npx tsx anchor/scripts/smoke.ts [photo.jpg]                  # challenge -> signed proof -> AI/jury -> verdict

# App
EAS_NO_VCS=1 npx eas build -p android --profile preview      # APK (set EXPO_PUBLIC_VERIFIER_URL in eas.json)
npx expo export --platform web                               # browser preview (read-only, demo wallet)
```

The verifier URL can also be changed inside the app (Wallet → Verifier server).

**Demo pledges** use 3-minute days (grace 45 s, jury and challenge windows 90 s), so a whole pledge plays out in one sitting.
