# NEAR wallet tracker

A Telegram bot that alerts you when a wallet you follow buys a memecoin on NEAR. Each alert shows the token's contract address, the launchpad it came from, what the wallet paid, and the token's market stats.

It needs Node.js 22.9 or newer and has no other dependencies.

## Setup

1. Create your settings file:

   ```bash
   cp .env.example .env
   ```

2. In Telegram, message [@BotFather](https://t.me/BotFather), send `/newbot`, and put the token it gives you in `.env` as `TELEGRAM_BOT_TOKEN`.

3. Start the bot:

   ```bash
   npm start
   ```

4. Send your bot `/start`. It replies with your chat ID. Put that in `.env` as `TELEGRAM_CHAT_ID`, stop the bot with Ctrl+C, and run `npm start` again.

5. Add a wallet in Telegram:

   ```
   /add somewallet.near Whale 1
   ```

To try it without Telegram, leave the token blank and list wallets under `WALLETS` in `.env`. Alerts then print in the terminal.

## Commands

| Command | What it does |
|---|---|
| `/add <wallet> [label]` | Start tracking a wallet |
| `/remove <wallet>` | Stop tracking a wallet |
| `/list` | Show tracked wallets |
| `/token <contract>` | Look up a token and its launchpad |
| `/ignore <contract>` | Stop alerts for a token |
| `/unignore <contract>` | Alert on a token again |
| `/status` | Check the bot is healthy |

## How it works

The bot checks each wallet's latest transactions through FastNEAR, then works out the wallet's net balance change in each one. A buy is a transaction where the wallet ends up with more of a memecoin and either paid something for it or a swap is visible in the logs. This covers any venue, including Rhea pools, aggregators, bonding curves, launchpad markets and NEAR Intents.

Sells, tokens sent by someone else, airdrops, deposits and token launches don't trigger alerts.

**Launchpads** come from the token's address. On NEAR only a parent account can create its sub-accounts, so `x.umbrafun.near` can only have been deployed by `umbrafun.near`, and a token can't fake this. Tokens from a factory not on the list show that factory's account rather than a guessed name. To add one, edit the list in [src/launchpads.js](src/launchpads.js).

**Memecoins** means every token except stablecoins, bridged assets and the established NEAR tokens listed in [src/detect.js](src/detect.js). If something else slips through, use `/ignore`.

## Good to know

- **Alert speed depends on how many wallets you track.** NEAR and the data source take about 6 seconds to show a finished swap, and that part can't be shortened on the free tier. On top of that, the bot waits for its next check of the wallet. Without an API key it makes about 40 data requests a minute, so each wallet is checked about every 1.5 seconds × the number of wallets. That's around 6 seconds for 4 wallets, 15 seconds for 10, and over a minute for 50. Very active wallets use more requests. To go faster, add a [FastNEAR](https://fastnear.com) key to `.env` and raise `FASTNEAR_RPM`. Each alert's log line shows how long it took.
- **It only runs while your computer is on and awake.** For round-the-clock alerts, run it on a small always-on server.
- **New wallets start from now.** Their past trades don't trigger alerts.
- **After downtime**, buys more than 30 minutes old are logged but not alerted.
- **Some trading apps use a separate account per user.** If a wallet trades through one, such as `<id>.trade.unrlzd.near`, its buys come from that account, so track that account instead.
- **Token names can be copied.** Scam tokens often reuse popular names, so always check the contract address before buying.

Data comes from FastNEAR, Intear and DexScreener. This is a tracking tool, not financial advice.

## Development

```bash
npm test
```

Detection tests run against real mainnet transactions stored in `test/fixtures/`.
