# Beram (బేరం)

Haggle out loud with four shopkeepers in a bazaar, in English, Telugu or Hindi. Each shopkeeper is a NEAR account. You can talk one into a discount, but never into a loss: the market contract refuses any sale below what the shop paid.

- **Live:** https://beram-chi.vercel.app (NEAR testnet)
- **Contract:** [`market.beram.testnet`](https://testnet.nearblocks.io/address/market.beram.testnet)
- **Tracks:** Games With Real Economies, Agent Economy
- Built at NEAR HACKATHON, November 2026. Solo.

## The problem

Bargaining is how most of India buys things, and no game lets you do it in your own language. Games with "AI merchants" also have a trust problem: if the merchant is a language model, a clever prompt can talk it into selling for nothing. Beram puts the merchant's limits on-chain, where no prompt can reach them.

## Try it (about two minutes)

| Do | See |
| --- | --- |
| Open https://beram-chi.vercel.app and press **Play**. Keep or change the name, press Enter. | The bazaar opens. Your purse chip shows **100** annas. Behind the scenes a testnet account like `yourname-1a2b.treasury.beram.testnet` was created for you. |
| At **Lakshmi**'s stall, tap the **masala** price tag. | The haggle scene opens. Lakshmi names a price a little above the tag. |
| Type `8 annas` and send. | She counters. The two price tags on the rail slide toward each other. A "heard: 8" chip shows what she understood. |
| Type the price she just named and send. | A **Shake on N annas** button appears with a 90-second ring. Her offer is now on-chain. |
| Press **Shake**. | A stamp lands, then a receipt with a testnet transaction link. Your purse drops by the price and the masala is in your bag. |
| Switch the language to **తె** and haggle at another stall, e.g. `అక్కా, ఎనిమిది అణాలకు ఇవ్వండి` ("sister, give it for eight annas"). | The shopkeeper answers in Telugu and the "heard" chip shows 8. |
| Offer `1 anna` three times. | "That is an insult." Then "Enough. Try another stall." and the talk ends. Even if a shopkeeper agreed, the contract would refuse the offer (see the refused transaction below). |

Voice: hold the **talk** button (or the space bar) in Chrome or Edge. Typing works everywhere.

### Check it without a browser

```bash
npm install
npm run demo -- https://beram-chi.vercel.app   # starts a guest, haggles, shakes on a real testnet deal, prints the link
npm test                                       # 26 server tests, no network
cd contract && cargo test                      # 12 contract tests, no network
```

`npm run demo` exits non-zero if any step does not match what this README says.

## Proof on chain

| What | Where |
| --- | --- |
| A real deal: a player paid 26 annas for cotton | [C3CKQv25…xDF](https://testnet.nearblocks.io/txns/C3CKQv25wTxhkrydstNKWafYtBxu3SC46WuGeG6jxeDF) |
| A real refusal: Lakshmi's key tried to sell masala for 1 anna; the contract panicked `BelowCost: price 1 < floor 9` | [GSdrY8aL…c64c](https://testnet.nearblocks.io/txns/GSdrY8aLRrquoHVmqVHfF1HUrhNgKojwJivRtAc6c64c) |
| Each shop key can call one method and move no NEAR | `lakshmi.beram.testnet` key: `FunctionCall { method_names: ["offer"], receiver_id: "market.beram.testnet" }` |

## What NEAR does here

- **A sub-account per shopkeeper.** `lakshmi`, `rafiq`, `chinna` and `bose.beram.testnet` each hold their own purse and stock in the market contract.
- **Keys scoped to one method.** A shopkeeper's key can only call `offer`. A player's key can only call `accept`. Neither can transfer NEAR or change the rules.
- **Two-signature deals.** The shop posts an offer for an exact price, valid 90 seconds. The deal happens only when the player's key accepts it.
- **The loss guard is contract code.** `offer` refuses any sale below the shop's average cost plus its margin, and any purchase above its bid ceiling. `accept` checks again.
- **The economy runs on-chain.** Every price comes from one file, [`contract/src/pricing.rs`](contract/src/pricing.rs). Prices move with stock. A `tick` (at most once a minute, anyone can call it) makes shops produce goods and the town buy them. `simulate(days)` forecasts prices from the live state without changing it.
- **Private inference.** Every shopkeeper line comes from `Qwen/Qwen3.8-27B` on NEAR AI Cloud (`cloud-api.near.ai/v1`), a model NEAR AI runs inside a Trusted Execution Environment. Its attestation report (Intel and NVIDIA quotes) is at `GET /v1/attestation/report?model=Qwen/Qwen3.8-27B`. The model also reads spelled-out numbers in Telugu and Hindi ("ఎనిమిది", "आठ"). Model choice and scores: [`src/lib/llm/BAKEOFF.md`](src/lib/llm/BAKEOFF.md).

## How a price is decided

Three layers, each stricter than the last:

1. **Temperament** ([`src/lib/haggle/`](src/lib/haggle)): what the shopkeeper says, when to concede, when to walk away. Language model when configured, scripted lines otherwise.
2. **Rules clamp** (server): a private reservation price per talk. No reply may go below it.
3. **Loss guard** (contract): no sale below cost, no purchase above the ceiling. This is the one that holds even if the first two are fooled.

## Honest limits

- **Purses are balances in the contract.** Each purse is a whole-number anna balance inside `market.beram.testnet`, backed 1:1 by testnet NEAR deposited at registration (1 anna = 0.0001 NEAR). NEAR function-call keys cannot attach NEAR to a call, so a native transfer per deal was not possible with scoped keys.
- **The server signs for players.** Player keys are derived on the server from a secret, so there is no wallet popup and no database. This is fine for testnet play money and not for real money.
- **Testnet only.** NEAR Intents has no testnet, so cross-chain payments are not built.
- **Scripted fallback.** If the model takes longer than 6 seconds, returns something invalid twice, or the $10 hackathon credit runs out, that turn uses scripted lines from the same rules file and the scene says so. The opening line of every talk is scripted.
- **The server knows the reservation price.** NEAR AI private inference hides the prompt from the model host, not from this game's server.

Not built: NEAR Intents, Chain Signatures, social login, full NEP-245 (the contract exposes a read-only subset), meta transactions, the traders leaderboard and the in-app "watch the ledger refuse" button.

## Run it yourself

```bash
npm install
npm run dev            # with no .env: an in-memory market and scripted shopkeepers, fully playable
```

Your own testnet copy:

```bash
near account create-account sponsor-by-faucet-service <you>.testnet autogenerate-new-keypair save-to-legacy-keychain network-config testnet create
node scripts/setup.mjs <you>.testnet          # dry run: prints the 13-step plan, sends nothing
node scripts/setup.mjs <you>.testnet --run    # asks for "yes", creates accounts and keys, deploys, writes .env
```

Then add `SESSION_SECRET` and `PLAYER_KEY_SECRET` (any long random strings) to `.env`, and optionally `NEARAI_API_KEY`. See [`.env.example`](.env.example). Needs Node 22.22 or later and, for the contract, Rust with `cargo-near` (versions in [`contract/NOTES.md`](contract/NOTES.md)).

## Repo map

| Path | What |
| --- | --- |
| `contract/` | Rust market contract (near-sdk 5.30), 12 tests |
| `scripts/setup.mjs` | Idempotent testnet setup |
| `scripts/demo.mjs` | End-to-end check against any deployment |
| `src/lib/chain/` | The only code that talks to NEAR or holds keys |
| `src/lib/haggle/`, `src/lib/llm/` | Negotiation engine, temperaments, NEAR AI client, scripted fallback |
| `src/app/api/` | Route handlers |
| `src/app/`, `src/components/`, `src/i18n/` | Screens and the three languages |
| `docs/` | The design this was built from |

## Built with

Next.js 16, React 19, Tailwind 4, Motion, Phosphor icons, near-api-js 7, near-sdk-rs 5.30, NEAR AI Cloud (OpenAI-compatible client). Fonts: Baloo 2, Baloo Tammudu 2, Anek (SIL Open Font License). Landing-page section rhythm loosely follows the free Framer template "Newcomer" by Felix Clausen; no assets, text or code were copied.

All code in this repository was written during the hackathon window (from November 13, 2026).

## Hackathon submission

- **Deadline:** November 14, 2026, 23:59 UTC (November 15, 05:29 IST). Repo must be public by then.
- **Form fields:** project name, team lead, email, team size, tracks, NEAR mainnet payout account, public repo link, X demo post link, "What did you build?" (20 to 2,000 characters), consent.
- Rules: https://nearhackathon.com/HACKATHON.md

## License

MIT. See [LICENSE](LICENSE).
