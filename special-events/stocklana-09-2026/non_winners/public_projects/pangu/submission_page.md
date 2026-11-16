# Pangu

- Source: https://hackathons.solana.com/hackathons/stocklana/projects/9470e7b2-5217-4107-80c8-bd314685a06f
- Retrieved: 2026-10-23
- Status: Submitted (non-winner, public)
- Builder: @ram
- Wallet: `ESCqVqxdnPo1c3Jpt8URSYrgMZuQD6zfeaBTEbwAV7G9`
- Submitted: 2026-09-24T16:17:57.573Z
- GitHub: https://github.com/ramakrishnanhulk20/Pangu
- Demo: https://pangu-web.vercel.app/
- Pitch Video: https://youtu.be/dZPinNOR7i0
- Bounty tracks: Best Use of Meteora DBC, Best use of Pyth market data

---

## Platform page text (verbatim)

# Pangu

A stock token's first sale usually goes to the fastest bot. Pangu runs it on Meteora's Dynamic Bonding Curve: the curve finds the price, and every buy is checked against a per-wallet cap, optional approved buyers and a Pyth price ceiling. Selling back is always open.

@ram

·

Stocklana

·

Sep 24, 2026

GitHub

Demo

Pitch Video

## Competing In

Best Use of Meteora DBC

$5,000

Best use of Pyth market data

3 months of Pyth Pro access

## About

Pangu (பங்கு) is Tamil for "share": a share of stock, and your fair portion.

## The problem

A new stock token's first sale sets its price and decides who owns it. On a plain bonding curve, the fastest bot or the biggest wallet takes most of it, and nothing stops the price running far above the real stock's. Meteora's presale tools can cap wallets, but they sell at one fixed price and cannot sit in front of a bonding curve.

## What Pangu does

Pangu keeps the curve and adds the rules. It sits on the sale token as a Token-2022 transfer hook, the one part of Solana's token program nothing can route around, so every buy on the DBC pool passes through it.

- One cap per wallet, however many token accounts the wallet spreads its buys over.

- Who may buy: anyone, the issuer's approved list, or wallets holding a verifier's credential on the Solana Attestation Service.

- An optional price ceiling: no buy may push the curve too far above the real stock's price, read live from Pyth.

- Selling back to the pool is always open. No cap, list or price can block an exit.

- The rules end by themselves. When the curve fills and the pool moves to DAMM v2, Meteora removes Pangu from the token for good. If it never fills, every rule lifts when the offering period ends.

## How it uses Meteora DBC

Every Pangu sale is a real DBC pool with a Token-2022 sale token. The sale's rules are written in the same transaction that creates the pool, after the program checks the pool, its config, the paying token, the cap and the end date. It refuses a sale that would hurt its buyers: a paying token the issuer can freeze, or a cap as large as the whole sale. Buyers can pay in USDC or in a tokenized stock like AAPLx. Graduation to DAMM v2 is the standard DBC migration.

## How it uses Pyth

The ceiling is checked inside the transfer hook on every buy, against Pyth's Apple exchange price (Equity.US.AAPL/USD) or AAPLx (Crypto.AAPLX/USD). A stale price refuses the buy instead of guessing, and the app posts a fresh price from Pyth's Hermes service before a buy when it needs one. Pangu enforces Pyth's price on chain rather than displaying it: the program reads Pyth's price account inside the token's own transfer hook, so no app or bot can skip the check.

## What is live on Solana devnet

The whole product, at

https://pangu-web.vercel.app

- /sales and each sale's own page: every Pangu sale on chain, found by scanning the program. The page checks a buy against the rules before your wallet signs.

- /launch: open a sale from one form, logo included, in two transactions for about 0.0193 SOL.

- /verify: set up as a verifier, then issue, check and revoke credentials.

- /portfolio: what a wallet holds in every sale, the room left under each cap, and the sales it issued.

- "Try to break it" on the front page: nine attacks from your own wallet. Seven come back refused by the program, by name, each with a transaction link.

- pangu-sdk on npm, so any launchpad can add the same rules.

## Proof

- Program: 31 Rust tests and 141 bankrun tests. SDK: 178 tests. Devnet scripts: 126 tests.

- A whole sale against the real Meteora programs on a forked copy of mainnet: 38 steps passing.

- Twenty-five written safety rules, C1 to C25, in the threat model. Every rule the program enforces is proven by a named test.

- Code review passes, not an independent audit.

## Mainnet ready

The mainnet build is verified and repeatable. The deploy, sales paid in USDC and AAPLx, and moving the upgrade key to a Squads multisig were rehearsed on a forked copy of mainnet. The mainnet deploy itself is the next step.

## Links

- Live app:

https://pangu-web.vercel.app

- Docs:

https://pangu-web.vercel.app/docs

- Code:

https://github.com/ramakrishnanhulk20/Pangu

- SDK:

https://www.npmjs.com/package/pangu-sdk

- Video:

https://youtu.be/dZPinNOR7i0
