# ShareLens

A local, read-only analytics prototype for the Stocklana hackathon. It makes the distinction between raw Solana xStocks units and multiplier-adjusted display units inspectable, using live public xStocks API data. Original app implementation; no dependencies, accounts, keys, paid services, or wallet required.

## Run

Requires Node 22 or later. No installation step.

```powershell
cd stocklana-sharelens
node --test
node server.mjs
```

Open http://127.0.0.1:4318. The server binds to loopback only. `PORT` can override 4318. `node capture-evidence.mjs` captures a fresh AAPLx snapshot into `evidence/aaplx-live.json`.

## Demo (about 90 seconds)

1. Open AAPLx. The public source supplies its Solana mint, current multiplier, and recent multiplier history.
2. Inspect the hypothetical 100 raw tokens. A multiplier above 1 produces a larger display number, with its exact decimal difference shown separately.
3. Switch input to integer base units. Set 100000000 and 8 sample decimals to demonstrate the decimal normalization step. The decimals are explicitly user-supplied, not fetched or verified.
4. Read the timestamp/source trail and dividend history. Export an inspection JSON including the inputs, calculation, source URLs, and receipt timestamps.

## Calculation and provenance

`normalized raw tokens = integer base units / 10^mint decimals`

`modeled display = normalized raw tokens × API currentMultiplier`

Numbers remain decimal strings from HTTP JSON through BigInt arithmetic and export. There is no JavaScript floating-point multiplication in the model. The decimal model is exact relative to the received text. This does **not** make it a byte-for-byte reproduction of Solana's f64 Scaled UI conversion: the official token implementation uses floating point and may round/truncate differently. No transaction amount conversion is offered.

Current response fields include `currentMultiplier`, `newMultiplier`, and numeric `activationDateTime`. The checked live AAPLx response had both pending fields set to zero. This prototype fails closed if either pending field is nonzero; it does not guess timestamp units or schedule semantics. Supporting activation boundaries correctly requires independent mint state and official conversion verification.

The source provides no multiplier observation timestamp or Solana slot. Receipt time and HTTP Date are displayed separately; neither proves on-chain freshness. Cached responses retain their original receipt time, are reused for at most 60 seconds, and are visibly marked stale after 120 seconds. Failed requests show an explicit unavailable state, never fabricated or silent fallback data. The evidence JSON is a dated capture, not a live feed.

## Scope and limitations

- Four allowlisted assets: AAPLx, SPYx, NVDAx, TSLAx. All queries use `network=Solana` (case sensitive). No arbitrary URL proxy.
- Three public GET requests per snapshot; 12-second timeout, 256 KiB per response, redirects rejected, one in-flight request per symbol, 60-second cache. History is bounded to the first 10 records and pagination presence is shown.
- Mint addresses come from issuer metadata, not independent on-chain verification. Mint decimals are user-provided only. Wrapped assets are outside scope.
- No prices or monetary valuations: a direct public price request timed out during qualification, and the useful unit-inspection flow does not depend on it.
- No signing, wallet connection, holdings lookup, transactions, issuance, redemption, trade recommendations, accounts, or external writes. Export is a local file.
- xStocks instruments are unavailable to US persons. Reading these public metadata endpoints is not an offer or instrument-access path; the app supplies no region-control workaround.
- Runs locally; submitted to [Stocklana](https://hackathons.solana.com/hackathons/stocklana/projects/27728841-c486-4655-a00a-42fa4f3ffb44) on September 12, 2026. No hosted deployment. Hackathon prize/eligibility/novelty decisions remain the organizer's; this code does not establish prize likelihood.

## Official sources checked 2026-09-12

- [xStocks developer guide](https://docs.xstocks.fi/developers): public metadata and multipliers are unauthenticated; Solana uses Scaled UI.
- [API quickstart](https://docs.xstocks.fi/developers/quickstart): public API access pattern. The old backed.fi host is shown there; current API reference uses api.xstocks.fi.
- [Multiplier guide](https://docs.xstocks.fi/developers/multipliers): raw versus scaled display, corporate-event history and pending changes.
- [Asset API](https://docs.xstocks.fi/apis/openapi/assets), [current multiplier schema](https://docs.xstocks.fi/apis/openapi/assets/get_public_assets_multiplier_by_symbol), [history schema](https://docs.xstocks.fi/apis/openapi/assets/get_public_assets_multiplier_history_by_symbol).
- [Solana Scaled UI extension](https://solana.com/docs/tokens/extensions/scaled-ui-amount): floating-point conversions, effective timestamp behavior and unchanged raw amounts.
- [Stocklana event](https://hackathons.solana.com/hackathons/stocklana): target event; final eligibility and submission requirements must be checked before submitting.

## Validation

`node --test` covers exact precision beyond IEEE-754, tiny and maximum u64 base units, invalid decimals, dividend/reverse-split differences, malformed inputs, exact JSON number preservation, fail-closed pending activation, upstream response bounds, metadata mismatch, GET-only routes and cache deduplication. Live evidence comes from the real public source with receipt timestamps and source URLs. No fixture is silently substituted into the UI.
