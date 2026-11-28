# Cross-chain ladders on NEAR Intents

**Live: [loomdesk.trade/cross](https://loomdesk.trade/cross)** · NEAR Hackathon 2026 · tracks: Unstoppable DeFi, Open Innovation

A liquidity ladder on any two of 70+ coins across 30+ chains (SOL, ZEC, XRP, DOGE, SUI, TON coins, stablecoins and more). It is opened from a Robinhood Chain wallet, filled by 1Click's market makers, and held the whole time in the owner's own NEAR Intents account. One signature stops it and sends everything back to the wallet as USDG.

This repository is the NEAR Intents part of [LoomDesk](https://loomdesk.trade), the liquidity marketplace on Robinhood Chain. All of it was written during the hackathon, from 5 to 9 November 2026.

## The problem

A ladder is a set of buy rungs below the price and sell rungs above it. Each fill turns into the opposite order one step away, so every round trip keeps the step. On one chain this is a Uniswap position. Across chains it has meant bridges, a wallet per chain, and usually handing the coins to a custodian or a centralized exchange.

## What we built

- **Any pair.** Both sides can be any coin 1Click quotes. A keeper job probes which pairs are quoted both ways and what a swap costs each way. Any other pair is checked live when picked.
- **Open from one wallet.** The user picks the pair, a shape (spot, curve or bid-ask), a step and 1 to 20 rungs a side, then an amount of USDG, ETH or WETH on Robinhood Chain. One button does the rest:
  - the user signs the intent that adds the ladder's key
  - the wallet sends one transfer to a 1Click deposit address, which swaps it half into each coin of the pair and delivers it into the user's Intents account
- **Runs itself.** Once a minute the keeper reads a live quote for each rung. It fills a rung only when 1Click pays at least the rung's price. A filled rung flips to the other side one step away. Deposits made later are added to the rungs.
- **Stop and withdraw.** One ERC-191 signature carries the whole exit: a transfer of each coin into a 1Click deposit account that pays USDG to the owner's wallet on Robinhood Chain, and the removal of the ladder's key. The verifier settles all of it together or none of it.

## How NEAR fits

| Piece | What it does here |
|---|---|
| **Intents verifier** (`intents.near`) | Each user's inventory sits in their own Intents account, whose id is their EVM address in lower case. |
| **ERC-191 intents** | The user's EVM wallet signs `add_public_key` / `remove_public_key` and transfer intents. The site publishes them through the solver relay's `publish_intent`. |
| **Delegate key (ed25519, NEP-413)** | Each ladder gets its own key on the user's account. The keeper signs the rung swaps with it as NEP-413 payloads that 1Click generates and settles. |
| **1Click** | Quotes (dry for probes and previews), deposit addresses for funding from Robinhood Chain (`ORIGIN_CHAIN`), deposit accounts inside Intents for swaps and send-backs (`INTENTS`), swap status. |
| **Verifier views** | `mt_batch_balance_of` (what a ladder holds), `public_keys_of` (is the key on), `current_salt`. |

## Custody: why the user's coins stay theirs

- **Never held by us.** The coins never leave the user's own Intents account until the user withdraws them.
- **A narrow key.** The ladder's key is a full key to the verifier, so the keeper refuses to sign anything but one shape of intent ([`guardSwap`](keeper/src/intents/ladder.ts)):
  - exactly one `transfer`
  - signed by the owner's account
  - of exactly the quoted amount of exactly the quoted asset
  - to the 1Click deposit account named in the quote
  - with a deadline under an hour
- **Withdrawals to the owner only.** A keeper withdrawal of EVM coins goes only to the owner's own address ([`guardWithdraw`](keeper/src/intents/ladder.ts)), and only on a request the owner signed.
- **The site cannot use the key.** The site makes the key and seals its seed to the keeper's X25519 public key ([`intents-seal.ts`](site/src/lib/server/intents-seal.ts), [`seal.ts`](keeper/src/intents/seal.ts)). The site cannot open what it sealed, so a copy of the site's database cannot trade.
- **The owner ends it.** One signature removes the key and sends everything back, at any time.

## Layout

```
keeper/src/intents/     codec (base58, NEP-413 hash, ed25519), seal (X25519 + AES-GCM), ladder (rungs, guards, top-up), 1Click client
keeper/src/jobs/        intentsLadders: lay, fill, top up, withdraw, every minute · intentsPairs: the both-ways probe, every six hours
keeper/scripts/         preview: what a ladder looks like on a pair right now (no keys)
keeper/test/            codec, seal (site seals, keeper opens), guards, rung layout, top-up
site/src/               the Next.js parts of loomdesk.trade: the /cross page and builder, the server side (keying, deposits,
                        send-back, live pair checks), the API routes. Shown as deployed. They build inside LoomDesk's app.
db/migrations/          the four tables: ladders, fills, pairs, deposits
poc/                    the first proof of concept (5 November): a ladder as a NEAR Intents solver on the relay, the 1Click
                        taker path, and the delegation proof on mainnet
```

## Run it

Node 22 or newer.

```bash
npm install
npm test                          # 10 tests: codec, seal round trip with the site's code, guards, rungs, top-up
npm run typecheck
npm run preview -- SOL USDC       # live 1Click quotes, no keys: cost each way, the least step, the rungs
npm run preview -- ZEC DOGE 200 curve 2.5 5   # dollars, shape, step %, rungs a side
```

The keeper jobs against your own Postgres (with `db/migrations` applied):

```bash
DATABASE_URL=postgres://... INTENTS_SEAL_KEY=<x25519 private key, hex> npm run job -- intents-pairs
DATABASE_URL=postgres://... INTENTS_SEAL_KEY=<x25519 private key, hex> npm run job -- intents-ladders
```

`ONECLICK_JWT` (a 1Click partner key) is optional. Without it 1Click adds 0.25% to each swap.

The proof of concept: `cd poc && npm install && npm test` (type check plus 5 tests, including an end-to-end run against a mock relay).

## On mainnet

- **Delegation proven on 5 November.** An add-key intent settled in 3 s, the delegate signed a $5 swap, and the remove-key intent settled in 3 s ([`poc/`](poc/)).
- **Live since 6 November, listed since 9 November** at [loomdesk.trade/cross](https://loomdesk.trade/cross).
- **Coverage on 9 November:** 74 coins on 32 chains could be laddered. The table held 615 pairs quoted both ways, and any other pair is checked live.
- **A real round trip.** $20 went in through two ladders and came back as 19.73 USDG after stopping. The ~1.4% difference is 1Click's swap fees across opening and closing.

## Honest limits

- **Every swap pays 1Click's fee**, typically 0.2% to 0.5%. A pair's step has to clear a full round trip, so the site refuses steps under 1.5× that cost.
- **One open ladder per coin per wallet.** A ladder lays from the account's whole balance of its two coins.
- **Fills need movement.** A ladder only earns when the price moves past its rungs.
- **Some listed coins have no quotes for us.** For example, PEARL had none from any 1Click mode on 9 November, so it is shown as listed and not offered.

## License

MIT
