# Lotus on NEAR

One NEAR contract: an order book on price bins where resting limit orders earn yield, and four agents (maker, taker, curator, borrower) that use it together with NEAR Intents.

NEAR Hackathon, track `defi`. Testnet only, mock tokens. Everything below runs with no funds and no account.

- **App:** https://lotus-near-app.vercel.app (Trade, Options, Earn, Borrow, Docs; reads the testnet contract live)
- **Single-page view:** https://lotus-near.vercel.app (activity, book, coverage, loans, quotes)
- **Contract:** `lotus-pool-1114.testnet`

## Try it

### 1. The contract, in scenario tests

Needs Rust (`rustup`). The toolchain is pinned to 1.86.0 by `rust-toolchain.toml`.

```
cd contracts/lotus_pool
cargo test -- --nocapture
```

You see 14 tests pass. Among the printed lines:

| Line | What it shows |
|---|---|
| `bob sells 5 ETH -> 9947.015894 USDC ; directional 4973.507798 / two-way 4973.508096` | Two lanes at the same price are filled pro rata |
| `1 ETH sold into a directional-only bin: fee 0.000199 ETH` and `two-way-only bin: fee 0.000399 ETH` | Each lane has its own taker fee (2 and 4 bps) |
| `dave buys back 2.500250 ETH ... carol now holds 10003.979603 USDC` | Two-way liquidity trades back at the same price and earns a fee each way |
| `after 30 days: alice's bid at 1 500 is 15055.112060 USDC ; erin's bid at 1 995 is 5000.000000 USDC` | A bid far from the price grows with the yield; a bid close to the price stays liquid |
| `bob sells 20 ETH: 5100.000000 USDC out ... limited_by_hot_reserve = true` | If the price moves faster than the recall, the swap takes the liquid reserve and stops: no revert, no debt |
| `anyone calls rebalance: ... ok = true` | Anyone can restore the coverage; the order is then filled at its limit price |
| `knock-out at 1 900: lena receives 10.002000 ETH for her 19 000 USDC ; ben keeps 0.033527 ETH` | A leveraged position ends by filling the lender's bid at its own price: no oracle, no liquidator, no bad debt |

### 2. The agents, in dry-run

Needs Node 23.6 or later. Dry-run is the default: it reads contract views and asks the NEAR Intents 1Click API for quotes with `dry: true`. Nothing is signed or sent, and no `npm install` is needed.

The contract is deployed on testnet at `lotus-pool-1114.testnet` (address in `deployments/testnet.json`), with a demo book around 1 815 USDC/ETH. The agents read it without a key.

```
node agents/taker.ts sell 1.5     # compares the Lotus pool with a NEAR Intents route, picks one
node agents/maker.ts              # plans a ladder of orders, shows what each one earns
node agents/curator.ts            # applies the coverage rule, quotes the cross-chain yield route
node agents/borrower.ts open 1000 # picks a lendable bid, computes the minimum margin and the leverage
node agents/borrower.ts status 1  # a leveraged position opened on testnet
```

- **taker**: prints the pool quote, a real 1Click quote ETH to USDC, the effective price of each route and the route it keeps.
- **maker**: prints directional bids below the price and two-way positions around it, with the fee of each lane and the yield for the bids far enough from the price.
- **curator**: prints the liabilities by distance to the price, how much the coverage rule lets it allocate, and a real 1Click quote `USDC -> gtUSDCp` (a Morpho vault on Base, reached through NEAR Intents).
- **borrower**: prints the loan book, picks the offer with the highest LTV, then prints the prepaid interest, the minimum margin, the leverage and what happens at the barrier. The closer the lender's bid is to the price, the higher the leverage: the LTV is the bid price over the current price.

If no contract address is configured, each agent prints `pool not reachable: ...` and still runs the NEAR Intents part.

Every agent takes `--execute` to send its transaction on testnet, signed with `~/.near-credentials/testnet/$NEAR_ACCOUNT.json`. Your account needs mock tokens first: add `--faucet`. Each of these paths was run once on 14 November 2026 (a swap, an allocation, seven orders, loan 1).

### 3. The market on testnet

`scripts/simulate.ts` runs a market on the deployed contract with six accounts: two makers (`lotus-mm-a-1114.testnet`, `mm-b.lotus-pool-1114.testnet`), three takers (`tk-a`, `tk-b`, `tk-c`) and a borrower (`lev`), all sub-accounts of `lotus-pool-1114.testnet` except the first. Maker A provides two-way liquidity around the price, maker B directional ladders and a lendable bid 12 bins under the price. Each round, the takers swap, pulled back toward the starting price, so the two-way liquidity is crossed back and forth. In round 3 the borrower opens a loan; in round 7 a taker sells until the price reaches the lender's bin and another account calls `knock_out`; in round 15 a second loan opens, and it is closed near the end.

```
node scripts/simulate.ts --rounds 40        # needs the account keys; read-only judges can skip it
```

To check what it did, read `stats()` with no key:

```
curl -s https://test.rpc.fastnear.com -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"query","params":{"request_type":"call_function","finality":"final","account_id":"lotus-pool-1114.testnet","method_name":"stats","args_base64":"e30="}}' \
  | node -e 'const r=JSON.parse(require("fs").readFileSync(0)).result;console.log(Buffer.from(r.result).toString())'
```

You see the number of swaps, the volume in USDC, the fees paid to each lane, and the loans opened, closed and knocked out. Every transaction is visible on https://testnet.nearblocks.io/address/lotus-pool-1114.testnet.

### 4. The web page

Open https://lotus-near.vercel.app, or locally:

```
python3 -m http.server 8000
```

then `http://localhost:8000/web/index.html`. You see the activity counters, the live book by lane, which bids are liquid and which earn yield, `coverage()`, the loan book, a quote form, and a maker form where you pick the LP type first. The maker form prints the `place` call and the `near` CLI command; signing from the page is not built.

### 5. The MCP server

```
pnpm install
node mcp/server.ts
```

A stdio MCP server with read-only tools: `lotus_quote`, `lotus_book`, `lotus_coverage`, `lotus_liabilities`, `intents_dry_quote`.

## How the pool works

- **One bin, two lanes.** The maker picks the lane when placing the order. `Directional` is a limit order, filled once. `TwoWay` stays in the bin and trades back at the same price. At the same price, both are filled pro rata to their size.
- **A fee per lane.** The taker pays the limit price plus the fee of the lane it consumes: 2 bps for directional, 4 bps for two-way. The fee goes to the makers of that lane.
- **Residency.** An order stays in the book while its cash sits elsewhere. The curator may send bid liquidity to a yield source, as long as the bids closer than `warm_distance` bins to the price stay covered by liquid funds (`coverage()`). The yield is paid to the bids far from the price: their size grows.
- **When the price outruns the recall.** `quote` and `swap` count only liquid funds. The swap stops at the liquid reserve, `rebalance()` (open to anyone) recalls the shortfall, and the order is filled later at its limit price. The curator's fee is suspended while coverage is broken.
- **Leverage.** A directional bid can be marked lendable at a yearly rate. A borrower takes its cash, prepays the interest, and buys the asset, which stays in the contract. If the price reaches the bid's bin, anyone calls `knock_out`: the lender's bid is filled with the collateral at its own price. The collateral must cover that fill when the loan opens, so the lender is repaid in every case.
- **Options.** The same lease, sold as an option: a leasable bid at K is a put of strike K, a leasable ask a call. The buyer prepays `rate * K * size * time to expiry`; the leased part leaves the book; exercise is physical at K, with no oracle. Expiries are the next four Fridays at 08:00 UTC. `scripts/seed-options.ts` wrote 12 strikes on testnet, bought 20 options and exercised one.
- **No add-and-remove in one block.** An order cannot be cancelled in the block it was placed.

The full interface is in [`llms.txt`](llms.txt).

## What is real and what is simulated

| Part | Status |
|---|---|
| Order book, lanes, fees, coverage rule, leverage | Real contract code, covered by the tests |
| Tokens | Mock ETH and USDC as internal balances, minted by `faucet`. No NEP-141 deposit. |
| Yield source | Simulated inside the contract at a fixed rate. `allocate` and `recall` are instant. |
| NEAR Intents | NEAR Intents has no testnet. The agents request real mainnet quotes with `dry: true`. No intent is settled. |
| Prices | `price = bin * tick` (linear grid). Pool prices come from mock orders; 1Click prices are real. |
| Storage | State lives in standard collections loaded on each call. Fine for a demo, not for production. |
| Leverage trigger | `knock_out` reads the last traded bin. A time-averaged price is the intended trigger. |

Not built: several latency classes, dynamic fees, margin on options.

## Layout

```
contracts/lotus_pool/   Rust contract (near-sdk 5) and its tests
agents/                 taker.ts, maker.ts, curator.ts, borrower.ts, lib/
web-app/                Next.js app (Trade, Options, Earn, Borrow, Docs)
web/index.html          one static page, reads the contract over RPC
mcp/server.ts           MCP server
scripts/deploy.ts       testnet deployment and demo book
llms.txt                interface description for agents
```

## Origin

The idea of yield on resting limit orders comes from Lotus on Stellar (HackMeridian, October 2026), by the same author. No code from it is reused: all code in this repository was written on 14 November 2026 for NEAR, with AI assistance (Claude Code). Libraries: `near-sdk` 5 (contract), `near-api-js` 7.3.1 (signing, only with `--execute`), `@modelcontextprotocol/sdk` (MCP server).

## License

MIT, see [LICENSE](LICENSE).
