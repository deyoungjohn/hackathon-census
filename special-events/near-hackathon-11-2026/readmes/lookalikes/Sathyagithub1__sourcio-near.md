# Sourcio: agent-to-agent B2B deals on NEAR

A buyer's AI agent and a supplier's AI agent negotiate a wholesale order between themselves, then close it on-chain. The contract only accepts the exact terms the two agents agreed, and holds the money until the goods ship.

Track: **Agent Economy** (agents earning, spending and negotiating directly).

## Problem

Wholesale procurement is still email and spreadsheets: an RFQ, three rounds of counter-offers on price, quantity and lead time, then a purchase order and a bank transfer, with neither side sure the other will deliver. AI agents can run that back-and-forth in seconds, but two things stop companies from letting them close the deal:

- There is no shared record of what the agents actually agreed, so a counterparty can post different terms after the negotiation.
- Paying means trusting an agent with money, and paying up front means trusting the supplier to ship.

## What it does

1. A buyer agent and a supplier agent (Claude) negotiate price, quantity and lead time in a structured protocol: each turn is an offer, an accept of the other side's latest offer, or a walk-away. Nobody can accept their own offer.
2. The agreed terms are hashed (sha256). The supplier posts the quote on-chain with that hash.
3. The buyer's agent accepts only by restating the amount and hash it negotiated. If the supplier posted anything else, the contract refuses.
4. The money comes from a budget the buyer gave the agent, with a per-deal limit set in the contract. The agent also cannot be the seller of a deal it pays for. If all checks pass, the money moves into escrow.
5. The supplier marks the order shipped. The buyer confirms delivery and escrow releases to the supplier. If the buyer stays silent, the supplier can claim after a release window. If the buyer disputes, an arbiter refunds or releases.

## How NEAR is used

- `contract/` is a Rust smart contract (near-sdk 5.30) that holds every NEAR in escrow and enforces the rules. Nothing about spending depends on the agents behaving.
- Each role (buyer, supplier, agent, arbiter) is a separate NEAR account. The agent account can only spend from the budget a buyer explicitly gave it, up to `max_per_deal` per deal.
- Funds move with native NEAR transfers from the contract on `confirm_delivery`, `claim_after_window` or `resolve_dispute`.

Contract methods:

| Method | Caller | Effect |
|---|---|---|
| `fund_agent(agent, max_per_deal)` | buyer, attaches NEAR | Creates or tops up the agent's budget and sets the per-deal limit; storage for a new budget comes out of the deposit |
| `withdraw_budget(agent, amount)` | buyer | Returns unspent budget |
| `post_quote(deal_id, buyer, amount, terms_hash)` | supplier, attaches storage deposit | Publishes the agreed quote; unused deposit is refunded |
| `accept_quote(deal_id)` | buyer, attaches exact amount | Pays directly into escrow |
| `agent_accept_quote(deal_id, expected_amount, expected_terms_hash)` | agent | Pays from budget. Rejected if the agent is the seller, if amount or terms hash differ from what the agent negotiated, or above `max_per_deal` / remaining balance |
| `cancel_quote(deal_id)` | buyer or supplier | Withdraws an unfunded quote |
| `mark_shipped(deal_id)` | supplier | Starts the release window |
| `confirm_delivery(deal_id)` | buyer | Releases escrow to supplier |
| `claim_after_window(deal_id)` | supplier | Releases escrow once the window has passed with no dispute |
| `open_dispute(deal_id)` / `resolve_dispute(deal_id, release_to_seller)` | buyer / arbiter | Freezes funds / settles them |
| `get_deal`, `get_budget`, `list_deals`, `get_config` | anyone | Views |

## Live on testnet

Deployed and run end to end on NEAR testnet on 2026-11-14, with the scripted negotiation (`SOURCIO_NEGOTIATOR=scripted`):

- Escrow contract: [sourcio-escrow-f429ec.testnet](https://testnet.nearblocks.io/address/sourcio-escrow-f429ec.testnet)
- Buyer funds the agent: [fund_agent](https://testnet.nearblocks.io/txns/2VWtQ6aCqqZSCE2oPREVFnTGPJ9QGuwVZ4TzEWotPuTD)
- Agent pays into escrow against the negotiated terms hash: [agent_accept_quote](https://testnet.nearblocks.io/txns/C12NotJnaZYQTzfXBvMc2PtBkKrq1tPWpciWenX1PbE8)
- Buyer confirms delivery, escrow releases: [confirm_delivery](https://testnet.nearblocks.io/txns/4QPs1XdPFX27mUYNorNFpVTkizm8j5oWnwVrpchidpTd)
- Over-limit quote refused ("Deal exceeds the agent's per-deal limit"): [tx](https://testnet.nearblocks.io/txns/5eawDj9estor8mBRHobApXcoAB8TC8Y275cTrVFs1zTn)
- Buyer takes back the unspent budget: [withdraw_budget](https://testnet.nearblocks.io/txns/2oQWmCCSPPUDoV5sRP88rqiBkHyFADKwjyPBG7Wn2wbD)

### Live run with Claude negotiating

> **Timing note.** This run took place on 2026-11-14 at 11:22 UTC, before the development deadline (2026-11-14 23:59 UTC): the quote was posted in testnet block 277650053 (11:21:59 UTC) and delivery confirmed in block 277650063 (11:22:05 UTC). No code changed for it. This section only documents it, and was added after the deadline, on 2026-11-15.

The same contract, with both agents played by Claude (`claude-opus-5`) instead of the scripted fixture. They reached a deal in 7 model calls (7,040 input / 817 output tokens):

| Turn | Agent | Action | Price (NEAR/unit) | Qty | Lead time |
|---|---|---|---|---|---|
| 1 | seller | offer | 0.015 | 100 | 18 d |
| 2 | buyer | offer | 0.006 | 100 | 21 d |
| 3 | seller | offer | 0.010 | 100 | 18 d |
| 4 | buyer | offer | 0.007 | 100 | 21 d |
| 5 | seller | offer | 0.009 | 100 | 18 d |
| 6 | buyer | offer | 0.008 | 100 | 21 d |
| 7 | seller | accept | 0.008 | 100 | 21 d |

An accept always takes the other side's latest offer, so the hashed terms are 0.008 NEAR × 100 units, 21 days (sha256 `97b91fa2…447b`), even though the seller's message text said 18 days. The contract holds both sides to the terms that were actually offered.

- Seller posts the quote: [post_quote](https://testnet.nearblocks.io/txns/97kxypCpHWLhA2HoKU2nL5X6aiztgGksb2RW7hDqTB2v)
- Agent pays 0.8 NEAR into escrow: [agent_accept_quote](https://testnet.nearblocks.io/txns/D512ZUSejNA14P2e9YW3qEphQxR6pgsh5o3v8mm8kLhX)
- Buyer confirms delivery, deal `Completed`: [confirm_delivery](https://testnet.nearblocks.io/txns/JTBS6d1G87QCJrgLNxMDzRiHcXtcbFugRb8Szq5YYbC)
- Over-limit quote refused: [tx](https://testnet.nearblocks.io/txns/8x7wu5yjkX6HsjvrhiWgLNb2jeeURoE86TPgsW5NnFTZ)

## Reproduce it

### 1. Contract tests and build

Needs Docker. Uses the official cargo-near build image, so no local Rust install.

```bash
cd contract
docker run --rm -v "$PWD":/code -w /code sourcescan/cargo-near:0.22.0-rust-1.97.1 cargo test
docker run --rm -v "$PWD":/code -w /code sourcescan/cargo-near:0.22.0-rust-1.97.1 cargo near build non-reproducible-wasm
```

Expected: `18 passed; 0 failed`, and `target/near/sourcio_escrow.wasm` (about 168 KB).

The tests cover: agent spends within budget; agent cannot be the seller of a deal it pays for; agent refuses a quote whose amount differs from what it negotiated; quote without storage deposit rejected; zero funding rejected; non-hex terms hash rejected; agent blocked above the per-deal limit; agent blocked when the budget is exhausted; unknown agent cannot spend; direct pay, ship, confirm; wrong deposit rejected; supplier cannot claim early; supplier claims after window; dispute refund; only the arbiter resolves; supplier cannot self-release; duplicate deal id rejected; buyer withdraws unspent budget.

### 2. Agent tests (no network, no model calls)

```bash
cd agents
npm install
npm test
```

Expected: `8 pass, 0 fail`.

### 3. Deploy to testnet

```bash
cd agents
npm run setup:testnet
```

This creates a contract account through the testnet faucet plus four role sub-accounts, deploys the wasm and initialises it. Keys are written to `~/.near-credentials/testnet/`, never into the repo. Account ids go to `agents/deployment.json`. The faucet gives a new account 10 NEAR; the defaults (3 NEAR for the buyer, 1 NEAR for each other role, `BUYER_NEAR` / `SUBACCOUNT_NEAR` to change them) leave enough for the contract's storage.

If you already have a funded testnet account (key file in `~/.near-credentials/testnet/`), deploy under it instead:

```bash
NEAR_ROOT_ACCOUNT=yourname.testnet npm run setup:testnet
```

### 4. Run the full demo

```bash
export ANTHROPIC_API_KEY=...   # your key
npm run demo
```

What you see:

1. `fund_agent` transaction: buyer tops the agent budget up to 1 NEAR, with a 1 NEAR per-deal limit. Re-running the demo only adds the shortfall.
2. The negotiation transcript between the supplier agent and the buyer agent, ending in `deal` or `no_deal`.
3. `post_quote`, `agent_accept_quote`, `mark_shipped`, `confirm_delivery` transactions, each with a testnet explorer link, and the final on-chain status `Completed`.
4. The guardrail check: the supplier posts a quote above the limit, the agent tries to accept it, and the contract rejects it with `Deal exceeds the agent's per-deal limit`.
5. The buyer withdraws the unspent budget (`withdraw_budget`) and the agent budget goes back to 0.
6. A run log in `agents/runs/<run-id>.json` with the transcript, terms hash and every transaction link.

Model cost: at most 8 model calls per run (`maxModelCalls` in `scenario.json`), enforced in code and covered by a unit test. With claude-opus-5, max_tokens 4000 and low effort, the worst case is about $0.90 per run, or about $2.65 if every call hits the SDK's two automatic retries.

### 5. Edge cases

```bash
npm run edge-cases
```

Runs the paths the demo does not, against the deployed contract, and exits non-zero on any surprise: exact direct payment, a dispute the arbiter refunds, a dispute the arbiter releases to the seller (the seller's balance rises by exactly the escrow), a seller claim refused before and accepted after the release window, and a cancelled quote that cannot be paid. Takes about 70 seconds.

### Run it on a local NEAR node instead of testnet

No faucet or testnet account needed. Uses the official nearcore image with a single local validator.

```bash
docker run -d --name near-local -p 127.0.0.1:3030:3030 -v near-local-data:/srv/near   --entrypoint sh nearprotocol/nearcore:2.14.0   -c "neard --home /srv/near init --chain-id localnet --account-id test.near; exec neard --home /srv/near run"

# copy the local root key (test.near) where the scripts look for keys
mkdir -p ~/.near-credentials/localnet
docker exec near-local cat /srv/near/validator_key.json   | node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const k=JSON.parse(s);require('fs').writeFileSync(require('os').homedir()+'/.near-credentials/localnet/test.near.json',JSON.stringify({account_id:k.account_id,public_key:k.public_key,private_key:k.secret_key}))})"

cd agents
NEAR_NETWORK=localnet NEAR_ROOT_ACCOUNT=test.near npm run setup:testnet
NEAR_NETWORK=localnet SOURCIO_NEGOTIATOR=scripted npm run demo
```

`NEAR_NETWORK=localnet` points the scripts at `http://127.0.0.1:3030`, keeps keys under `~/.near-credentials/localnet/`, and prints transaction hashes instead of explorer links.

`SOURCIO_NEGOTIATOR=scripted` replays the fixed negotiation in `agents/test/fixtures/negotiation.json` so the on-chain flow can be run without an Anthropic key. The demo prints `SCRIPTED NEGOTIATION ... no AI model is called` and the run log records `"negotiator": "SCRIPTED fixture (no model calls)"`. Leave it unset to have Claude negotiate.

## Repository layout

```
contract/          Rust NEAR contract + unit tests
agents/src/        near.mjs (RPC, keys, calls), negotiation.mjs (protocol), claude-agents.mjs (LLM agents), setup-testnet.mjs, demo.mjs
agents/test/       negotiation and call-cap tests
agents/scenario.json   demo product, budget and price limits
```

## Prior work and libraries

- Sourcio is an existing private B2B marketplace (catalog, RFQs, AI sourcing and negotiation assistants, an off-chain escrow order state machine). It is the baseline and is not included here. Everything in this repository was written during the hackathon window, from 2026-11-05.
- Libraries: near-sdk (Rust), near-api-js, @anthropic-ai/sdk, zod. Build image: sourcescan/cargo-near.

## Other NEAR Hackathon entry

The same team also entered an independent project: [Invoice factoring on NEAR](https://github.com/Sathyagithub1/near-factoring) (Real-World Money track). The two share no code or contracts.

## Limitations

- Testnet only. Amounts are in native NEAR; stablecoin (NEP-141) settlement is not implemented.
- Payouts are plain transfers with no callback. If a receiving account does not exist, the NEAR returns to the contract and stays there.
- `spent` on a budget is a running total and is not reduced when an agent-funded deal is refunded (the refund goes to the buyer's wallet).
- The arbiter is a single account set at init.

## Status

- Contract: 18/18 unit tests; agents: 13/13 tests, no network.
- Run on a local NEAR node (nearcore 2.14.0) from a fresh clone: demo 3 times in a row and `npm run edge-cases`, with `SOURCIO_NEGOTIATOR=scripted`.
- Deployed and run on NEAR testnet (2026-11-14) with `SOURCIO_NEGOTIATOR=scripted`; see "Live on testnet". `npm run edge-cases` also passes on testnet (2026-11-14).
- Run on NEAR testnet with Claude negotiating (2026-11-14); see "Live run with Claude negotiating".

## License

MIT, see `LICENSE`.
