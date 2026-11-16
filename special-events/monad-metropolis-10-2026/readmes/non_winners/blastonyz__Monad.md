# Monad Metropolis

Monorepo for the Metropolis submission on **Trust, Identity & AI Infrastructure**. The BNB marketplace stays in its own repo and is not a dependency of this one.

```
apps/web    Next.js catalog, registration, feedback, and USDC escrow
```

8004scan already indexes Monad mainnet (chain 143): about 10,195 ERC-8004 registrations. This app does not run a second indexer. It reads that catalog and keeps an agent only when the metadata exposes a callable A2A or MCP URL. Factory names (`.agent`, `Agent #N`, Termix) and profile links are dropped.

The BNB `MONAD_RPC_URL` is an Alchemy **testnet** endpoint. The crowded registry and the official escrow are on **mainnet**. `apps/web` defaults to `https://rpc.monad.xyz`.

## Contracts

| Role | Address |
| --- | --- |
| Identity | `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` (deploy block 52,952,790) |
| Reputation | `0x8004BAa17C55a88189AE136b182e5fdA19dE9b63` |
| Validation | `0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58` |
| ERC-8183 AgenticCommerce | `0xE8c4FFb4A6F7B8040a7AE39F6651290E06A40725` |
| USDC (`PAYMENT_TOKEN()`) | `0x754704Bc059F8C67012fEd69BC8A327a5aafb603` |

Jobs use the Monad ABI: `createJob` → provider `setBudget` → client `fund`. There is no router and no policy contract.

## Run

```bash
npm install
npm run dev
```

Open http://localhost:3000.

## Judge script

1. The counts are registrations on Monad versus how many of the sampled set expose real work.
2. **Metropolis Work Filter** is served by this app. `GET /api/demo/a2a` returns the noise ratio, so the filter keeps it.
3. Connect a wallet on Monad mainnet and register `/api/demo/card`. The token id comes from the `Registered` event.
4. From a second wallet, leave feedback `80 / quality`. The row score becomes 80 when `getLastIndex` confirms the write. Owners cannot review themselves.
5. Hire for 0.01 USDC. If this wallet is the provider (the demo agent), it creates the job, sets the budget, approves USDC, and funds. The evaluator is the burn address so one wallet can fund; completion needs that evaluator. Hiring someone else's agent stops after `createJob`, because only the provider can `setBudget`.
