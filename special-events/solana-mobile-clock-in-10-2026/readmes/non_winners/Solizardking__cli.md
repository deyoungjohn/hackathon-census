# SolGPT NL Trading Desk

Natural-language Solana trading desk: Phantom session, live wallet/profile, Jupiter/DFlow execution, X402 agent wallets, and Solana Tracker market data.

Source: [https://github.com/Solizardking/solgpt---nl-trading-desk--5-](https://github.com/Solizardking/solgpt---nl-trading-desk--5-)  
Live: [https://solgpt-nl-trading-desk-5.fly.dev/](https://solgpt-nl-trading-desk-5.fly.dev/)  
Health: [https://solgpt-nl-trading-desk-5.fly.dev/api/health](https://solgpt-nl-trading-desk-5.fly.dev/api/health)  
CLAWD TEE (SVM ACI): [https://x402.life/api/clawd-tee](https://x402.life/api/clawd-tee) · gateway [https://clawd-tee-gateway.fly.dev](https://clawd-tee-gateway.fly.dev)

Public one-shot (published `@x402solana/cli` — no clone, no `tsx`):

```bash
npx -p @x402solana/cli x402 --origin https://x402.life
npx -p @x402solana/cli ooda --ticks 8 --seed 42 --sleep 0
```

## How to access

Public host **https://x402.life** is the same Fly app as **https://solgpt-nl-trading-desk-5.fly.dev**. Discovery (`/llms.txt`, `/agent/`, `GET /mcp`) is public. Every desk page has a public preview. Live data, AI, paid tools, and MCP POST requests require a verified wallet holding at least 100,000 $CLAWD. Swaps and launches require wallet approval. Verified holders can pick **Grok 4.6** (`xai/grok-4.6`) in desk chat — the server calls `https://api.x.ai/v1/responses` with `XAI_API_KEY`, mixes live `web_search` / `x_search` with local trading tools (`get_token_price`, `quote_swap`, `get_wallet_holdings`, `stonk_market`), and never signs. Unsigned DFlow quotes land in the swap card for wallet approval.

`clawdbot.x402.life` is a **separate** Fly console titled "Clawd Bot — Console". It is **not** this SPA. Use **https://x402.life/clawdbot** for the desk clawd bot page.

### Humans

| URL | What it is |
| --- | --- |
| https://x402.life | Trading desk |
| https://x402.life/clawdbot | SPA clawd bot page |
| https://x402.life/download | Clawd Bot Mac DMG + source (MoonPay) |
| https://x402.life/x402bot | Live x402bot ranked picks (observe-only) |
| https://x402.life/bots | Public ungated bot pit |
| https://x402.life/pump | Pump |
| https://x402.life/ember | Ember Curve tokens + live feed |
| https://x402.life/launch | Launch |
| https://x402.life/features | What's new (Pump / Raydium / Stocks launch) |
| https://x402.life/webmcp | WebMCP guide (page tools + try-it + /mcp + CLI) |
| https://x402.life/connect | Agent Connect (Grok-bot WebMCP wallet create + trade) |
| https://x402.life/mail | AgentMail desk inbox (threads, message, compose) |
| https://x402.life/tee | RedPill TEE private chat (attested models + receipt evidence) |
| https://x.ai/bot/KZEcx_uMDR-zJIXLlYw5I | Add clawd bot on Grok |
| https://x402.life/api/health | Health |
| https://clawd-ws.fly.dev/ | Live pump.fun launch tape (WSS: wss://clawd-ws.fly.dev/ws) |

### x402 auth login

Humans sign in with a Solana wallet on the desk (Connect Wallet → **Sign in with x402**). That hits `GET/POST https://x402.life/authorize` (HTTP 402 SIWX) and stores the same desk JWT as Phantom (`authMethod: x402_siwx`).

Agents one-shot the same `/authorize` with the published CLI (`@x402solana/cli@0.1.0` on npm):

```bash
npx -p @x402solana/cli x402 --help
npx -p @x402solana/cli x402 authorize --origin https://x402.life --secret-key <base58>
X402_SECRET_KEY=... npx -p @x402solana/cli x402 --origin https://x402.life
```

Prints JSON `{ ok, token, walletAddress, userId }` then the Bearer token. Flags: `--origin`, `--secret-key` / `--keypair`. Env: `X402_ORIGIN`, `X402_SECRET_KEY`, `X402_KEYPAIR`.

Paper OODA loop:

```bash
npx -p @x402solana/cli ooda --help
npx -p @x402solana/cli ooda --ticks 8 --seed 42 --sleep 0
```

WebMCP package: `npm install @x402solana/webmcp` (exports `/`, `/webmcp`, `/mcp`, `/openai`).

### Agents

Use the public discovery documents:

1. `GET /llms.txt`
2. `GET /agent/`
3. `GET /mcp` for the tool catalog

MCP POST requests require `Authorization: Bearer <verified-wallet-session>` and current $CLAWD holdings.

Catalog tools: `list_pages`, `get_page`, `desk_info`, `health`, `trending`, `pump_quote`, `clawdbot_info`, `bots_roster`, `bots_tape`.

Goal: DAS agents `GET /api/goal/agents` + Honcho memory `GET /api/goal/status`, `GET|POST /api/goal/memory` (when `HONCHO_API_KEY` + `HONCHO_ENABLED=true`). Agent page `/agent/goal.html`. Signing stays in the wallet. No SPA `/goal` tab.

Bot pit: SPA `/bots`, `GET /api/bots`, `GET /api/bots/tape`, `POST /api/bots/presence`. Paper first. Desk never signs.

Clawd Convex tracking (pubkeys + trade metadata only — never private keys):
- `POST /api/clawd/wallet` `{ pubkey, name?, template?, skills? }`
- `POST /api/clawd/trade` `{ pubkey, side, mint, signature?, paper?, amountSol?, venue? }`
- `GET /api/clawd/wallets` / `GET /api/clawd/trades?pubkey=`
Env names: `CONVEX_URL` or `CONVEX_CLOUD_URL`, `CONVEX_SITE_URL`, `CONVEX_DEPLOY_KEY` (CLI), `HONCHO_ENABLED`, `HONCHO_API_KEY`, `HONCHO_WEBHOOK_URL` (default `https://x402.life/honcho/webhook`), `HONCHO_WEBHOOK_SECRET`. Browser Use Cloud: `BROWSERUSE_API_KEY`, `BROWSERUSE_SECRET` (HMAC for `POST /webhook/browser`; `BROWSERUSE_WEBHOOK_SECRET` is fallback only), public URL `https://x402.life/webhook/browser`. AgentMail: `AGENT_MAIL_API_KEY` (docs alias `AGENTMAIL_API_KEY`), `AGENTMAIL_WEBHOOK_SECRET` (Svix `whsec_…` for `POST /mail/hook`), `AGENT_MAIL_WEBHOOK` (default `https://x402.life/mail/hook`). The SPA talks to `/api/mail*`; the API key never reaches the browser. RedPill TEE (`/tee`): `REDPILL_API_KEY` or `REDPILL_AI_API_KEY` plus `REDPILL_MODEL1`–`REDPILL_MODEL6` (defaults `nvidia/nemotron-3.5-lightning`, `z-ai/glm-5.3`, `qwen/qwen3.8-27b`, `meta/muse-glimmer-30b`, `deepseek/deepseek-v4-flash-0731`, `z-ai/glm-5.3-flash`). Completions POST `https://tee.redpill.ai/v1/chat/completions` with `provider.aci_verified`; the SPA talks to `/api/tee*` and never sees the key.

### Paths (same on x402.life, fly.dev, and local)

| Path | What it is |
| --- | --- |
| `/llms.txt` | Agent discovery |
| `/agent/` | Agent index |
| `/agent/{id}.html` | Agent HTML page |
| `/agent/{id}.md` | Agent markdown page |
| `/tee` | RedPill TEE models + ACI attestation / receipt / session |
| `/webmcp` | Interactive WebMCP guide (catalog + try-it + CLI) |
| `/connect` | Agent Connect — WebMCP wallet create + quote→stage (never prints keys) |
| `/mc` | Human MCP hub (ChatGPT, Codex, Inspector) |
| `/agent/webmcp.html` | WebMCP page |
| `/agent/index.json` | Agent index JSON |
| `GET /mcp` | MCP endpoint |
| `POST /mcp` | MCP JSON-RPC (`tools/list`, ...) |
| `/.webmcp/bridge.js` | WebMCP bridge |

Agent HTML pages and `index.html` load WebMCP with:

```html
<script type="module" src="/.webmcp/bridge.js" data-packs="c2pa,mcp-server-client" data-mcp-url="/mcp"></script>
```

Optional Cloudflare Dashboard: **Agent Readiness → WebMCP** on the `x402.life` zone.

### Local

`npm run dev` → http://localhost:3000 with the same paths.

## Solana Mobile dApp

Expo + Mobile Wallet Adapter client in `mobile/`. It reuses this repo's `server` routes (`/api/chat`, Jupiter/DFlow `/order`, Helius balances, tracker boards, Phantom-style JWT auth) and signs with `useMobileWallet` instead of the browser Phantom SDK.

```bash
cd mobile
npm install
npx expo prebuild --platform android
npm run android          # custom dev build — not Expo Go
```

Docs: `mobile/README.md`. Tests: `npx tsx --test tests/mobile-dapp.test.ts`.

## Run locally

**Prerequisites:** Node.js 22+

```bash
npm install
cp .env.local.example .env.local   # if present; otherwise set the vars below
npm run dev                        # http://localhost:3000
```

Production-style local start (after `npm run build`):

```bash
NODE_ENV=production npm start
```

Tests:

```bash
npm test
```

## Left nav drawer

The left module list is a Base UI `Drawer` (`swipeDirection="left"`), not a permanent 256px column. Toggle it from the header hamburger on every breakpoint to reclaim width for the desk. Closed state is remembered in `localStorage` (`solgpt_nav_open`). Body type is Space Grotesk with high-contrast near-neutral `--foreground` / `--muted-foreground` tokens so copy stays readable on the dark desk. Green/red stay on `--secondary` / `--destructive` for PnL. Header tabs use `NavigationMenu`, the desk split is `Resizable`, token tables use `Pagination`, loading states use `Skeleton` / `Progress`, and desk chat uses `MessageScroller`.

## Header controls (top right)

These are live, not stubs.

| Control | What it does |
| --- | --- |
| **Nav hamburger** | Opens/closes the left module drawer on desktop and mobile. Closing it gives the desk the full width. |
| **Connect / address chip** | Phantom connect. When signed in, shows truncated address, live SOL + USDC, and JWT badge. |
| **Notification bell** | Lists the signed-in user’s price alerts from the durable store. Polls without a full page reload. Empty state if you are signed out or have no alerts. |
| **Settings gear** | Opens trading settings (RPC, slippage, priority fee, CU limit, fast mode, AI router) **and** the create-alert form. Settings save to `localStorage`; alerts save server-side. |
| **Avatar** | Reflects the connected session (address initials + green border). Opens the wallet/profile surface. Disconnected state still opens Connect Phantom. |

Wallet/profile shows the authenticated public key, user id, and live SOL/USDC from the existing Helius path.

## Token launch (Pump · Raydium · Stocks)

The Launch page (`/launch`) can mint **any Solana token** on three venues. The Features page (`/features`) explains this in plain language for humans. The WebMCP guide (`/webmcp`) explains `document.modelContext` page tools, serves a catalog from the shipped factories, copies ChatGPT / Codex / MCP Inspector snippets for `/mcp`, and copies the shipped `@x402solana/cli` (`x402` authorize + paper `ooda`).

| Venue | What it does |
| --- | --- |
| **Pump.fun** | Bonding-curve coin: `create_v2` plus optional `buy_v2`. The desk quotes the curve first. Your wallet signs. |
| **Raydium** | Official `@raydium-io/raydium-sdk-v2@0.2.64-alpha` on the **server only**. LaunchLab (`initializeWithToken2022`), CPMM `createPool`, or CLMM `createPool` + initial position. Raise amount is `raise.raw` from pricing when present, otherwise the LaunchLab default. |
| **Stocks** | Stonkfun public v1: prepare → wallet signs → submit. Same Launch page, Stocks tab. |

Non-custodial rules that still hold:

- The desk never stores or signs with a private key.
- Routes return unsigned instructions / `serializedBase64`. The connected wallet is the only signer.
- The SPA must not import `src/lib/solgpt/raydium-sdk.ts` (Buffer / Keypair / SDK crash the Vite bundle). Browser-safe constants live in `src/lib/solgpt/raydium-config.ts`.
- There is no fake `sendAndConfirm`. If a builder cannot be constructed, the API says so.

Launch art: `POST /api/openrouter/image` first, then `POST /api/openai/images`. Missing keys return `keyUnset`. The UI does not invent a PNG.

Raydium HTTP (public preview; signing still needs a wallet):

```
GET  /api/raydium/info
POST /api/raydium/launch-preview
POST /api/raydium/launch
POST /api/raydium/swap/quote
POST /api/raydium/swap/build
GET  /api/raydium/cpmm/config
GET  /api/raydium/clmm/config
GET  /api/raydium/pools
```

Swap quotes use `CurveCalculator.swapBaseInput` (SDK 0.2.64-alpha does not export `swap`). Transactions are versioned (`TxVersion.V0`) with a compute budget.

Tests: `npx tsx --test tests/raydium.test.ts`.

## Clawd Bot for Mac (MoonPay)

The `/download` page sells **Clawd Bot 0.1.38** through MoonPay, then unlocks the Mac DMG and reconstructed source.

| Plan | Price | What you get |
| --- | --- | --- |
| Monthly | **$4.20 / month** | License for 30 days, then Mac DMG + source |
| One-time | **$19.99** | Lifetime license, then Mac DMG + source |

Pay with Apple Pay, Google Pay, card, USDC, or SOL. Connect a wallet first so the license can attach. `GET /download/Clawd-Bot-0.1.38-macOS-arm64.dmg` and `GET /download/Clawd-Bot-source.zip` return **402** until that wallet has an active license.

Checkout: `POST /api/products/clawd-bot/checkout` with `skuId` `clawd-bot-monthly` or `clawd-bot-lifetime`. Amount is locked in the MoonPay widget (`4.20` or `19.99`).

## Price alerts (durable “database”)

Signed-in users can create `ABOVE` / `BELOW` alerts (token symbol, optional mint, target USD). Records are keyed to the Phantom wallet address and written to the same encrypted durable store as X402 agent wallets — not `localStorage` and not an in-memory Map.

```
GET    /api/alerts          Authorization: Bearer <jwt>
POST   /api/alerts          { tokenSymbol, tokenAddress?, targetPrice, condition: "ABOVE"|"BELOW", note? }
DELETE /api/alerts/:id
```

Create an alert from **Settings → Price alerts**. The bell lists the same records.


## x402bot live picks

Observe-only ranked token board at `/x402bot`.

- `POST /api/x402bot/picks` — webhook write; requires header `X-X402bot-Key` matching env `X402BOT_WEBHOOK_KEY` (401 otherwise). Body: `{ sessionId, source, analyzedAt, picks:[{rank,mint,symbol,name,marketCapSol,isV2,hasGithub,score,reasons[],twitter,website,telegram}] }` (max 25 picks). Last 48 sessions kept in memory; broadcasts to SSE clients.
- `GET /api/x402bot/picks` — public JSON latest + recent (no CLAWD gate).
- `GET /api/x402bot/events` — SSE `text/event-stream` of picks updates.
- `GET /api/x402bot/health` — `{ ok, lastSessionAt, clients, sessions }`.

No USDC x402 payment on these routes. Reads are public; only the POST write is keyed.

## Encrypted X402 store (`/data`)

Agent keypairs are AES-256-GCM ciphertext keyed off `JWT_SECRET`. The JSON file alone is not enough to recover a secret.

Path resolution (`server/x402-agent/engine.ts`):

1. `X402_STORE_PATH` if set (tests / local isolation)
2. `/data/x402-agents.json` when `/data` is writable (Fly volume)
3. `./.x402-agents.json` in the project directory

Create a wallet, restart the process against the same store file, and the same public address is restored. The on-disk file contains `encSecretKey`, never the raw secret key / base58.

Local restart check (used in `tests/x402-wallet-persist.test.ts`):

```bash
X402_STORE_PATH=/tmp/x402-agents.json X402_SKIP_RELAY=1 \
  npx tsx tests/helpers/x402-persist-child.ts   # X402_CHILD=wallet-create then wallet-load
```

## Fly.io

`fly.toml` for app `solgpt-nl-trading-desk-5` (region `ewr`):

```toml
[mounts]
  source = 'x402_data'
  destination = '/data'

[http_service]
  internal_port = 3000
  min_machines_running = 1
  max_machines_running = 1   # one engine; never two wallets trading each other
```

Create the volume once, then deploy:

```bash
fly volumes create x402_data --region ewr -a solgpt-nl-trading-desk-5
fly deploy -a solgpt-nl-trading-desk-5
curl -s https://solgpt-nl-trading-desk-5.fly.dev/api/health
```

`/api/health` must return `"status": "ok"`.

## Solana Tracker Data API

Server uses the official client. The API key never leaves the server.

```ts
import { Client } from '@solana-tracker/data-api';

const client = new Client({ apiKey: process.env.SOLANA_TRACKER_API_KEY });
```

Set `SOLANA_TRACKER_API_KEY` in `.env` / Fly secrets. If it is missing, tracker routes return **503**. Health includes `hasSolanaTrackerKey`.

Implementation:

- Server wrapper: `server/solana-tracker.ts` (`dispatchTracker`, `registerSolanaTrackerRoutes`)
- Browser helper: `src/services/solanaTrackerService.ts` (calls `/api/tracker/*`)
- `/api/trending` uses `client.getTrendingTokens(timeframe)`

Timeframes: `5m`, `15m`, `30m`, `1h`, `2h`, `3h`, `4h`, `5h`, `6h`, `12h`, `24h`.

### Client methods → HTTP

| Client | HTTP |
| --- | --- |
| `searchTokens({ query, limit })` | `GET /api/tracker/search?query=BONK&limit=10` |
| `getTokenByPool(pool)` | `GET /api/tracker/pool/:pool` |
| `getTokenHolders(mint)` | `GET /api/tracker/holders/:mint` |
| `getAthPrice(mint)` | `GET /api/tracker/ath/:mint` |
| `getTokenBundlers(mint)` | `GET /api/tracker/bundlers/:mint` |
| `getTokensByDeployer(wallet, page, limit)` | `GET /api/tracker/deployer/:wallet?page=1&limit=50` |
| `getLatestTokens(page)` | `GET /api/tracker/latest?page=1` |
| `getMultipleTokens(mints)` | `GET /api/tracker/tokens?mints=mintA,mintB` |
| `getTrendingTokens()` / `getTrendingTokens('1h')` | `GET /api/tracker/trending` / `?timeframe=1h` |
| `getTokensByVolume()` | `GET /api/tracker/volume` |
| `getTopPerformers('1h')` | `GET /api/tracker/top-performers?timeframe=1h` |
| `getGraduatingTokens({ limit: 50 })` | `GET /api/tracker/graduating?limit=50` |
| `getTokenOverview({ limit: 50 })` | `GET /api/tracker/overview?limit=50` |
| `getGraduatedTokens({ limit: 50 })` | `GET /api/tracker/graduated?limit=50` |
| `getPrice(mint, true)` | `GET /api/tracker/price/:mint?changes=true` |
| `getPriceAtTimestamp(mint, 1700000000)` | `GET /api/tracker/price/:mint/at/1700000000` |
| `getPriceRange(mint, from, to)` | `GET /api/tracker/price/:mint/range?from=&to=` |
| `getMultiplePrices(mints, true)` | `GET /api/tracker/prices?mints=mintA,mintB&changes=true` |
| `postMultiplePrices(mints, true)` | `POST /api/tracker/prices` `{ "mints": [...], "priceChanges": true }` |
| `getWallet(wallet)` | `GET /api/tracker/wallet/:wallet` |
| `getWalletBasic(wallet)` | `GET /api/tracker/wallet/:wallet/basic` |
| `getWalletChart(wallet)` | `GET /api/tracker/wallet/:wallet/chart` |
| `getTokenTrades(mint)` | `GET /api/tracker/trades/:mint` |
| `getUserTokenTrades(mint, wallet)` | `GET /api/tracker/trades/:mint/user/:wallet` |
| `getUserPoolTrades(mint, pool, wallet)` | `GET /api/tracker/trades/:mint/pool/:pool/user/:wallet` |

Example (same calls the SDK docs show):

```ts
import { Client } from '@solana-tracker/data-api';

const client = new Client({ apiKey: process.env.SOLANA_TRACKER_API_KEY });

await client.searchTokens({ query: 'BONK', limit: 10 });
await client.getTokenByPool('9d9mb8kooFfaD3SctgZtkxQypkshx6ezhbKio89ixyy2');
await client.getTokenHolders('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN');
await client.getAthPrice('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN');
await client.getTokenBundlers('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN');
await client.getTokensByDeployer('FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF', { page: 1, limit: 50 });
await client.getLatestTokens(1);
await client.getMultipleTokens([
  'So11111111111111111111111111111111111111112',
  '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN',
]);
await client.getTrendingTokens();
await client.getTrendingTokens('1h');
await client.getTokensByVolume();
await client.getTopPerformers('1h');
await client.getGraduatingTokens({ limit: 50 });
await client.getTokenOverview({ limit: 50 });
await client.getGraduatedTokens({ limit: 50 });
await client.getPrice('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN', true);
await client.getPriceAtTimestamp('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN', 1700000000);
await client.getPriceRange('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN', 1700000000, 1700086400);
await client.getMultiplePrices(
  ['So11111111111111111111111111111111111111112', '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN'],
  true
);
await client.postMultiplePrices(
  ['So11111111111111111111111111111111111111112', '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN'],
  true
);
await client.getWallet('FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF');
await client.getWalletBasic('FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF');
await client.getWalletChart('FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF');
await client.getTokenTrades('6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN');
await client.getUserPoolTrades(
  '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN',
  '9d9mb8kooFfaD3SctgZtkxQypkshx6ezhbKio89ixyy2',
  'FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF'
);
await client.getUserTokenTrades(
  '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN',
  'FbMxP3GVq8TQ36nbYgx4NP9iygMpwAwFWJwW81ioCiSF'
);
```

From the browser, use `SolanaTrackerService` in `src/services/solanaTrackerService.ts` so the key stays on the server.

## Environment

| Variable | Used for |
| --- | --- |
| `SOLANA_TRACKER_API_KEY` | Official Tracker Client (`@solana-tracker/data-api`) |
| `JWT_SECRET` | Session JWTs + AES-GCM key for the durable store |
| `X402_STORE_PATH` | Override store file (tests / local). Default `/data/x402-agents.json` on Fly |
| `X402_SKIP_RELAY` | `1` skips the pump WebSocket in tests |
| `HELIUS_API_KEY` / `HELIUS_RPC_URL` | Live balances and on-chain reads |
| `JUPITER_API_KEY` | Swap quotes / execute |
| `BIRDEYE_API_KEY` | Token lists / prices (fallback next to Tracker) |
| `GEMINI_API_KEY` | Desk chat |
| `VITE_PHANTOM_APP_ID` | Phantom Connect (baked in at Vite build) |
| `REOWN_PROJECT_ID` | Reown AppKit Solana (`af6296db32d2075f8aaaa31245e0280f`). Vite also inlines this via `envPrefix`; `VITE_REOWN_PROJECT_ID` is an alias of the same value. |
| `CLAWD_TEE_GATEWAY_URL` | SVM-only ACI gateway (`https://clawd-tee-gateway.fly.dev`). Not a secret. |
| `REDPILL_MODEL1`…`REDPILL_MODEL6` | Public model ids for `/tee` (defaults listed in `.env.example`). Not secrets. |
| `REDPILL_API_KEY` / `REDPILL_AI_API_KEY` | **Vercel Project Settings / Fly secrets only.** Never commit. Enables `POST /api/tee/chat`. |

`GET /api/health` reports liveness and limited configuration flags. `GET /api/readyz` separately returns 200 or 503 for the default trading configuration; it does not probe providers. Performance measurements, load-test preparation and remaining release checks are recorded in [the 1,000 daily trader readiness report](docs/performance/1000-daily-traders.md).

### Vercel env (x402.life)

https://x402.life is the Vercel project `clawd-c4b28c7e/solgpt-nl-trading-desk-5`. After billing on Fly is restored, Fly is optional; production HTML already comes from Vercel.

Set these in **Vercel → Project Settings → Environment Variables** (Production):

- `REDPILL_API_KEY` or `REDPILL_AI_API_KEY` — secret, Production only
- `REDPILL_API_URL` = `https://api.redpill.ai/v1` (optional; OpenAI-compatible)
- `REDPILL_TEE_URL` = `https://tee.redpill.ai/v1` (optional; confidential + ACI)
- `REDPILL_MODEL1`…`REDPILL_MODEL6` — optional; defaults are the desk allowlist
- `CLAWD_TEE_GATEWAY_URL` / `CLAWD_TEE_NETWORK` — optional SVM ACI defaults

Do not put `REDPILL_API_KEY` / `REDPILL_AI_API_KEY` in `fly.toml`, git, or `NEXT_PUBLIC_*` / `VITE_*`.

## CLAWD TEE (SVM-only)

Confidential inference attach lives at `clawd-webmcp/clawd-tee` (git submodule →
[Solizardking/clawd-tee](https://github.com/Solizardking/clawd-tee) `@main`, including
PR #4 ACI receipts). Sync with `scripts/sync-clawd-tee.sh`. Do not commit
`redpill-verifier/.env`.

The desk calls **clawd-tee-gateway** (OpenAI-compatible + ACI) on Solana
TeeProofV2. Ethereum / Sepolia proof-store helpers in the submodule are
historical and are never used from desk UI or Fly desk deploy.

| Env / route | Role |
| --- | --- |
| `CLAWD_TEE_GATEWAY_URL` | Default `https://clawd-tee-gateway.fly.dev` |
| `GET /api/clawd-tee` | Gateway health + SVM policy |
| `GET /api/clawd-tee/attestation?nonce=` | Nonce-bound ACI report |
| `GET /api/clawd-tee/receipts/:id` | Signed receipt (`x-receipt-id`) |
| `GET /api/clawd-tee/smoke` | Health + attestation smoke |
| `GET /api/tee` | Env-driven RedPill model catalog (no key) |
| `GET /api/tee/status` / `GET /api/tee/models` | Same catalog + configured flag |
| `POST /api/tee/chat` | Public RedPill TEE chat (`REDPILL_API_KEY` or `REDPILL_AI_API_KEY`; model allowlist) |
| `/tee` | Desk UI: models + ACI attest + confidential prompt |
| `scripts/smoke-clawd-tee.sh` | Same against a configurable base URL |

Checklist and verifier notes: [`docs/clawd-tee.md`](docs/clawd-tee.md). Gateway
Fly app stays `clawd-tee-gateway` with `SOLANA_RPC_URL` + Solana `REDPILL_PROGRAM_ID`.

## Layout

```
src/components/TopAppBar.tsx      gear, bell, avatar
src/components/SettingsModal.tsx  trading prefs + create alert
src/services/alertsService.ts     /api/alerts client
src/services/solanaTrackerService.ts
server/x402-agent/engine.ts       encrypted wallets + alerts persist
server/solana-tracker.ts          Client + /api/tracker/* routes
tests/alerts-persist.test.ts
tests/x402-wallet-persist.test.ts
tests/solana-tracker.test.ts
fly.toml                          x402_data → /data, max_machines_running = 1
```
