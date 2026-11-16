# SwiftPay

**Pay anyone with a link—fast, simple, and on Monad.**

SwiftPay is a consumer payments demo for the Monad Metropolis hackathon (track: Consumer Products & Payments).
You create a payment request for an exact AUSD amount, share the link or QR code, and the other person pays it
on Monad testnet. Both sides get a receipt with a Monad explorer transaction link.

> **Status: hackathon demo.** Runs on Monad testnet with a mock AUSD token that has no value. The contracts are
> unaudited and have not been deployed by this repository. Nothing here is production-ready.

## How it works

1. **Create** — the requester's wallet signs `createPaymentRequest` on the `PaymentRequestFactory` contract
   (recipient, AUSD amount, expiry). No funds move.
2. **Share** — the app shows a link (`/pay/<id>`) and a QR code.
3. **Pay** — the payer approves the exact amount and calls `pay`. AUSD moves straight from payer to recipient;
   the contract never holds funds. A request can be paid once, and not after it expires.
4. **Receipt** — `/receipt/<id>` shows amount, parties, time and the explorer link.

The creator can cancel a request any time before it is paid.

## Repository layout

```
contracts/   Foundry project — PaymentRequestFactory, MockAUSD, tests, deploy script
backend/     Express + TypeScript API — request metadata, receipts, read-only chain checks
web-app/     Next.js App Router UI — wagmi, viem, RainbowKit, Tailwind
docs/        Architecture, API reference, deployment guide
```

More detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) · [docs/API.md](docs/API.md) ·
[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## Prerequisites

- Node.js 20+ and npm 10+ (the repo uses npm workspaces with a single root `package-lock.json`)
- [Foundry](https://getfoundry.sh) (`forge`, `cast`)
- A browser wallet (for example MetaMask) with a little testnet MON for gas

## Quick start

```bash
git submodule update --init --recursive   # forge-std and OpenZeppelin
npm install
```

### 1. Contracts

```bash
cd contracts
forge build
forge test -vv
```

Deploying is a manual step you do with your own wallet — see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

### 2. Backend

```bash
cp backend/.env.example backend/.env
# set API_KEYS to a long random value:  openssl rand -hex 32
npm run dev:backend        # http://localhost:4000
```

### 3. Web app

```bash
cp web-app/.env.example web-app/.env.local
# set BACKEND_API_KEY to the same value as the backend's API_KEYS
# set NEXT_PUBLIC_PAYMENT_REQUEST_FACTORY_ADDRESS and NEXT_PUBLIC_AUSD_ADDRESS after deploying
npm run dev:web            # http://localhost:3000
```

Without contract addresses the app still runs, but on-chain actions are disabled and a setup notice is shown.

## Scripts

| Command | What it does |
| --- | --- |
| `npm test` | Backend and web-app unit tests (Vitest) |
| `npm run typecheck` | TypeScript checks for backend and web app |
| `npm run lint` | ESLint for the web app |
| `npm run build` | Compile the backend and build the web app |
| `cd contracts && forge test -vv` | Contract tests |

## Monad integration

| Setting | Value |
| --- | --- |
| Network | Monad testnet |
| Chain ID | `10143` |
| RPC (default) | `https://testnet-rpc.monad.xyz` |
| Explorer (default) | `https://testnet.monadexplorer.com` |
| Token | `MockAUSD` — 6 decimals, open faucet `mint` capped at 10,000 per call |

RPC URL, chain ID, explorer URL, contract addresses and the backend URL all come from environment variables.
See the `.env.example` file in each package.

## Security notes and known limits

- **No keys in the repo.** The app never holds a private key. Every transaction is signed in the user's own wallet.
  The backend only *reads* from the chain. The deploy script takes its signer from an encrypted Foundry keystore
  or hardware wallet on the command line.
- **The chain is the source of truth.** The pay page shows the amount and recipient read from the contract, and
  the backend (when `PAYMENT_REQUEST_FACTORY_ADDRESS` is set) checks every write against on-chain state before
  storing it. If that variable is unset, records are stored as `verified: false`.
- **In-memory storage.** The backend forgets everything on restart. Links created before a restart stop
  resolving, although the on-chain requests still exist.
- **API key scope.** Write endpoints need an API key. The web app keeps that key on the server and proxies
  browser writes through its own `/api` routes with a same-origin check, so the key is not shipped to the
  browser. The proxy itself is open to anyone who can reach the web app; rate limiting and chain verification
  are the controls there.
- **Metadata is public.** A request's title and note are readable by anyone who has the link.
- **Not audited.** The contracts have tests but no professional review. Do not use them with assets of value.
- **Mock token.** `MockAUSD` is not AUSD. Anyone can mint it.

## License

[MIT](LICENSE)
