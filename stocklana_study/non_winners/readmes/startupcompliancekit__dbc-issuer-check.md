# DBC Issuer Check

A read-only launch handoff checker for Meteora Dynamic Bonding Curve pools. Compare an issuer's intended settings with decoded on-chain accounts, inspect quote-side graduation progress, and export a reviewable report.

Built for [Stocklana's funded Meteora DBC track](https://hackathons.solana.com/hackathons/stocklana), which explicitly requests tools to help tokenized-stock issuers configure and monitor DBC pools. This is an original, AI-assisted competition entry. No prize, paid assignment, token issuance, or issuer customer is claimed.

## Try it

[Open the hosted demo](https://dbc-issuer-check.surge.sh) · [Source](https://github.com/startupcompliancekit/dbc-issuer-check)

Requires Node.js 22.12 or newer.

```sh
npm ci
npm run dev
```

Open the local Vite URL. Use **Wrong quote token** to see why token symbols are insufficient, **After migration** to see why withdrawn DBC reserves must not look like a fresh zero-percent launch, or **Mainnet capture** to inspect a recorded real pool.

The default equity-launch example is synthetic. The mainnet example demonstrates real account decoding for an existing DBC pool; it is **not claimed to represent stock-backed tokens**. Its comparison manifest is explicitly a draft generated from observed settings, and therefore remains in review even when the settings match.

## Capture and check your pool

```sh
npm run dbc -- capture --pool YOUR_DBC_POOL_ADDRESS --out snapshot.json
npm run dbc -- baseline --snapshot snapshot.json --out manifest.json
# Review the draft against the issuer's independently agreed launch requirements.
# Change approval to "issuer-reviewed" only after that review.
npm run dbc -- check --manifest manifest.json --snapshot snapshot.json --out report.json
```

Use `SOLANA_RPC_URL` or `--rpc` for your own RPC provider. The default is the public Solana mainnet endpoint. Provider rate limits and availability apply. No wallet or private key is needed by the tool.

Import `manifest.json` and `snapshot.json` in the browser to view the same checks. Imported timestamps are preserved. The browser does not continuously poll an RPC: recapture and import when you need a new observation. Files stay in the browser; the static app has no upload backend.

`check` exits **0** for matching settings, **2** for a mismatch, **3** for review items such as a draft, synthetic evidence or stale capture, and **1** for input/RPC errors. Automated callers should distinguish these cases.

## What the report checks

- Network, exact base/quote mint addresses, mint decimals and the pinned configuration address.
- Graduation threshold using exact atomic quantities, without JavaScript floating-point conversion.
- Migration destination, initial base-fee cap, dynamic-fee policy, permanent LP lock share and migration fee.
- Curve boundary ordering, positive active liquidity and graduation within the configured curve.
- Draft versus issuer-reviewed policy, evidence source and capture age.
- Active bonding, threshold reached, intermediate migration and completed migration. Intermediate/completed migration suppresses misleading zero-percent progress and stale DBC spot prices.

The curve plot shows prices at configured segment boundaries. Its horizontal axis is **segments**, not volume or time. It is not a swap simulator or a price forecast. Initial base fees exclude dynamic fees; the tool does not calculate an executable trade quote.

## Evidence and trust boundaries

The CLI uses Meteora's published SDK/IDL to decode both standard and transfer-hook pool/config variants. It checks DBC program ownership, validates SPL/Token-2022 mint layouts, resolves account pointers, then reads the pool, config and both mints in one final RPC context. `minContextSlot` prevents that batch from preceding the pointer-resolution reads. Network identification uses the RPC's genesis hash, not its URL.

The included mainnet capture is from **slot 449515889**, pool `FqPsp2GsxysBZZ9fXpxrYe6kLCBWapfXbqxqv5vjRnq6`. Four read-only RPC responses are retained in `evidence/mainnet-rpc.json` and replayed in the offline integration tests. The capture timestamp is in `public/examples/mainnet-snapshot.json`.

An RPC response or imported JSON file is not an independently authenticated chain proof. Manifest approval is a declaration supplied by the issuer/operator, not a signature verification. Token labels and optional issuer reference URLs do not establish legal rights, stock backing or redeemability. The tool does not inspect transfer-hook behavior, token extension semantics or the destination AMM after migration.

## Validation

```sh
npm test
npm run build
npx playwright install chromium  # once, for browser checks
npm run dev -- --port 4185        # keep this running in another terminal
npm run test:browser
```

The test suite covers exact quantities above `Number.MAX_SAFE_INTEGER`, sub-atomic input rejection, mismatched token identities, decimal scaling, lifecycle transitions, fee/lock policy, stale evidence, malformed curves and replay of real SDK account decoding. Browser checks exercise scenario changes, policy editing, JSON export/import, recorded mainnet data and a 390px mobile viewport. Evidence is under `evidence/`.

To capture another public mainnet example with raw RPC evidence:

```sh
npx tsx scripts/record-mainnet.ts YOUR_DBC_POOL_ADDRESS
```

This overwrites the bundled example/trace intentionally. Regenerate its draft manifest and review changed test evidence before publishing it.

## Sources and licensing

- [Meteora DBC SDK](https://github.com/MeteoraAg/dynamic-bonding-curve-sdk), pinned to `1.5.12`; dependency code is MIT licensed.
- [Meteora account layouts and constants](https://github.com/MeteoraAg/docs/blob/main/developer-guides/dbc/program/accounts.mdx).
- [Solana network identifiers](https://namespaces.chainagnostic.org/solana/caip2).

Original application code is MIT licensed. The on-chain Meteora programs have their own licenses. No on-chain program code is redistributed here. Development and written materials were AI-assisted.
