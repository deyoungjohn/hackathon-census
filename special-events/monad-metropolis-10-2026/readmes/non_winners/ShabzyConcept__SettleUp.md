# SettleUp — Shared Wallet

A clean, mobile-first shared-expense MVP for the Monad Metropolis hackathon. The product promise is deliberately focused:

> **Sign in → create a group → add a shared expense → see the debt → settle it successfully.**

## What is implemented

- Email-style sign-in with demo wallet onboarding copy.
- Group creation with a focused three-person demo crew.
- Shareable invite-link modal with copy affordance.
- Equal-split expense creation with payer and participant selection.
- Integer-cent balance accounting and deterministic remainder handling.
- Plain-language debt presentation such as “You owe Ana $16.00”.
- Individual settlement confirmation, pending, success, error, and celebratory completion states.
- Chronological activity feed for group creation, invites, expenses, and settlements.
- Responsive mobile-first UI with a restrained gamification layer: progress track, completion reward, and settlement celebration.
- Local persistence so the demo survives refreshes.
- Public `/manus-routes.json` route manifest.

## Run locally

```bash
npm install
npm run dev
```

The Vite server listens on `0.0.0.0:3000`.

## Architecture

`src/lib/ledger.ts` contains the current demo ledger adapter. It exposes the core operations the UI needs:

- `createDemoGroup`
- `addExpense`
- `calculateSettlements`
- `settlePayment`

The UI in `src/App.tsx` talks to that boundary rather than embedding ledger math in visual components. For Monad integration, replace the adapter implementation with a contract-backed version that maps to `createGroup`, `join`, `addExpense`, and `pay`, while keeping the UI states and plain-language copy intact.

## Important scope note

This checkpoint is a **fully functional frontend-first demo ledger**, not a live Monad wallet/contract deployment. No wallet-provider credentials, contract address, token address, or RPC configuration were supplied in the workspace, so the app intentionally keeps that integration boundary replaceable instead of pretending the settlement is on-chain.

The PRD’s highest-risk decision is still the approval/gas flow. Before replacing the adapter, validate one real end-to-end Monad transaction: embedded login → demo gas/token funding → ERC-20 approval strategy → `pay` confirmation → balance/event reconciliation.
# SettleUp
