# Equora — Solana Wallet Connectivity & SIWS Authentication Architecture

Equora is an institutional tokenized equity lending protocol built on Solana. This document outlines the real Solana wallet integration, Sign-In-With-Solana (SIWS) authentication system, cryptographic verification, and operational procedures.

---

## 1. Installed Solana Packages & Cryptographic Tooling

The application utilizes official Solana ecosystem tooling and cryptographic standards:

* `@solana/web3.js` (`^1.95.8`): Core Solana RPC client, transaction builder, public key parsing, and cluster interaction.
* `@solana/wallet-adapter-base` (`^0.9.23`): Standard wallet adapter interfaces, connection states, and error types.
* `@solana/wallet-adapter-react` (`^0.15.35`): React hooks (`useWallet`, `useConnection`) and context providers.
* `@solana/wallet-adapter-react-ui` (`^0.9.35`): Official UI modal and `WalletMultiButton` components.
* `@solana/wallet-adapter-wallets` (`^0.19.32`): Modular wallet adapters (`PhantomWalletAdapter`, `SolflareWalletAdapter`).
* `tweetnacl` (`^1.0.3`): Pure-JavaScript ed25519 cryptographic signing and signature verification.
* `bs58` (`^6.0.0`): Canonical Base58 encoding and decoding for Solana public keys and signatures.

---

## 2. Centralized Solana Configuration

Solana network and RPC routing is centralized in [`services/solana/solana.config.ts`](file:///c:/all/my/projects/Equora/services/solana/solana.config.ts):

* **Initial Network:** Solana Devnet (`devnet`).
* **Browser RPC Routing:** In client runtimes, RPC requests route through the internal Next.js proxy [`/api/rpc`](file:///c:/all/my/projects/Equora/app/api/rpc/route.ts) to eliminate CORS blocks and browser 403 Forbidden restrictions from public nodes.
* **Server RPC Routing:** Uses `NEXT_PUBLIC_SOLANA_RPC_URL` or `SOLANA_RPC_URL`, falling back to `clusterApiUrl("devnet")`.

### Switching from Devnet to Mainnet

Switching networks requires zero code changes:
1. In your environment (`.env.local` or production deployment variables), set:
   ```env
   SOLANA_NETWORK=mainnet-beta
   NEXT_PUBLIC_SOLANA_NETWORK=mainnet-beta
   NEXT_PUBLIC_SOLANA_RPC_URL=https://your-mainnet-rpc.com
   ```
2. Restart the application. All RPC queries, chain IDs (`solana:mainnet`), and genesis hash validations immediately switch to Mainnet.

---

## 3. Wallet Provider Architecture

The wallet provider hierarchy is encapsulated in [`components/providers/solana-provider.tsx`](file:///c:/all/my/projects/Equora/components/providers/solana-provider.tsx) and mounted in [`app/layout.tsx`](file:///c:/all/my/projects/Equora/app/layout.tsx):

```
RootLayout (app/layout.tsx)
  └── SolanaProvider (components/providers/solana-provider.tsx)
        └── ConnectionProvider (endpoint: solanaConfig.rpcUrl)
              └── WalletProvider (wallets, autoConnect: true)
                    └── WalletModalProvider (@solana/wallet-adapter-react-ui)
                          └── AuthProvider (hooks/use-auth.tsx)
                                └── Application Components
```

### Adding Future Wallets

* **Solflare:** Already modularly pre-configured via `SolflareWalletAdapter` in `solana-provider.tsx`.
* **Backpack:** Modern browser extension wallets implement the official **Solana Wallet Standard**. Backpack is dynamically discovered by `@solana/wallet-adapter-react` without extra code. If an explicit legacy adapter is desired, install `@backpack-app/wallet-adapter` and append `new BackpackWalletAdapter()` to the `wallets` array in `solana-provider.tsx`.

---

## 4. Separation of Wallet Connection vs. Authentication

Equora maintains a strict security boundary:
* **Wallet Connection (`connected === true`):** The browser has established a connection to a Solana wallet extension. The wallet address and native SOL balance are visible, but the user is **NOT** authenticated.
* **Application Authentication (`isAuthenticated === true`):** The user has cryptographically signed a server-generated SIWS challenge message, verified by the backend, yielding a secure session.

---

## 5. Sign-In-With-Solana (SIWS) Flow

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Wallet as Solana Wallet (Phantom)
    participant UI as Equora Frontend
    participant Server as Next.js API Routes
    participant AuthStore as Server Auth Store

    User->>UI: Connects Wallet
    UI->>Wallet: Wallet Adapter Connect
    Wallet-->>UI: Connected (Public Key)
    User->>UI: Clicks "Sign In (SIWS)"
    UI->>Server: POST /api/auth/challenge { walletAddress }
    Server->>Server: Generate 128-bit CSPRNG Nonce
    Server->>AuthStore: Save Challenge (Nonce, Wallet, Message, ExpiresAt)
    Server-->>UI: Return { nonce, message, expiresAt }
    UI->>Wallet: signMessage(encodedMessage)
    Wallet-->>User: Prompts signing request
    User->>Wallet: Approves signature
    Wallet-->>UI: ed25519 signature bytes
    UI->>Server: POST /api/auth/verify { message, signature, publicKey }
    Server->>AuthStore: Retrieve & validate challenge (not used, not expired)
    Server->>Server: Verify message matches expected challenge
    Server->>Server: Cryptographically verify ed25519 signature (tweetnacl)
    Server->>AuthStore: Consume nonce (usedAt timestamp)
    Server->>AuthStore: Resolve / create UserAccountRecord
    Server->>Server: Generate HMAC-SHA256 session token
    Server-->>UI: Set-Cookie: equora_session (HttpOnly, SameSite=lax)
    UI->>Server: GET /api/auth/me (cookie attached)
    Server-->>UI: 200 OK { authenticated: true, role, walletAddress }
```

---

## 6. Server-Side Nonce Lifecycle & Security Controls

* **Cryptographic Randomness:** Nonces are generated server-side using `crypto.randomBytes(16).toString("hex")` (128 bits of entropy).
* **Single-Use Enforcement:** When a challenge is verified, `authStore.consumeChallenge(nonce)` marks `usedAt = Date.now()`. Any subsequent submission with the same nonce is rejected as a replay attack.
* **Expiration TTL:** Challenges expire in 5 minutes (`now + 5 * 60 * 1000`). Expired nonces cannot establish sessions.
* **Anti-Tampering:** The backend saves the exact generated challenge message and validates `req.message === challenge.message`. Any altered character invalidates the attempt.
* **Database Representation:** Persistent nonces are modeled in [`prisma/schema.prisma`](file:///c:/all/my/projects/Equora/prisma/schema.prisma) under `SolanaAuthNonce`.

---

## 7. Wallet Switching & Disconnect Safeguards

To prevent identity spoofing and unauthorized permission inheritance:
1. **Wallet Switching:** The `useAuth` hook monitors `publicKey`. If a user switches from Wallet A to Wallet B in their wallet extension, the active session is invalidated immediately, `/api/auth/logout` is called, and the user is prompted to sign in fresh with Wallet B.
2. **Wallet Disconnect:** When the wallet disconnects, client session state is cleared, and `/api/auth/logout` revokes the server session cookie.

---

## 8. Server-Side Authentication Helper (`lib/auth.ts`)

Server Components, Route Handlers, and Server Actions verify identity without client trust:

```ts
import { getCurrentSession, requireAuth, requireRole } from "@/lib/auth";

// Retrieve authenticated user from HttpOnly cookie
const session = await getCurrentSession();

// Require authentication or throw 401
const authenticatedSession = await requireAuth();

// Require specific RBAC role or throw 403
const adminSession = await requireRole(["ADMIN", "SUPER_ADMIN"]);
```

---

## 9. Environment Variables Reference

| Variable | Client/Server | Default | Description |
| :--- | :--- | :--- | :--- |
| `SOLANA_NETWORK` | Server | `devnet` | Primary Solana cluster (`devnet` or `mainnet-beta`) |
| `NEXT_PUBLIC_SOLANA_NETWORK` | Both | `devnet` | Client cluster identifier |
| `NEXT_PUBLIC_SOLANA_RPC_URL` | Both | `(empty)` | Dedicated RPC (uses official Devnet RPC if empty) |
| `NEXT_PUBLIC_RPC_URL` | Both | `https://api.devnet.solana.com` | Upstream fallback RPC endpoint |
| `NEXT_PUBLIC_APP_DOMAIN` | Both | `localhost:3000` | Application domain bound to SIWS message |
| `AUTH_SECRET` | Server Only | `(dev secret)` | 32+ char secret for HMAC-SHA256 session tokens |
| `DATABASE_URL` | Server Only | `(optional)` | PostgreSQL connection for persistent user index |

---

## 10. Verification & Test Suite

Run the automated test suite:

```bash
# Test cryptographic ed25519 verification, replay prevention, and attack rejection
node scratch/test-solana-auth.mjs

# Test live HTTP endpoints (/api/auth/challenge, /api/auth/verify, /api/auth/me, /api/auth/logout)
node scratch/test-http-siws.mjs

# Run full TypeScript compiler verification
npm run typecheck
```
