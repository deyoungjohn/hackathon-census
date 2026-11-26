# ZENA Finance

**Your money clocks in. Zena works the shift. You get the paystub.**

Staking and gaming rewards on Solana. Zena expands from just a meme to an ecosystem with outside yield and revenue.

ZENA Finance is a daily savings habit for Solana Mobile, built for the
CLOCK IN hackathon. You stake, clock in once a day to keep your streak, and
read a paystub that shows exactly what your stake earned and where every
fraction of a cent went. Then Zena, a brindle boxer, runs a 20-level maze to
collect ZENA and Seeker coins. Finish 4 of 5 qualifying tasks and you unlock a
monthly skydive onto a treasure island for the loot box.

> **Everything involving money is simulated in this build.** No real funds are
> held or moved. Stakes are numbers the user picks, and yield is calculated from
> a configured rate. Signing in signs a message; it never sends a transaction.

## Try it

| What | Where |
| --- | --- |
| Android app | https://app.zena.fun/download/zena-finance.apk (also in the GitHub release) |
| The maze in a browser | https://app.zena.fun/game/ (arrow keys, space to bite; no points outside the app) |
| The skydive in a browser | https://app.zena.fun/game/skydive/ |
| The API | https://api.zena.fun/health |

The app needs a Solana wallet that supports Mobile Wallet Adapter (on an
emulator, Solana Mobile's Mock MWA Wallet works).

## What the app does

- **Sign in with a wallet.** Mobile Wallet Adapter: the server issues a
  one-time message, the wallet signs it, the server checks the Ed25519
  signature and returns a session.
- **Clock in.** Once a day. Builds a streak and seniority, and earns points.
- **Paystub.** Today's gross yield on the stake, each deduction (conversion
  costs, protocol fee, ZENA bonus pot, SKR bonus pot) and the net pay, with a
  yearly column. Nothing is hidden.
- **Weekly bonus pot.** A share of yield goes into a pot paid out in ZENA and
  SKR. Your share is your points out of everyone's.
- **Zena's Maze Run.** A 3D runner in an overgrown stone maze: change lanes,
  jump gaps and crates, slide under beams, bite zombies and zombie wolves.
  Twenty levels, each faster than the last, with a finish gate. About one coin
  in seven is a Seeker coin. Runs are started and finished through the API,
  which checks they are plausible. Tokens are paid only for a completed course
  (100 ZENA per ZENA coin, 10 SKR per Seeker coin), one run per day. Playing
  needs a (simulated) stake of at least $30.
- **Six staking plans.** 7% in USDC, or 5% USDC plus 2% in SOL, DOGE, NVDAx,
  AAPLx or GMEx. Split any amounts across plans; withdraw per plan.
- **Dashboard: 5 qualifying tasks.** (1) Stake $30 USDC (required), (2) finish
  the maze, (3) stake $20 of SKR (Solana Mobile's ~15% APY), (4) sign up with a
  partner (Polymarket, Kalshi or Coinbase; reviewed on the `/admin` page), (5)
  add $20 of liquidity to the ZENA/SKR pool on Raydium. Any 4 of 5 unlock the
  loot box.
- **Monthly skydive loot box.** Jump onto one of six palm islands; one hides the
  treasure (150,000 ZENA + 2,500 SKR, simulated). Wrong island? Play again the
  same UTC day; the next chance is next month.
- **Wallet or simulate.** Every money action can be approved with a wallet
  signature (no transaction) or simply simulated. Hackathon mock checkboxes
  stand in for the human review steps.

## How it is built

| Folder | What it is |
| --- | --- |
| `Zena/` | The app: Expo SDK 55 / React Native, TypeScript, expo-router, TanStack Query, `@wallet-ui/react-native-kit` for Mobile Wallet Adapter. The game runs in a WebView. |
| `server/` | The API: plain Node 22, no framework, Postgres (or in-memory for local runs). Wallet sign-in, clock-ins and streaks, points, paystubs, staking plans, tasks, admin review, game and skydive runs. 48 tests. |
| `game/` | Zena's Maze Run (and `game/skydive/`, the loot box): Three.js. The maze, textures and sounds are generated in code; the characters are Meshy models with skeletons and animations written in code (`animations.js`). |
| `game/models/src/` | The scripts that shrink the Meshy exports for phones, rig them, and repaint the coin texture. |
| `deploy/` | Docker Compose for the API and database, nginx and HTTPS notes. |

## Run it yourself

API (Node 22+):

```bash
cd server
npm install
npm test
npm start          # http://localhost:4000, data kept in memory
```

App (Android Studio with an emulator, and a wallet app installed on it):

```bash
cd Zena
npm install
npm run android
```

The app talks to `https://api.zena.fun`; change `apiUrl` in
`Zena/constants/app-config.ts` to use your own server.

Game: serve the `game/` folder with any static web server and open it.

## Where the yield comes from (the plan)

The 7% is planned to come from **HBD**, Hive Backed Dollars, a $1 stablecoin
whose savings rate is set by Hive's witnesses. The tested route: USDC on Solana is swapped to
BTC with Chainflip (a $25 test returned 29,024 sats, about $1.09 in fees),
deposited to a ZENA-run Hive account through MAGI, converted to HBD and put in
savings. The spread over the user's 7% funds the bonus pots, conversion costs
and the protocol fee. None of this is live in the app.

## What is next

The full plan, including the yield strategy behind the paystub (USDC to
Hive-backed dollars at about 10%), the treasury rules, a Seeker owner boost
using the Seeker Genesis Token, SKR staking tiers and ZENA buybacks, is in
the project plan. None of the money movement is live: it needs a security
review and legal advice before any real deposits are accepted.
