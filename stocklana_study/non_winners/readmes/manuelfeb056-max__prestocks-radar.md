# PreStocks Radar

**Pre-IPO mispricing terminal for tokenized stocks on Solana** — built for [STOCKLANA](https://hackathons.solana.com/hackathons/stocklana), targeting the **PreStocks — Best Use of PreStocks** bounty ($10,000).

![PreStocks Radar](shots/radar-full.png)

## What it is

PreStocks issues SPL tokens backed 1:1 by SPV exposure to private companies (Anduril, OpenAI, SpaceX, …). Every token has two prices:

- **Mark price** — PreStocks' fair-value mark for the underlying private shares
- **Token price** — what the token actually trades at on-chain

Those two prices diverge — sometimes violently (Neuralink has traded +36% over mark; SpaceX −23% under). PreStocks Radar turns that divergence into a product:

1. **Mispricing board** — all 8 PreStocks tokens ranked by premium/discount to mark, with visual gap bars and VALUE / HEATED / AT PAR signals. Click any row for a diligence card (description, valuations, supply, contract, link).
2. **IPO exit calculator** — pick a token, slide an assumed exit valuation (0.25×–4× mark), get the implied token price and upside/downside vs today. Math: `implied = exit_valuation × (mark_price ÷ mark_valuation)`.

## Data

Live from the PreStocks public API (`https://prestocks.com/api/prestocks`). The app tries a live fetch on load and every 2 minutes; if the browser blocks it (the API doesn't send CORS headers), it falls back to the bundled snapshot and says so honestly.

- `data.json` — latest snapshot (regenerate: `./refresh-data.sh`, then `python3 build.py`)
- `.github/workflows/refresh.yml` — daily snapshot refresh so the board stays alive after the hackathon

## Run it

No build step needed for the demo — open `dist/index.html` (single self-contained file: CSS + JS + data + logos inlined).

To rebuild after a data refresh:

```bash
./refresh-data.sh   # re-snapshot the PreStocks API into data.json
python3 build.py    # regenerate dist/index.html
```

Sources live in `src/` (`template.html`, `styles.css`, `app.js`).

## Why this drives value for PreStocks

- **Discovery** — the ranked board is the fastest way to see which pre-IPO tokens are mispriced right now.
- **Research** — one click gives the full diligence card: what the company does, both valuations, supply, contract.
- **Analysis** — the exit calculator answers the question every pre-IPO buyer asks: "what is this worth if they exit at $X?"

## Notes

- Token logos are the official PreStocks assets, used unaltered.
- Not financial advice. Premiums/discounts reflect market pricing vs PreStocks' mark, not a recommendation.
