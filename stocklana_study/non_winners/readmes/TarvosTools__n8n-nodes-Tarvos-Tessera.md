# Tarvos Tessera for n8n

Use Tessera T-Token product data in n8n and start workflows when new products appear or published fields change.

**Local v0.1.0 build — not yet published or n8n verified.** Tessera API access requirements are determined by the official Tessera developer endpoint configuration. Access is unknown/possibly protected; no credentials UI is configured until the requirements are confirmed. This community integration calls only Tessera's product endpoint and has no third-party runtime dependencies.

| Node                   | Operation or event | Result                                                                  |
| ---------------------- | ------------------ | ----------------------------------------------------------------------- |
| Tarvos Tessera         | T-Token → Get Many | One complete item per live product; Return All or output Limit          |
| Tarvos Tessera         | T-Token → Get      | Exact lookup by live-list selection, ID, symbol, code, or mint          |
| Tarvos Tessera Trigger | T-Token Added      | Newly observed IDs compared with the previous successful nonempty poll  |
| Tarvos Tessera Trigger | T-Token Changed    | Changes to markPrice, markValuation, or holders for one or all products |

The product list is discovered at runtime. There is no bundled token, sector, mint, price, or valuation registry. Unknown response fields survive unchanged. Null is preserved.

Use **Tarvos Tessera → T-Token → Get / Get Many** directly in the final workflow. A generic HTTP Request node is not required: the dedicated node owns transport, response validation, lookup, and errors. HTTP Request was used only for diagnosis.

## Start locally

Requires Node.js 22.22 or newer.

```sh
npm ci
npm run dev -- --custom-user-folder ./.local-n8n
```

The official n8n node tooling starts a local editor with the package loaded. Import an example from `examples/` or connect Manual Trigger → Tarvos Tessera → Get Many. See [API access and diagnostics](docs/API-ACCESS.md) before testing; endpoint access is not guaranteed. After a future authorized npm release, self-hosted users can install `n8n-nodes-tarvos-tessera` from Settings → Community nodes. Cloud installation depends on separate n8n verification.

## Dynamic selection and output

Use **From List** to load Tessera's current catalog, or supply an identifier/expression in By ID, By Symbol, By Code, or By Mint. Matching is exact and case-sensitive; missing or ambiguous matches fail clearly. Every input item resolves its own parameters and retains n8n item pairing.

Get and Get Many both retrieve `GET https://rest-api.tessera.pe/v1/public/token-details`. Get selects one record locally. Get Many's Limit restricts n8n output, not the request size. The API currently has no documented single-product route or pagination in this integration.

Consume raw fields directly, such as `{{$json.mint}}`, `{{$json.markPrice}}`, and `{{$json.holders}}`. Mark values are Tessera-published values; this integration does not define a valuation methodology, executable trading quote, or update cadence.

## Polling behavior

The trigger uses n8n's normal Poll Times control. The first successful nonempty production poll stores a baseline and emits nothing. Subsequent polls detect additions or selected field changes. API errors, invalid responses, and empty arrays preserve the baseline. Configuration changes establish a fresh baseline. There is no removal event.

Manual tests emit labeled `tToken.snapshot` records with `test: true` and leave production state untouched. Changed events include complete `previous` and `current` records plus `changedFields`. Added events and test snapshots contain `token`. All events carry a Tarvos-generated `observedAt` timestamp.

Polling is not real-time and can miss intermediate movements. n8n manages state persistence and workflow retries; delivery is not exactly-once. See the detailed guide before building downstream stateful actions.

## Guides and examples

- [Getting started](docs/GETTING-STARTED.md): install locally, select live products, expressions, polling, and troubleshooting.
- [Crypto beginner guide](docs/CRYPTO-BEGINNER-GUIDE.md): T-Tokens, economic exposure, Solana, mints, and mark fields.
- [Tessera reference](docs/TESSERA-GUIDE.md): every field, operation, event, comparison rule, and limitation.
- [Development](docs/DEVELOPMENT.md): tests, scanner, local editor, CI, and later publication.
- Examples: [discover](examples/discover-t-tokens.json), [Get by expression](examples/get-t-token.json), [monitor changes](examples/monitor-t-token-changes.json), [detect additions](examples/detect-new-t-token.json), and [Stocklana live report](examples/stocklana-product-monitor.json).

For a Stocklana demonstration, select the current OpenAI or Kalshi T-Token from the live list. The standalone demo filters live output by sponsor names and prepares a report. Sponsor names are demo criteria only; runtime node modules remain generic. Check current event requirements before submission.

## Scope and security

T-Tokens are described by Tessera as tokenized loan participation rights, not direct equity in the underlying company. Do not infer shareholder rights from product names. Tessera documents trading through third-party Solana venues; this node reads Tessera data and does not trade, sign, custody assets, verify reserves, or connect to Solana RPC.

Runtime code uses n8n HTTP helpers and n8n-managed polling state. It has no filesystem/environment access, arbitrary URL setting, arbitrary headers, private keys, or external runtime packages. Examples contain no credentials and send no notifications by themselves.

Tarvos Tessera is a community integration, not an official Tessera product. Tarvos is not the issuer of T-Tokens and does not provide custody, brokerage services, or investment advice. Refer to Tessera's current terms for authoritative product terms and eligibility.

## Validation

```sh
npm run typecheck
npm run lint
npm test
npm run scan
npm pack --dry-run
npm run smoke
```

Tests use synthetic fixtures. Smoke testing reads live Tessera data without saving product values. Local scanner success is not n8n verification. Release remains a separate authorized step.

## Official resources

[Tessera](https://www.tessera.pe/) · [Documentation](https://docs.tessera.pe/) · [Terms](https://terms.tessera.pe/) · [Product API](https://rest-api.tessera.pe/v1/public/token-details) · [n8n verification guidelines](https://docs.n8n.io/connect/create-nodes/build-your-node/reference/verification-guidelines)

MIT © TarvosTools
