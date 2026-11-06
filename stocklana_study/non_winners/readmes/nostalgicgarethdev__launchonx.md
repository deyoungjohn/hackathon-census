# Launch on X

**tweet a stock. launch against it.**

Bot: **[@LaunchOnXBot](https://x.com/LaunchOnXBot)**

1. User signs in with **X** (or tweets the bot)
2. Tweets `@LaunchOnXBot a cat that runs a hedge fund pair:NVDA` **or** launches on the site vs a stock
3. Bot AI-names + draws + mints a **pump.fun Custom Pair** (quote mint is final)
4. Replies with the pump.fun link
5. User signs in with **X as the creator** and claims **90% of fees** (paid in the quote token on stock pairs)

**Rate limit:** 1 coin every **10 minutes** per user.

## Live

**https://launchonxbot.site** (also https://launchonx.vercel.app)

```bash
vercel deploy --prod
```

## Quick start

```bash
cd launchonx
cp .env.example .env
npm install
npm run dev
```

- Site: http://localhost:5173  
- API: http://localhost:3001  

### Local demo (no X app keys)

1. **demo login** with any `@handle`
2. Type an idea → **launch** (demo mint)
3. Admin accrue fees:  
   `curl -X POST localhost:3001/api/admin/accrue -H 'x-admin-secret: dev-admin' -H 'content-type: application/json' -d '{"mint":"<CA>","sol":0.1}'`  
   → 0.090 SOL claimable (90%)
4. Link a wallet → **claim fees**

## Env

| Variable | Purpose |
|----------|---------|
| `X_BOT_USERNAME` | default `LaunchOnXBot` |
| `X_BOT_BEARER_TOKEN` | bot tweet read/write |
| `X_CLIENT_ID` / `X_CLIENT_SECRET` | user Sign in with X |
| `X_REDIRECT_URI` | e.g. `https://yoursite/api/auth/x/callback` |
| `SESSION_SECRET` | cookie signing |
| `LAUNCHER_PRIVATE_KEY` | pays pump.fun creates |
| `TREASURY_PRIVATE_KEY` | pays fee claims (falls back to launcher) |
| `AUTHOR_FEE_BPS` | default `9000` (90%) |
| `LAUNCH_COOLDOWN_MS` | default `600000` (10 min) |
| `ALLOW_DEMO_AUTH` | handle login without X OAuth |

## Economics

```
Creator fees on a mint
   ├── 90% → claimable by the X user who launched it (sign in with X)
   └── 10% → platform treasury
```

Fees auto-claim every 2 minutes via Vercel cron `/api/cron/claim-fees` (also on `/api/status` and launch-bot poll):
1. Collect pump.fun creator vault → launcher/treasury wallet
2. Distribute fee-sharing configs when treasury is a shareholder
3. Credit authors 90% claimable on known mints (`AUTHOR_FEE_BPS`)

Manual: `GET/POST /api/treasury/claim-fees` with `x-admin-secret` / `CRON_SECRET`.
Admin override: `POST /api/admin/accrue` with `{ mint, sol }`.
Real SOL pays out on user claim when `TREASURY_PRIVATE_KEY` is set.

## Commands on X

```
@LaunchOnXBot a cat that runs a hedge fund pair:NVDA
@LaunchOnXBot frog ceo vs TSLA
@LaunchOnXBot unionised roombas $GME
@LaunchOnXBot launch a pigeon bank pair:HOOD
```

Known pairs: NVDA, TSLA, AAPL, MSFT, AMZN, GOOGL, META, PLTR, COIN, MSTR, HOOD, GME, NFLX, CRCL, IBM, JNJ, PFE, DFDV, INTC, ORCL, SPY, QQQ, GLD, USDC, SOL.

Unknown `pair:FOO` is rejected. Pairing cannot be changed after mint.

## API surface

| Path | Auth | Notes |
|------|------|-------|
| `GET /api/pairs` | — | Custom Pair quote assets |
| `GET /api/auth/x` | — | start OAuth |
| `POST /api/auth/demo` | — | dev handle login |
| `GET /api/me` | session | launches + claimable |
| `POST /api/wallet` | session | link Solana address |
| `POST /api/claim` | session | withdraw fee share |
| `POST /api/launch` | session | mint (cooldown 10m) |
| `POST /api/admin/accrue` | admin | credit fees on a mint |
| `GET /api/cron/launch-bot` | cron | poll mentions |

## License

Private.
