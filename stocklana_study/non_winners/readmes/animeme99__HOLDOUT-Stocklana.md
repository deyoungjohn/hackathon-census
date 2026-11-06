<div align="center">
  <img src="assets/brand/ascii/guide.svg" width="200" alt="Mr. Hold, the HOLDOUT ASCII mascot" />
  <h1>HOLDOUT</h1>
  <p><strong>Borrow against your PreStocks. Know the terms. Own the deadline.</strong></p>
  <p>A fixed-term credit desk for PreStocks collateral on Solana.</p>
  <p><a href="docs/judging-guide.md">Judge walkthrough</a> · <a href="docs/project-info.md">Project info</a> · <a href="docs/architecture.md">Architecture</a> · <a href="docs/disclosure.md">Public source scope</a></p>
</div>

![HOLDOUT borrower workspace with explicitly labeled sample funds](assets/screenshots/borrow-desktop.png)

## The idea

HOLDOUT explores a simple question: can a holder access USDC against PreStocks tokens without selling them outright?

A borrower pledges collateral and chooses a loan amount and term. Lenders compete with **funded offers** and one fixed finance charge. The borrower chooses an offer, receives USDC after the service fee, and repays in full by the deadline to recover the collateral.

There is **no price-triggered liquidation**. Missing the deadline lets the selected lender claim **all pledged collateral**, with no surplus refund. There is no grace period, partial repayment or late repayment. Lenders bear collateral-value risk; repayment is not guaranteed.

## What you can judge here

This public submission contains the interface, existing visual assets, and an interactive browser practice engine. You can inspect the source, rebuild the demo, compare offers, and try repayment and default with synthetic funds.

**This is a selected-source demonstration, not a public financial release.** The production escrow program, backend, settlement worker and live wallet implementation are withheld. No real wallet or funds are needed. Sample balances, prices, identities, offers and receipts are synthetic. Turning sample data off does not enable live lending in this export.

The [hosted HOLDOUT web candidate](https://useholdout.com) is also available, with new lending disabled. For a repeatable judging session, use the local sample demo below.

## Run in one minute

The prebuilt demo is included. From this repository's root:

```sh
python -m http.server 4173 --bind 127.0.0.1
```

Open **http://127.0.0.1:4173/demo/HOLDOUT.html**. The local server serves static files; it is not a lending API.

To rebuild and test the included source, use the Bun version pinned in [`package.json`](package.json), with Node.js 22.16+ available on your PATH:

```sh
bun install --frozen-lockfile
bun run build
bun run test
```

The standalone demo uses a **React 16 compatibility export**. It is separate from the private Next.js application.

## Verification included

The public sample has **31 passing unit tests** and **69 passing browser assertions**, including repayment, default, unused-offer withdrawal, Sample ON/OFF, keyboard focus, navigation refresh, and seven viewport widths from 320 to 1440 pixels. A fresh-directory rebuild produces identical demo bytes. These checks cover this public practice export, not production financial code. See the [verification notes](docs/verification.md) and [browser report](assets/screenshots/browser-report.json).

## Three-minute walkthrough

1. Leave **Sample data ON** and act as **You · borrower**. Inspect the collateral identity, loan amount and term.
2. Open your seeded request and select **Load sample offers**. Compare total repayment, then review and accept an offer.
3. Open the active loan. Repay with sample funds to see the collateral return.
4. For the alternate outcome, reset the workspace, accept an offer again, and choose **Try missed deadline**. Switch to the selected lender with **Act as** and claim the collateral.

The [judging guide](docs/judging-guide.md) includes the full path and source-reading map.

### A loan you can explain in one receipt

| Illustrative term | Sample amount |
| --- | ---: |
| Principal | 1,000 USDC |
| Service fee, deducted at payout | 5 USDC |
| Borrower receives | **995 USDC** |
| Selected lender's fixed charge | 18 USDC |
| Full repayment | **1,018 USDC** |

These are the practice example's terms, not a live quote. Early repayment does not reduce the fixed charge. USDC accounting uses integer atomic units and `BigInt`, with six decimal places.

<p align="center">
  <img src="assets/screenshots/loan-terms.png" width="680" alt="Sample loan terms and repayment review" />
  <img src="assets/screenshots/borrow-mobile.png" width="240" alt="HOLDOUT sample borrower workspace on a narrow viewport" />
</p>

## Why PreStocks and Solana

The product is built around bilateral credit against PreStocks collateral, rather than a generic ticker-based lending screen. Asset identity follows **issuer + chain + exact mint**. Names, logos and catalogue entries help identify an asset; they do not prove that an issuer permits escrow or that a token is eligible collateral.

The Solana product design uses custom fixed-term escrow. The public engine demonstrates the interaction and accounting model locally; it cannot establish onchain settlement, current issuer permissions or mainnet readiness.

## Inside the public demo

```mermaid
flowchart LR
    UI[React interface] --> Port[SamplePort]
    Port --> Engine[Browser SampleEngine]
    Engine --> Math[Integer amount and term helpers]
    Engine --> State[Synthetic ledger]
    State --> Session[Browser session storage]
    UI --> Assets[Local brand assets]
```

| Layer | Included here |
| --- | --- |
| Interface | TypeScript/TSX components, styles, responsive layouts, review dialogs |
| Practice model | Browser-only requests, funded offers, repayment and collateral claims |
| Supporting logic | Decimal-safe amounts, identities, terms and display helpers |
| Build | Pinned TypeScript, a standalone HTML builder, vendored browser runtime |
| Visuals | Existing Mr. Hold ASCII mascot poses, brand mark and demo screenshots |
| Private implementation | Next.js application, PostgreSQL API, settlement worker, Solana escrow and live wallet client are **not included** |

Mr. Hold provides contextual education. The sample explanation is deterministic, rule-based text; it is not a live AI response.

## Next milestones

Public financial release remains separate work: independent review of the financial implementation, issuer and collateral-policy validation, verified deployment bindings, and real wallet lifecycle verification. This repository does not claim those milestones are complete.

See [architecture](docs/architecture.md) for the implementation boundary and [disclosure](docs/disclosure.md) for what this submission can and cannot demonstrate.

## Rights and attribution

Public visibility is provided for evaluation; it does not grant an open-source license to HOLDOUT code or brand assets. Rights are reserved unless a file states otherwise. Third-party components and assets retain their own terms. See [NOTICE.md](NOTICE.md).
