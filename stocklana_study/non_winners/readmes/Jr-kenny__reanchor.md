# Re-Anchor

## The problem

Tokenized US stocks can trade on-chain around the clock. The underlying US stock market does not. When the real market is closed, the last official stock price freezes. The tokenized version keeps trading.

Example:

- Friday: AAPL closes at **$250** on the US stock market.
- The US market is now closed for the weekend.
- On-chain, a tokenized AAPL keeps trading.
- Later that weekend, the tokenized AAPL trades at **$256**.

A trader can now see two different numbers:

- Last trusted underlying stock price: **$250**
- Current on-chain trading price: **$256**

The important question is no longer simply "What is AAPL's price?"

The question becomes:

> Which price should I trust right now, given the state of the underlying market and the on-chain market?

That is what **re-anchor** means. Re-Anchor continuously compares the tokenized-stock market to the most relevant underlying reference and asks whether that reference is still a meaningful anchor, or whether the on-chain price has drifted away from it.

## What the trader gives Re-Anchor

The trader enters an intent:

- Buy or Sell
- Order size (for example $5,000)
- Ticker (for example AAPL)

Re-Anchor does not place the order by itself. The trader stays in control. Re-Anchor evaluates the market and returns how that intent should be treated.

## What Re-Anchor returns

Re-Anchor looks at the current market state, the trusted reference price, premium or discount versus that reference, feed freshness, liquidity/depth, and configured rules. It then returns one of:

- **EXECUTE**. The trade can go through under current conditions.
- **DEFER**. Wait. The current price is not a fair anchor for this side.
- **RESIZE**. The idea is valid but the full size does not fit. Cap the notional.
- **REFUSE**. A required input is missing, paused, or unusable. Do not trade.

These are not arbitrary trading signals. They are an execution gate: a reasoned answer to "should this order run now, against which reference, and at what size?"

## Why BUY and SELL can get different answers at the same price

Same market, same prices:

- AAPL last underlying reference: **$250**
- AAPL tokenized price: **$256**
- Underlying market: **closed**

For a **$5,000 BUY**: paying $256 when the last trusted reference is $250 is adverse. The trader is buying at a premium. The gate may return **DEFER**.

For a **$5,000 SELL**: the same $256 is favorable. The trader is selling above the last trusted reference. The gate may return **EXECUTE**.

That is the difference between Re-Anchor and a price chart that only says "market is closed" or "price is stale." The same divergence is good or bad depending on which side of the trade you are on.

## Simulation behind every decision

Every gate decision includes a simulation, not a black-box verdict.

- **Execute now**. Estimated fill, slippage in basis points, and cost versus the trusted reference.
- **Defer to next regular session**. Historical quantiles (p10 / median / p90) from similar closed-market periods, labeled historical, not a forecast.

The trader can see what the trade means under current conditions before acting.

## Product in one sentence

Re-Anchor is a trading desk that helps traders decide whether the price of a tokenized stock is still anchored to a trustworthy underlying reference, and whether their intended trade should execute, wait, resize, or be refused.

---

## Quick start

```bash
cd /Users/user/Documents/reanchor
npm install
npm run dev
```

Open `http://127.0.0.1:5173`.

| Command | What it does |
| --- | --- |
| `npm run dev` | Vite dev server with market data proxies |
| `npm test` | Engine unit tests |
| `npm run typecheck` | TypeScript strict check |
| `npm run build` | Production build to `dist/` |
| `npm run fixtures:generate` | Regenerate Replay weekend fixtures |

## What you see

**Desk (default landing)**  
A table of every tokenized US equity Bitget currently lists (discovered at runtime from Bitget spot symbols, not a fixed list). Columns: status, token price, trusted reference, gap percent, market state, and the current gate verdict for a $5,000 buy. Click a row for the chart and Gate Panel.

**Live vs Replay**  
Switch in the top bar.

- **Live**: Bitget rToken quotes and US equity reference prints. Same engine. Badge shows `LIVE` when feeds respond.
- **Replay**: Guided weekend demo on recorded fixtures. Badge says `FIXTURE`. Never labeled as real market data.

**Watch the demo**  
Top bar button starts guided Replay: cold open, chapters, captions. Built so you can follow the product in the app itself.

**Backtest**  
Fixture weekends, `n = 190`, with a breakdown that sums to 190. Costly defers stay visible on purpose.

**Rules**  
Rule pack table and threshold sliders. Changing a threshold re-runs the pure engine on Desk and Backtest.

## Demo path

1. Open the app. Desk table on Live, or Replay if offline.
2. Note prices, trusted reference, gap, and session state.
3. Click **Watch the demo** for the weekend story: close, divergence, opposite gate answers for buy vs sell, Monday re-anchor.
4. Open a ticker detail. Flip Buy/Sell on a premium. Read the policy object and the simulation.
5. **Backtest** for gate vs naive outcomes, including costly cases.
6. **Rules** for the thresholds that drive those verdicts.

Research task in one line: "Should I buy $5,000 AAPL rToken this weekend at a premium to the last NYSE close?" The gate returns DEFER for the buy and EXECUTE for the sell at the same premium, with simulation and a policy object. The human still decides.

## Market data

| Input | Source | Discovery |
| --- | --- | --- |
| Token / rToken price | Bitget public spot tickers | All `r*USDT` pairs, loaded from Bitget symbols API |
| Underlying US equity | Finnhub or Twelve Data REST | Per ticker via `GET /api/gate?ticker=` (server key) |
| Session clock | America/New_York calendar | RTH, PRE, POST, OVERNIGHT, WEEKEND |

Vite proxies avoid browser CORS:

- `/api/bitget/*` maps to `https://api.bitget.com/*`

Equity quotes require a server-side Finnhub or Twelve Data key. If a provider or Bitget is down, the request fails explicitly instead of substituting prices.

Replay fixtures are synthetic and always labeled **FIXTURE**.

## Durable decision ledger

The hosted Supabase project for this app is `reanchor` in `eu-west-1`. Its project ref is `sjranfpyfekjibcgtlnx`.

The server can persist decision receipts and calibration samples in Supabase. Copy `.env.example` to `.env`, fill in the server-only service role key, and start the API with `npm run api`. The service role key must never be exposed through a `VITE_` variable or sent to the browser.

The schema lives in `supabase/migrations/20260924044633_decision_ledger.sql`. Both tables use RLS and are intentionally inaccessible to anonymous and authenticated Data API roles because the public gate writes through the server.

## Architecture

```
/src
  /engine     pure functions: evaluate(snapshot, intent, rules) → policy
  /adapters   ReplayAdapter (fixtures) · LiveAdapter (Bitget + equity)
  /fixtures   weekend JSON scenarios
  /store      Zustand desk store (components never touch adapters directly)
  /components Chart, GatePanel, Evidence, Transport, and related UI
  /views      Desk table, ticker detail, Replay demo, Backtest, Rules
```

Engine rule: `evaluate()` is pure. Switching Live/Replay only swaps the DataSource. The UI and verdict logic stay the same.

## Engine rules

Configurable thresholds drive the gate:

- Missing input, paused feed, anomaly, or reference older than the age limit → **UNANCHORED** → **REFUSE**
- Closed market, adverse side, premium above threshold → **DEFER**
- Adverse and depth too thin for full size → **RESIZE** to the participation cap
- Favorable premium, or regular session and anchored → **EXECUTE**

Direction matters. At the same premium, buy is adverse and sell is favorable.

## Project layout

```
reanchor/
  index.html
  package.json
  LICENSE
  README.md
  scripts/generate-fixtures.mjs
  src/
    engine/
    adapters/
    fixtures/
    store/
    components/
    views/
    App.tsx
    main.tsx
    index.css
```

## License

MIT. See [LICENSE](./LICENSE). Public agent HTTP and MCP, no API key: see [API.md](./API.md).


