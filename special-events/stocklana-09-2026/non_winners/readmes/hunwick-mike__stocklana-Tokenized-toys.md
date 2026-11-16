# Stocklana Machine

**Pay 50¢. Pull the lever. Win a piece of a real stock, or lose the fee.**

Stocklana Machine is a slot machine on Solana where the prizes are real tokenized stocks. Every spin costs a small fee in USDC or SOL. Most spins pay out 50¢ to 80¢ worth of a random stock from the prize pool, sent to your wallet as the actual token: xStocks (AAPLx, NVDAx, SPYx…), PreStocks pre-IPO tokens (ANTHROPIC, OPENAI, SPACEX…) or Tessera T-Tokens (T-OpenAI, T-SpaceX, T-Kalshi). Some spins pay nothing. The odds are published and every roll is provably fair.

Built for the [Stocklana hackathon](https://hackathons.solana.com/hackathons/stocklana).

## Why

People will not open a brokerage account to buy $0.60 of Nvidia. They will absolutely pay 50¢ to pull a lever. This is a fractional-stock on-ramp disguised as a gacha machine: the fee is coffee money, the prize is a real position in a real company that shows up in your wallet and keeps trading 24/7. Tokenized stocks on Solana are the only reason a 60¢ prize of a $225 stock can be delivered to a stranger in one transaction for fractions of a cent.

The cabinet, the tier ladder and the result screen are a parody of the FUN RAISING venture slot machine. That one mocks how raising money feels like gambling. This one is gambling, honestly labelled, and the chips are stock.

## How a spin works

1. Pick USDC or SOL and press **Play · 50¢**. Your wallet signs one transfer of the fee to the house wallet, with a memo.
2. The reels spin while the server confirms the payment on-chain and checks the fee payer is you, the treasury received the fee, the transaction is recent, and the signature has not been played before.
3. The server rolls the outcome as `HMAC-SHA256(serverSeed, paymentSignature)`. The hash of the server seed is published before any play at `/api/fair`. Neither side can steer the roll: you cannot cheaply grind a signature, the house cannot choose one.
4. **Win (70% by default):** a random stock from the prize pool and a random prize between 50¢ and 80¢. The house buys it on the spot: one transaction swaps that much of the treasury's USDC into the stock through Jupiter and sends the output straight into your wallet, creating your token account if needed. Either you get the stock or the house keeps its USDC; nothing is left half done. The three reels land on that stock. If the stock can't be bought within 5% of its live price (three tries, fresh quote each time), you get the prize in USDC instead and the result card says why.
5. **Lose:** nothing matches. The house keeps the fee.

The result card shows the roll hash and links the payout transaction on Solscan.

**Free play** runs the same roll locally with a $10 paper balance so anyone can try it without funds.

## The vending machine

The front page (`/`) is the arcade floor: pick the slots (`/slots`) or the vending machine (`/vending`).

The vending machine sells every token in the universe at market price. Its 30 coils are shelves A (top) to E, columns 1–6: pre-IPO on A, private markets on B, big tech on C, momentum on D, classics and index funds on E (`lib/vending.ts`).

1. Insert a bill ($1–$20) and punch a code like `C2` on the machine's keypad, the page keypad or your keyboard. You can also click a stock in the window.
2. The machine checks the price with Jupiter (`GET /api/vend/quote`). A token it can't buy within 5% of its live price reads SOLD OUT.
3. The coil turns, the pack tips off the shelf, tumbles down past the glass into the bin, and the flap pushes it out onto the floor.
4. **Verify & take it**: the server builds one Jupiter swap from your USDC or SOL into the token (`POST /api/vend`), and you sign it. The tokens go straight to your wallet. The house isn't in the path and takes no fee.
5. Once it confirms, the pack flies up to you and the receipt pops up with the amount actually received, read back from the chain. If you reject the swap or it fails, the pack goes back into the machine.

Demo mode runs the whole thing on the arcade's shared $10 paper balance.

The machine is "Vending Machine" by DavesParable ([CC-BY](https://poly.pizza/m/KJxNU39kOa)), refitted in Blender by `docs/build_vending.py`. The script empties the drinks cabinet, deepens it, and adds the 5 × 6 spiral coils, shelf label rails, the keypad (A–E, 1–6, CLR, VEND), the LED display, a roof lightbox, a chute and a hinged pickup flap. It exports `public/models/stocklana-vending.glb`. `components/Vending3D.tsx` stocks the coils with branded packs and draws the labels, key legends, display and signs on canvases.

## Tiers

Total value of stock won moves you up a ladder of real market terms: Penny Stock → Odd Lot → Round Lot → Blue Chip → Bull Run → Market Maker. An odd lot is a trade under 100 shares, a round lot is exactly 100, blue chips are the large established names, and a market maker quotes both sides of the book.

## The machine

The cabinet is a real 3D model, built in Blender and rendered with three.js. `docs/build_cabinet.py` is the whole thing as a script: run it inside Blender (or via the Blender MCP) and it rebuilds the cabinet from primitives — a classic three-reel, one-payline machine in blue coated paint and chrome, the topper with its neon rim, the LED ticker above the window, the angled console deck with BET / SPIN / MAX BET, the coin tray, and a lever whose arm pivots around an empty named `LeverArm`. It exports `public/models/stocklana-cabinet.glb` (1.8 MB) and the source `.blend` lives in `docs/`.

`components/Cabinet3D.tsx` loads the GLB and drives it:

- **Reels.** Three drums (`Reel_0…2`), each behind its own square window, so one flat symbol shows per reel — no rows curving away, no foreshortened logos. Each drum is wrapped in a pivot and skinned with a 10-face shell whose texture is a canvas atlas of the current symbols; the drum radius is chosen so every face is exactly as tall as the reel is wide. Face `k` sits at `rotation.x = −k·36°`. The camera sits almost head-on (9° azimuth) so the front faces read as flat cards.
- **Spin.** A velocity model ramps to 1500°/s and holds while the chain answers. Reels brake left to right, 300 ms apart, overshoot 15° and spring back; each landing kicks a decaying camera shake, harder on the last one.
- **Layout.** The machine stands in the page with no frame around it; the console card overlaps its plinth, so the reels and topper rise up behind the controls.
- **Lever and SPIN button** are raycast targets. A pull rotates `LeverArm` 72° and springs back. The pointer parallaxes the camera on a damped spring.
- **Look.** ACES tone mapping, a `RoomEnvironment` reflection probe, a soft key/fill/rim rig, a rect light inside the window, contact shadows, and a light bloom pass for the neon. Blender emission strengths are clamped on load so they read through the bloom instead of blowing out.
- **Framing** is closed-loop: the camera backs off until every corner of the model's bounding box projects inside the viewport, so it fits at any aspect.

Everything honours `prefers-reduced-motion`; below `sm` the stage goes portrait and the SPIN button in the scene is the control.

## The odds

| Setting | Default | Env |
| --- | --- | --- |
| Fee | $0.50 | `NEXT_PUBLIC_FEE_USD` |
| Prize range | $0.50–$0.80 | `NEXT_PUBLIC_PRIZE_MIN_USD` / `MAX` |
| Win chance | 70% | `NEXT_PUBLIC_WIN_PROB` |

Expected payout per spin is 0.70 × $0.65 = $0.455, a 9% house edge on the fee. The house also pays about 0.0016 SOL of rent the first time a player wins a stock they do not already hold, plus the network and priority fee on each buy (capped at 0.0001 SOL). The UI shows the live house edge number from the config.

## What's on the reels

The house holds no stock. It holds USDC and buys each prize the moment it is won, so there is no inventory to manage and every supported token can be a prize.

The prize pool is every supported token Jupiter can buy at a fair price right now. Every 10 minutes the server quotes a maximum-size prize buy for each of the 30 tokens and drops any whose route would deliver less than 95% of the live price (`PRIZE_MAX_SPREAD_PCT`). Thin pre-IPO markets are the usual casualties. The reels only show pool stocks, so what you see is what you can win.

- **xStocks (19):** AAPLx, NVDAx, TSLAx, MSFTx, AMZNx, GOOGLx, METAx, COINx, HOODx, PLTRx, MSTRx, CRCLx, MCDx, KOx, GMEx, SPCXx, GLDx, SPYx, QQQx
- **PreStocks (8):** ANTHROPIC, OPENAI, SPACEX, KALSHI, ANDURIL, NEURALINK, POLYMARKET, FIGUREAI
- **Tessera (3):** T-OpenAI, T-SpaceX, T-Kalshi

## Live data doing real work

| Source | Used for |
| --- | --- |
| Jupiter Price API v3 | Live USD price of every prize token and of SOL. Sets prize quantity and the SOL fee. |
| PreStocks public API | Mark price for pre-IPO tokens, shown as premium/discount vs NAV on the tape |
| Tessera public API + Jupiter Token API | The private markets desk: NAV vs on-chain price, holders, supply, liquidity, volume, Meteora pool, Chainlink Proof of Reserve |
| Pyth (optional) | Underlying `Equity.US` prices for xStocks, when `PYTH_API_KEY` is set |

## Sponsor tracks

- **Main track.** A consumer app people would actually use, with Solana in the critical path: the fee, the roll's entropy and the payout are all on-chain.
- **PreStocks.** All 8 PreStocks tokens are eligible prizes. Fund the house with them and they show up on the reels. A 60¢ slice of Anthropic delivered by a slot machine is a strong demo of what pre-IPO tokenization enables.
- **Tessera.** T-Tokens are eligible prizes and the app carries a Tessera private markets desk with the issuer's NAV, mark and implied valuation, holders, supply, Meteora liquidity, 24h volume and PoR links. Prizes are sent as the real Token-2022 tokens, so winners can trade them on Meteora or redeem at a liquidity event. Tessera's program IDs are in `lib/universe.ts`.
- **Pyth.** With a key, the tape shows on-chain vs underlying premium for xStocks.

## Run it

```bash
npm install
cp .env.example .env.local
npm run dev
```

Free play works with no configuration. To run the house:

1. Create a fresh wallet for the house and put its secret key in `TREASURY_SECRET_KEY` (base58 or JSON array).
2. Fund it with USDC (the prize bank) and some SOL (network fees, plus about 0.0016 SOL for each winner's new token account).
3. Set `SERVER_SEED` to a long random secret. Its hash is published automatically.
4. Use a paid RPC in `SOLANA_RPC` for reliable payment verification and for landing prize buys.
5. Get a Jupiter API key at portal.jup.ag and set `JUPITER_API_KEY`. Without one the app uses Jupiter's free tier, which rate limits.
6. On a serverless host (Vercel), add Upstash Redis (Vercel → Storage → Upstash for Redis, connected to the project). It sets `KV_REST_API_URL` and `KV_REST_API_TOKEN`, which the app uses to make each payment playable only once across all instances. Real play stays off on Vercel until it's there.

Real play switches on by itself once the treasury holds at least one maximum prize in USDC and 0.01 SOL.

## Architecture

```
app/
  page.tsx                  client-only entry (wallet adapters need the browser)
  api/config/route.ts       odds, house wallet, prize pool, SOL price, seed hash, recent plays
  api/play/route.ts         verify payment → provably fair roll → buy the prize and send it
  api/fair/route.ts         seed hash, roll formula, revealed seeds
  api/prices/route.ts       price board (Jupiter + PreStocks + Tessera + optional Pyth)
  api/tessera/route.ts      Tessera desk data
components/
  Machine.tsx               the cabinet: reels, pay-with, vault, prize pool, history, game feel
  Reel3D.tsx                one reel as a CSS 3D cylinder; spins until the server answers, then lands
  Lever.tsx                 the pull rod (drag, tap or keyboard)
  Tile.tsx                  a single stock face
  Announcement.tsx          win / lose card with roll hash and payout link
  TesseraDesk.tsx           private markets desk
  Ticker.tsx                live price tape
lib/
  game.ts                   fee/prize/odds config, provably fair roll, house edge math
  engine.ts                 reel layouts for a known outcome (3/4/5 of a kind, near misses)
  ledger.ts                 local play history, paper balance, vault positions
  pay.ts                    builds and sends the fee transfer (USDC or SOL + memo)
  holdings.ts               wallet balances across Token and Token-2022
  universe.ts               the 30 tokens, mints, decimals, issuers; Tessera constants
  jupiter.ts                Jupiter base URL and key
  server/treasury.ts        house keypair, bank balances, send-and-confirm, USDC payout
  server/swap.ts            buy a prize with USDC via Jupiter, delivered straight to the winner
  server/pool.ts            prize pool: tokens Jupiter can buy within the allowed spread
  server/store.ts           used signatures + play log (Upstash Redis, or a JSON file locally)
```

## Honest notes

- This is a game of chance with a house edge. It is labelled as such in the UI. Whether it is legal to operate depends on where you and your players are; that is on the operator.
- Without Upstash configured the play store is a JSON file, which is only safe on one long-lived server. On Vercel the app refuses real play until Redis is connected, so a payment can't be replayed across instances.
- A win the house can't pay (empty pool, empty bank, or a buy and the USDC fallback both failing) is recorded and surfaced to the player with their signature so the operator can make it right. It is never silently swallowed as a loss. A buy that was sent but hadn't confirmed when the request ended shows as "confirming" with its transaction link and is never re-sent, so a winner can't be paid twice.
- SOL fees land in the treasury as SOL and prizes are bought with USDC, so if most players pay in SOL, top up USDC now and then.
- Token account rent is a real cost at 50¢ stakes: about 0.0016 SOL (roughly 18¢ at $117 SOL) each time a player wins a stock they don't hold yet. Raising the fee, lowering the win chance, or preferring prizes the player already holds are all one-line changes.
- Tokenized stocks carry issuer, liquidity and regulatory risk and may be unavailable in your jurisdiction. Not investment advice.
