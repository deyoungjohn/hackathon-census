<div align="center">
  <img src="public/logo.png" alt="tap" height="72" />
  <h1>tap — money that moves at the speed of the moment</h1>
  <p><em>A live target on a screen. Watch people tap in from their own phones, then claim the pot the instant it fills.</em></p>
</div>

---

A street performer finishes a set. A phone propped against the case shows
a number climbing — $6, $14, $23 — as the crowd taps in from their own
phones, nobody breaking stride to dig out cash. At $40 the number flips,
the screen lights up, and the performer claims it on the spot, before the
crowd has even finished dispersing. Nobody opened a wallet app. Nobody
waited for "processing." The money moved the instant they claimed it —
because on this chain, *instant* isn't a marketing word, it's the actual
settlement time.

That moment — public, shared, over before anyone thinks to check a
balance — is the entire premise. Everything below is the mechanism behind
it.

---

Built for **Monad Metropolis 2026 — Track 02, Consumer Products & Payments.**

> **Live app:** [tap-monad.vercel.app](https://tap-monad.vercel.app)

## The core idea

Every payment app treats "confirmed" as a private, individual event — you
send, you wait, you see a checkmark, alone. **Live Tap** is what the
busker above was actually running: the same confirmation, made shared and
public instead. Put a target on a screen — a bar tab, a group gift, a
street performer's case — and watch it fill live, on that screen, in
front of everyone who's watching, as people tap in from their phones.
That only works as a product on a chain fast enough that
"everyone taps in, then it settles" still reads as *instant* rather than a
spinner — which is the actual reason this is built on Monad and not framed
as "a payments app that happens to use it."

Two ways to put a target up, both landing on the same live counter:

- **Target amount** (the default) — no fixed price, no headcount. Anyone
  taps in whatever they want; it's ready to claim the moment the total
  crosses the target.
- **Fixed price per person** — everyone pays an identical share; it's
  ready to claim the moment every seat is filled.

Underneath the live moment is the same claim discipline every transfer in
this app uses: a link is an *invitation*, never a bearer secret. See
[**What this is**](#what-this-is) below for what that actually guarantees.

## What this is

Every link-payment product today — Peanut, and the wallets modeled after
it — moves value from one sender to one recipient, and the link itself is
a bearer secret: whoever holds the URL can claim it. That's a reasonable
trade-off for a single transfer between two people. It stops being
reasonable the moment a link needs to represent something more than one
relationship — a group gift, a shared bill, a live moment with an
unpredictable number of participants, a payout that should only ever
reach the person it was actually meant for.

`tap-monad` is three things, not one:

1. **A claim delivered to the person it's for, not shared as a bearer
   link.** The shareable link is an invitation — safe to forward anywhere,
   because it isn't what authorizes a claim. The actual secret is sent by
   the app directly to an email the sender names, and once a claim
   begins, a two-step commit-reveal stops anyone who intercepts that
   secret from redirecting it to a different address after the fact.
   Neither half is identity verification in the cryptographic sense — see
   [`docs/decisions/001-secret-delivery.md`](docs/decisions/001-secret-delivery.md)
   for exactly what this does and doesn't guarantee.
2. **A settlement that can wait for more than one party.** A link can
   represent a group's worth of commitments — atomically, in one act,
   because Monad's finality is fast enough that "everyone taps in, then
   it settles" still feels instant.
3. **A moment, not just a payment.** Live Tap turns that group settlement
   into something public and immediate — a target on a screen, filling
   live, ready to claim the instant it's hit. See [The core idea](#the-core-idea) above.

Neither of these is a UI feature bolted onto a transfer. They're what a
link-based payment becomes once you stop treating "one sender, one
recipient, one bearer link" as the only shape it can take.

## Why tap, not another wallet

Most payment products this category gets compared to made one structural
choice early on that everything else follows from — worth being specific
about which choice, because "we're faster and nicer" isn't a real answer.

**Peanut, and the wallets modeled after it, made the link itself the
secret.** Whoever holds the URL can claim it. tap's default claim path
doesn't do that — the link is a safe-to-forward *pointer*, the actual
secret goes to an email the sender names, and a two-step commit-reveal
stops it being redirected mid-flight. Peanut's "pay from a wallet or
exchange" flow is real and worth learning from; tap's `/pay/[address]`
External wallet tab does the same thing, scoped to one chain instead of
Peanut's bridge-and-custody infrastructure.

**Cash App and Venmo made "business" a separate product.** tap's
Merchant persona is a layout choice on the *same* account: same passkey,
same address, same balance, flip it in Profile and flip it back.

**Alipay and WeChat Pay got physical-checkout UX right nearly a decade
before crypto did.** tap's Scan to Pay (`/scan`) copies that shape
deliberately — merchant-presented and customer-presented QR, plus phone-
to-phone NFC. The difference: Alipay and WeChat are custodial — the
platform can move your money without your involvement. tap can't. Every
payment is signed by the payer's own passkey on the payer's own device;
Charge mode speeds up *starting* a request, it never pulls funds.

**None of this works without Monad specifically.** Every one of those
apps hides a spinner during confirmation because the chains under them
are slow enough to need one. tap's relay path
([`lib/relayer.ts`](lib/relayer.ts), EIP-3009 authorizations,
[`004-erc3009.md`](docs/decisions/004-erc3009.md)) settles in about a
second because Monad's finality lets it. A commit-reveal claim, a group
pot waiting on N contributors, a Live Tap counter climbing toward a
target on a screen someone is actually watching — all of these are
specifically *more* pleasant on a chain this fast, and specifically not
worth building on one that isn't.

What tap isn't, said plainly rather than left implicit: not a bridge
(single chain, on purpose, for now), not a card network (no offline auth,
no chargebacks), not custodial anywhere (no silent merchant-initiated
charges, ever).

## Product surface

### Closer by tap — iMessage coordination

Closer turns a group-chat request such as “collect $40 each from 6 people” into
a prefilled Live Tap review. Photon delivers the conversation to tap; the agent
prepares terms, but the organizer still reviews and approves the pot with their
passkey. Setup and the security boundary are documented in
[`docs/CLOSER.md`](docs/CLOSER.md).

| Surface | Route | Description |
|---|---|---|
| Home | `/app` | Balance, quick actions, a promo carousel, recent activity. |
| Live Tap — create | `/app/tap/new` | The default type: target amount + time window, any pledge from anyone. |
| Live Tap — create (fixed) | `/app/tap/new/fixed` | The secondary type: fixed price per person, fixed headcount. |
| Live Tap — present | `/app/tap/[linkId]/present` | The big-screen live counter — meant to be projected or held up. Works for either Live Tap type. |
| Live Tap — join | `/app/tap/[linkId]/join` | Tap in any amount toward a target pot. |
| Live Tap — claim | `/app/tap/[linkId]/claim` | Claim a resolved target pot (creator only, via the secret kept on their device). |
| Send | `/app/send` | By email (identity-bound claim), by link, or straight to an address. |
| Claim | `/app/claim/[linkId]` | Recipient flow for a `/send` claim — pointer/ready/not-found states. |
| Group — create | `/app/group/new` | Fixed-price group pot, sent to a named recipient. |
| Group — contribute / claim | `/app/group/[linkId]`, `/app/group/[linkId]/claim` | Chip in a fixed share; claim once every share has arrived. |
| Receive / Checkout | `/app/receive` | QR or link to request a specific amount; a merchant checkout surface. |
| Pay | `/app/pay/[address]` | Pay a known address directly — tap balance, an external wallet, or (soon) bank. |
| createTap | `/app/tap/new?recipient=…&target=…&minutes=…&title=…&redirect_url=…` | Embeddable: any site can link into a prefilled Live Tap. The opener reviews every term; generator and contract on `/developers`. |
| Add Cash | `/app/add-cash` | Amount entry, a payment-method sheet (Apple Pay / Google Pay / Card), and a review step. Simulated for now — see [Add Cash](#add-cash-and-the-on-off-ramp-story) below. |
| Scan | `/app/scan` | Camera QR + Web NFC, resolving into Pay or Charge. |
| History | `/app/history` | Full activity feed, backed by a real indexer. |
| Profile / Settings | `/app/profile`, `/app/settings` | Deposit address, persona, display currency, notifications. |

## Feature status

| Feature | Status |
|---|---|
| `ClaimLink` — single-recipient claim, commit-reveal, reclaim | Live. 10/10 contract tests. |
| `GroupLink` — fixed-share group pot | Live. |
| `TargetLink` — target-amount, any-pledge group pot | V2 deployed; public source verification pending — see [`docs/CONTRACTS.md`](docs/CONTRACTS.md). |
| Gasless funding (EIP-3009) on all three contracts | Live. No `approve()` transaction anywhere real value moves. |
| Live Tap — target type (default) and fixed type | Live end to end: create → present → join → claim. |
| Currency display (`lib/currency.ts`) | Live across every amount-entry and display screen, not just Balance/Settings. |
| History, indexed | Existing deployments indexed; V2 GroupLink/TargetLink addresses are added to `indexer/config.yaml` but await an Envio Cloud release and endpoint switch. |
| Add Cash | Live UI; the Apple Pay / Google Pay / Card checkout is simulated and labelled as such on every screen. Credits fixed demo funds, charges nothing — see below. |
| Real fiat on/off-ramp (Alchemy Pay × Agora) | Scoped, not built — parked on the [`mainnet-onramp-integration`](https://github.com/successaje/tap-monad/tree/mainnet-onramp-integration) branch until there's a mainnet deployment. |
| Withdraw (off-ramp) | Not built. Labeled "Soon" in the interface. |

## Deployed contracts

All three deployed to **Monad testnet, chain ID `10143`**. ClaimLink and the previous GroupLink/TargetLink deployments have Sourcify full-match verification. The new GroupLink/TargetLink runtime bytecode matches the locally compiled code byte-for-byte; public source submission is pending approval. Full deployment history is in [`docs/CONTRACTS.md`](docs/CONTRACTS.md).

| Contract | Address | Deploy tx |
|---|---|---|
| [`ClaimLink`](contracts/src/ClaimLink.sol) | [`0xE2674ea2FC89F7D4ed4B87aa38BA2c4fEE5Ca031`](https://testnet.monadexplorer.com/address/0xE2674ea2FC89F7D4ed4B87aa38BA2c4fEE5Ca031) | [`0x14056e78…`](https://testnet.monadexplorer.com/tx/0x14056e78cf74bde2943bc3551ad67364fd3d298ad5ebe8335c433102333c3cc0) |
| [`GroupLink`](contracts/src/GroupLink.sol) | [`0x936B4ad866Fd6226FB0c6a79f6a92f52e0184d62`](https://testnet.monadexplorer.com/address/0x936B4ad866Fd6226FB0c6a79f6a92f52e0184d62) | [`0x9b282de5…`](https://testnet.monadexplorer.com/tx/0x9b282de5b5790d44be5880394173849ec495faf4627c479eb0d6ed9499f41e68) |
| [`TargetLink`](contracts/src/TargetLink.sol) | [`0x9d2a743423a07050e0a2a569fab77ddc24bcfe06`](https://testnet.monadexplorer.com/address/0x9d2a743423a07050e0a2a569fab77ddc24bcfe06) | [`0x337407b6…`](https://testnet.monadexplorer.com/tx/0x337407b6bb78f7a190bb5b31874a190c8ec49ed13f52286bc2ebc591bc514e4d) |

Not deployed by this project, but load-bearing to it — Agora's real AUSD token, confirmed by reading its own `eip712Domain()` on-chain rather than assumed:

| Contract | Address |
|---|---|
| AUSD (Agora) | [`0xa9012a055bd4e0eDfF8Ce09f960291C09D5322dC`](https://testnet.monadexplorer.com/address/0xa9012a055bd4e0eDfF8Ce09f960291C09D5322dC) |
| AUSD Faucet | [`0xd236c18D274E54FAccC3dd9DDA4b27965a73ee6C`](https://testnet.monadexplorer.com/address/0xd236c18D274E54FAccC3dd9DDA4b27965a73ee6C) |

## Built with

Four pieces of sponsor infrastructure this product actually depends on to work at all — not integrated for the sake of being integrated. What each one is, why it's the right tool for this specific product, and how it's actually wired in.

### Monad — the reason this product exists in this shape

**What it is:** a high-throughput, EVM-compatible Layer 1. tap runs entirely on Monad testnet (chain ID `10143`).

**Why it, specifically:** every other design decision in this README follows from one fact — Monad's finality is fast enough that "everyone taps in, then it fills" reads as *instant* rather than a spinner. That's not a performance footnote; it's the actual product. Live Tap's whole premise — a target on a screen that fills live, in front of a crowd, the counter climbing in real time as people tap in — falls apart on a chain where confirmation takes even a few seconds. A live public moment that makes people wait isn't a live moment anymore. Nothing here is "a payments app that happens to use Monad"; it's a product that specifically couldn't be built the same way anywhere slower.

**How it's actually used:** the settlement layer. Three custom Solidity contracts ([`ClaimLink`](contracts/src/ClaimLink.sol), [`GroupLink`](contracts/src/GroupLink.sol), [`TargetLink`](contracts/src/TargetLink.sol)) are deployed on it — see [Deployed contracts](#deployed-contracts) above. Claims, contributions, refunds, and Live Tap payouts are real Monad transactions, submitted gasless through [`lib/relayer.ts`](lib/relayer.ts) via EIP-712/EIP-3009 signatures. The Present screen polls the pot's on-chain state every three seconds.

### Mera (Category Labs) — the reason there's no wallet screen anywhere

**What it is:** a passkey-derived account SDK (`@category-labs/mera`).

**Why it:** the whole pitch — no wallet, no app to install, no seed phrase — depends on the account itself being a passkey, not a UI layer hiding a seed phrase somewhere underneath. Mera is what actually makes a Face ID prompt *be* the account rather than a convenience gate in front of one.

**How it's used:** [`lib/account.ts`](lib/account.ts)'s `withSigner()` wraps every single signature in the app — every EIP-712 commit/reveal, every EIP-3009 authorization — through a Mera-backed passkey credential. [`components/AccountProvider.tsx`](components/AccountProvider.tsx) manages sign-in and session state on top of it. There is no other signing path anywhere in the codebase; if it moves money, it went through Mera.

### Envio — the reason `/history` is real, not a guess

**What it is:** HyperIndex, a framework for indexing on-chain events into a queryable GraphQL API.

**Why it:** building a custom indexer from scratch for three contracts and eleven event types was never going to be the interesting part of this product. Envio's HyperIndex config/schema/handler shape ([`indexer/config.yaml`](indexer/config.yaml), [`indexer/schema.graphql`](indexer/schema.graphql), [`indexer/src/EventHandlers.ts`](indexer/src/EventHandlers.ts)) turned that into a few hundred lines of straightforward declaration instead of a subsystem.

**How it's used:** indexes every event across `ClaimLink`, `GroupLink`, `TargetLink`, and AUSD's own `Transfer` event (the last one is how a merchant Checkout auto-detects an incoming payment from *any* route, not just tap's own contracts) directly off Monad testnet — not from Envio's default HyperSync network list, since Monad testnet isn't on it, so this indexer talks straight to a Monad RPC endpoint instead. Deployed on Envio Cloud; [`lib/indexer.ts`](lib/indexer.ts) is the one client-side module that ever queries it, merging eleven event feeds into the single timeline `/history`, Home's recent activity, and Notifications all read from.

### Agora (AUSD) — the reason this settles in a real asset, not a demo token

**What it is:** Agora's stablecoin infrastructure; AUSD is their fully-reserved, USD-pegged token, live on Monad testnet.

**Why it:** a payments demo that settles in a token nobody else can redeem isn't really demonstrating payments. AUSD being real — with real EIP-3009 support — is what makes every gasless signature in this app a real capability, not a simulation of one.

**How it's used:** the settlement asset behind every balance, transfer, claim, and Live Tap pot in the product — see [Deployed contracts](#deployed-contracts) above for the address. Confirmed to implement EIP-3009 by reading its actual `eip712Domain()` on-chain rather than assuming it (its signing-domain name is `"Agora Dollar"`, not `"AUSD"` — a mismatch that produces a confusing `InvalidSignature()` if assumed instead of read; see [`docs/decisions/004-erc3009.md`](docs/decisions/004-erc3009.md)). `lib/relayer.ts`'s demo top-up transfers real AUSD from a relayer-held stash sourced from Agora's own testnet faucet — not minted, not fabricated.

*Also researched, not yet built:* **Alchemy Pay**, integrated with Agora, is the real fiat on/off-ramp path for a future mainnet deploy — see [Add Cash and the on/off-ramp story](#add-cash-and-the-onoff-ramp-story) below for why that's parked on its own branch rather than half-wired into testnet.

## Add Cash and the on/off-ramp story

`/app/add-cash` is a real amount-entry-and-review screen with an Apple Pay /
Google Pay / Card sheet and a believable authorization step. The checkout is
**simulated**, and says so on every screen ("Simulated checkout · testnet
demo · no card is charged"): there is no payment processor on testnet, so
confirming credits a fixed 100 testnet AUSD plus a little gas
([`lib/relayer.ts`](lib/relayer.ts)'s `topUpForDemo`) to an account that's
still empty, subject to rate limits, instead of the amount typed. Nothing is
ever charged. The label stays because a screen that looks like Apple Pay must
not be mistaken for one.

The real integration — **Alchemy Pay, integrated with Agora**, the same
issuer behind AUSD — is researched and scoped, not built. It's parked on
its own branch rather than half-wired into `main`, because a fiat
on-ramp fundamentally can't target testnet (nobody exchanges real money
for a token with no redeemable value), and `main` runs entirely on Monad
testnet. See
[`docs/decisions/005-mainnet-onramp.md` on the `mainnet-onramp-integration` branch](https://github.com/successaje/tap-monad/blob/mainnet-onramp-integration/docs/decisions/005-mainnet-onramp.md)
for the full research — including a naming trap worth not repeating:
**Alchemy Pay** (the payment gateway) and **Alchemy** (an RPC/API
provider) are unrelated companies that happen to share a name.

## Architecture

```
Passkey sign-in ──▶ Mera account ──▶ Monad testnet ──▶ AUSD (Agora)
  (no seed phrase)   (an EOA)         (settlement)       (real testnet stablecoin)
```

- **[Mera](https://mera.category.xyz)** derives an account from a passkey
  — no seed phrase, no browser extension. The credential itself is the
  key; a device loss means a new passkey and a new account, by design.
- **Monad testnet** is the settlement layer. Sub-second finality is what
  makes a live, public "it just filled" moment feel instant rather than
  staged — see [The core idea](#the-core-idea).
- **AUSD** (Agora's real testnet stablecoin, not a stand-in — confirmed
  by reading its actual `eip712Domain()` on-chain) is what actually
  moves. Every balance shown converts to the viewer's own currency for
  *display* only (`lib/currency.ts`) — nothing about what's signed, sent,
  or settled on-chain ever changes.
- **[`lib/relayer.ts`](lib/relayer.ts)** sponsors gas for every claim,
  contribution, refund, and gasless-funding action across all three
  contracts — the user never needs MON in their wallet to do any of it.
  Simulates before submitting; refuses below a gas reserve; never signs
  anything itself. See
  [`docs/decisions/002-relayer.md`](docs/decisions/002-relayer.md).

See [`docs/CONTRACTS.md`](docs/CONTRACTS.md) for the full contract
breakdown — what each one tracks, why there are three instead of one
configurable contract, and how to verify any claim above independently
against the live deployments.

The contracts have had an internal security review, not an independent audit:
[`docs/AUDIT.md`](docs/AUDIT.md) lists what was checked, the findings (including
real weaknesses in the three older contracts), and what has to happen before
mainnet.

One passkey does three jobs: it derives the wallet key, a separate Ed25519 key that signs
**verifiable receipts**, and a key that seals a private **address book** backup. See
[`docs/MERA-KEYS.md`](docs/MERA-KEYS.md).

## Local development

```bash
npm install
cp .env.example .env.local   # then fill in the keys below
npm run dev                  # http://localhost:3000
```

**Environment variables** (`.env.local` is gitignored — see
[`.env.example`](.env.example) for the full annotated list):

| Variable | Source |
|---|---|
| `NEXT_PUBLIC_APP_URL` | The app's own origin, used to build claim URLs. Falls back to the request's origin in dev. |
| `NEXT_PUBLIC_RP_ID` | Passkey relying-party id — must match the deployed host exactly. |
| `NEXT_PUBLIC_MONAD_RPC_URL` | Monad testnet RPC. The public endpoint works but rate-limits under load. |
| `NEXT_PUBLIC_LIVE_TAP_ADDRESS` | Optional V3 rollout switch for automatic-settlement Live Taps. Leave unset until the [rollout gates](docs/decisions/005-automatic-live-tap.md) are complete. |
| `RELAYER_PRIVATE_KEY` | Sponsors gas for every relayed action. Server-only, never exposed to the client. Needs a small MON balance ([faucet.monad.xyz](https://faucet.monad.xyz)). |
| `RESEND_API_KEY` / `EMAIL_FROM` | Claim-delivery email. Without a key, the delivery route logs what it would have sent instead of failing — fine for local dev. |
| `NEXT_PUBLIC_INDEXER_URL` | GraphQL endpoint for the Envio indexer `/history` reads from — see `indexer/README.md` for the live deployment's endpoint. |
| `NEXT_PUBLIC_VAPID_PUBLIC_KEY` / `VAPID_PRIVATE_KEY` | Web Push key pair for claim notifications. Generate a fresh pair per deployment. |
| `REDIS_URL` | Durable storage for pending claim/group/target/live metadata and delivery-after-funding state. **Required** — every server action that touches a store throws immediately without it, rather than silently falling back to in-memory state a restart would empty. |

### Crowd mode (demo)

`scripts/crowd-live-tap.mjs` fills one Live Tap with many different contributors at once, so you can watch the Present screen go from empty to paid in about a block. It creates a real Live Tap through the app's API and on-chain, funds throwaway wallets from the relayer, has each wallet sign its own contribution, then submits them all together. Testnet only; the payout goes back to the relayer and any unspent AUSD is swept back gaslessly.

```bash
RELAYER_PRIVATE_KEY=0x… node scripts/crowd-live-tap.mjs      # 20 contributors, 20s to open the Present URL
CROWD=50 PER=0.1 node scripts/crowd-live-tap.mjs             # bigger crowd
CROWD=10 EXTRA=4 node scripts/crowd-live-tap.mjs             # 4 more than fit race the final tap and are refused
```

It prints how many blocks the crowd landed in, the pot and payout result, and the payout's Proposed/Voted/Finalized/Verified timing from the moment the node accepted it. See the script header for the other knobs (`PER`, `COUNTDOWN`, `BASE`, `GAS_LIMIT`).

### Contracts

```bash
cd contracts
forge install    # first time only
forge build
forge test       # 78/78
```

See [`docs/CONTRACTS.md`](docs/CONTRACTS.md#deploying-a-change) for the
deploy + verify sequence.

### Indexer

```bash
cd indexer
npm install
npm run dev      # requires Docker Desktop — Postgres + Hasura run locally
```

See [`indexer/README.md`](indexer/README.md) for the Envio Cloud
deployment workflow.

## Tech stack

Next.js 16 (App Router, Turbopack) · React 19 · TypeScript · Tailwind v4 ·
Framer Motion · [Mera](https://mera.category.xyz) (passkey accounts,
`@category-labs/mera`) · [viem](https://viem.sh) · Foundry (Solidity
`0.8.24`, `via_ir`) · [Envio HyperIndex](https://envio.dev) · Redis ·
Web Push (`web-push`) · `qrcode` / `jsqr` for QR generation and scanning ·
PWA (manifest, self-updating service worker).

## License

MIT
