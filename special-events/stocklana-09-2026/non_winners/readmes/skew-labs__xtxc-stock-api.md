# Skew Stock API

[![CI](https://github.com/skew-labs/skew-stock-api/actions/workflows/ci.yml/badge.svg)](https://github.com/skew-labs/skew-stock-api/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)

**One stock intent. Multiple eligible issuer products and Solana liquidity paths.**

Skew accepts an economic-stock intent, evaluates admitted tokenized products and
routes, and returns a bounded quote with issuer, policy, route and minimum-output
details. This repository contains the public TypeScript client, OpenAPI contract,
integration examples and trust boundary for that interface.

[Open Skew](https://skew.deals/exchange) ·
[Integration guide](docs/integration.md) ·
[OpenAPI](openapi/stock-api.openapi.yaml) ·
[Architecture](docs/architecture.md) ·
[Legal and issuer terms](docs/legal.md)

## Current surface

| Capability | Public SDK | Current status |
| --- | --- | --- |
| Service status | Yes | Live |
| USDC/SOL → stock intent quote | Yes | Live |
| Exact issuer product → USDC/SOL quote | Yes | Live |
| Transaction preparation | No | Authenticated product flow only |
| Signing and submission | No | Not exposed by this SDK |

The service currently reports its own runtime mode. Treat `PREPARE_ONLY` as a
hard boundary: a quote is not a transaction, fill or ownership receipt.

## Quick start

Requires Node.js 20 or newer.

```bash
git clone https://github.com/skew-labs/skew-stock-api.git
cd skew-stock-api
npm ci
npm test
npm run example:quote
```

When the package is installed from a release or workspace, the typed client is:

```ts
import { StockApiClient, exposureQ32ToDecimal } from "@skew/stock-api";

const skew = new StockApiClient();
const quote = await skew.quote({
  instrument: "NVDA",
  side: "BUY",
  notional: "25",
  notionalAsset: "USDC",
  maxSlippageBps: 20,
});

console.log(quote.quoteId);
console.log(exposureQ32ToDecimal(quote.exposure.minimumQ32));
```

The npm package name is reserved by the source manifest but is not represented
as published until a separate release is created. Clone the repository for the
current developer preview.

## Direct HTTP

```bash
curl -sS https://skew.deals/api/v1/stocklana/status

curl -sS https://skew.deals/api/v1/stocklana/quote \
  -H 'content-type: application/json' \
  --data '{
    "instrument":"QQQ",
    "side":"BUY",
    "notional":"10",
    "notionalAsset":"USDC",
    "maxSlippageBps":20
  }'
```

The hosted interface is intended for server-side use. No API token, wallet key
or transaction signer belongs in browser code or in this repository.

## Why the response is stock-aware

A ticker is not assumed to equal one mint. The quote can split one economic
intent across admitted issuer products while preserving each product's mint,
issuer, rights-document hash, policy hash, raw token amount and normalized Q32
exposure. Route legs remain explicit so integrators do not have to infer how an
estimated output was assembled.

See [Architecture](docs/architecture.md) for the request flow and
[Legal and issuer terms](docs/legal.md) for the distinction between tokenized
products and direct share ownership.

## Repository map

- `src/` — zero-runtime-dependency TypeScript client and exact integer helpers
- `openapi/` — public status and quote contract
- `examples/` — non-signing integration example
- `docs/` — architecture, integration and legal boundaries
- `test/` — deterministic client tests with no live orders or funds

## Security

Do not open public issues for vulnerabilities. Use GitHub's private security
advisory flow as described in [SECURITY.md](SECURITY.md).

## License

The public client and documentation in this repository are available under the
[MIT License](LICENSE). Skew's production router, signer, deployment and policy
administration systems are not included.
