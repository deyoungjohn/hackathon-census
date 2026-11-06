# Trador

- Source: https://hackathons.solana.com/hackathons/stocklana/projects/c06c1643-f440-488b-b8d1-7371ed2cf35f
- Retrieved: 2026-10-23
- Status: Submitted (non-winner, public)
- Builder: @hawa
- Wallet: `31emUdoGtD98AFcFcebTqmx3fsMWjwqPxprKqH62y33P`
- Submitted: 2026-09-25T19:22:03.532Z
- GitHub: https://github.com/hawabuilds/trador
- Demo: https://drive.google.com/file/d/18102Z50FK5TG7iKm71bQefEmbvnbAz8v/view?usp=sharing
- Pitch Video: https://youtu.be/Xe4WDS4D5uo
- Bounty tracks: Best Use of Tessera, Pre-IPO stocks

---

## Platform page text (verbatim)

# Trador

stonks and stocks. same app. the trading terminal for coins priced in tokenized stocks on Solana. https://www.trador.one/

@hawa

·

Stocklana

·

Sep 25, 2026

GitHub

Demo

Pitch Video

## Competing In

Best Use of Tessera, Pre-IPO stocks

$6,000

## About

Two launchpads now let you launch a coin priced in a real stock instead

of SOL. StonkFun, which runs on Raydium LaunchLab, and pump.fun Custom

Pairs. So a coin can be denominated in NVDAx, and a StonkFun reward

launch pays holders back in stock. Nobody had built a place to trade any

of it. So we did.

WHAT IT DOES

Trador is where you find and trade stonks — launchpad coins priced

against a real tokenized stock — and the stocks themselves, in one app.

Tap either one and you get a chart, a live trade tape, comments, and

buy/sell. Your holdings live in a Stonkfolio, split between stocks and

stonks, and you can rebalance from there. There's news on the companies

behind the stocks people are trading against.

HOW IT WORKS

The chain decides what exists. The store keeps it. Providers only

decorate it.

A coin is in Trador if a launchpad we recognise launched it, and either

it's priced against a verified stock, or it's priced in SOL or a

stablecoin and pays holders in stock. We work that out by reading the

launchpad's own accounts on chain — a StonkFun launch is identifiable

because its LaunchLab pool records StonkFun's config. Never from a

token's name or a listing site.

The stock list is the part that matters most. It decides which mints a

coin is allowed to claim a pairing against, so a wrong entry is a

laundering route — mint a token called OPENAI, pair a coin to it, and

the coin borrows a real asset's credibility. So we don't assert the

list, we derive it. We census every StonkFun pool, read each candidate's

mint account, and group by mint authority. Only families whose authority

we recognise get in.

Two things from that census are why we test the authority and not the

name. xSOL is quoted against by 3,441 launches and would pass any rule

aimed at xStocks — but it's a leveraged SOL derivative, not a stock. And

tOpenAI sits right next to PreStocks' OPENAI under a different

authority. Two tokens offering OpenAI exposure from two different

issuers. Names can't tell them apart. Authorities can, instantly.

100 mints verified across four issuers: 24 Backed xStocks, 9 PreStocks,

3 Tessera, 64 Backpack Securities.

Trades go through Jupiter in one signature. Market caps are price times

supply, read off chain, never guessed. Charts are oriented by mint so

they never come out inverted. An always-on indexer watches the chain and

keeps the universe growing.

Create builds a launch from live chain state — the program, the config

behind it, the quote mint, the rent and fees — then signs it. It works

for both StonkFun and pump.fun Custom Pairs. pump.fun isn't on devnet,

so that path can only be run on mainnet with real SOL. That's where we

tested it.

BUILT WITH

Next.js on Vercel, Privy for login and signing, Jupiter for quotes and

swaps, Supabase for the store, Helius for the indexer, and an always-on

worker on Railway.

STATUS

Live at trador.one since 20 September. 36 users at launch, 62 by the

24th. One coin launched through Create on mainnet — DICKBUTT, priced in

SPCXx, on the 22nd.

https://www.trador.one/

https://x.com/Tradorone
