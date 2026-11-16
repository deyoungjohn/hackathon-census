![Undertow — See shared ownership. Track how it changes.](assets/banner.svg)

# Undertow

**Different tokens. Some of the same holders. What changed?**

Undertow reveals shared token ownership on Monad and tracks how those holdings change. Nansen supplies holder discovery and labels; Monad supplies block-aligned balance checks. Explore a finding, inspect the addresses behind it, and take the evidence with you.

### [Open Undertow →](https://undertow-snez.onrender.com/)

No wallet or API key is needed to explore the saved analyses or reverify balances using available discovery.

## Look beyond one token

Two tokens can have different names and many of the same holders. A holder count alone does not show how much those addresses hold, which positions contribute most, or what changed between checks.

Undertow brings those questions into one workspace:

| Your question | What Undertow shows |
| --- | --- |
| Which selected tokens share holders? | A clickable pair matrix with shared-address counts and supply shares |
| Who contributes to that overlap? | Ranked holdings, dated Nansen labels, an address table, and an interactive chart |
| Are those positions still there? | Fresh balances verified at one Monad block |
| What changed since the previous check? | The same tracked group's earlier and later holdings, exact deltas, and addresses starting or stopping shared holdings |
| Can I inspect or share the finding? | Readable ownership and changes reports, PDF through browser printing, and raw JSON evidence |

## One investigation, real evidence

Our saved **CHOG / EMO** investigation followed **222 sampled addresses** across two checks:

| Tracked group's holdings | Block 112273129 | Block 112738597 |
| --- | ---: | ---: |
| CHOG total supply held | 15.1153% | 15.2913% |
| EMO total supply held | 29.5000% | 29.6703% |
| Addresses holding both tokens | 222 | 222 |

**Six addresses increased both balances; five reduced both.**

These are dated checks from October 10 and 12, 2026. They describe observed holdings, not confirmed buys, sells, or coordinated activity. The app preserves the addresses, raw balances, supplies, and source dates needed to inspect the result.

**Try the investigation:** open Undertow → select **CHOG / EMO** → inspect a holder → open **What changed?** → export the changes report.

## From overlap to an investigation

1. **Choose 2–5 tokens.** Start with APR, CHOG, EMO, GMON, and WETH.
2. **Select a pair.** See the shared addresses and how much of each token's supply they hold.
3. **Inspect the holders.** Switch between Holdings, Chart, and Table. Search an address or Nansen label and open its explorer record.
4. **Check again.** Reverify balances, then compare with the previous check for that exact token set.
5. **Export the evidence.** Keep a readable report or the exact data behind it.

Changes use a consistent tracked group at both dates. An address that stops holding one of the pair stays in the comparison, rather than disappearing from the finding.

## Saved evidence, fresh checks, your choice

| Action | What it does | Nansen credits |
| --- | --- | --- |
| Open an analysis | Instantly explores a dated record | None |
| Reverify balances | Updates onchain positions using available holder discovery | None |
| Refresh Nansen discovery | Updates the selected holder samples with your own key, then verifies balances | Cost preview before starting |

Saved records show their verification date and block. Rechecking balances and refreshing discovery are separate actions, with separate timestamps.

For discovery refresh, enter your Nansen key directly in the app. The application sends it to the server over HTTPS for that job and does not save it in browser storage, cookies, files, reports, or logs. New results and jobs are isolated by browser session. See the [key-handling details](docs/DEVELOPMENT.md#key-handling-and-sessions) before using a deployment with your key.

## Powered by Nansen, checked on Monad

Nansen's **`POST /api/v1/tgm/holders`** endpoint is central to the product. Its sampled addresses determine the candidates Undertow investigates; its available labels provide dated context. The original catalog was discovered using **`/api/v1/token-screener`**.

Candidates appear in at least two selected holder samples. Undertow then reads their token balances, total supplies, decimals, and account code at one explicit block on **Monad mainnet, chain ID 143**. The resulting evidence powers the pair matrix, holder views, change comparisons, and exports.

Supply shares are calculated from raw balances and supplies. Balance deltas use exact integers. Failed verification does not publish a partial snapshot.

## Read the evidence correctly

- Discovery uses up to 1,000 sampled holders per token, not every holder. Changing the selected token set can change the discovered group for the same pair.
- An address is not necessarily an independent person. Labels and account types do not establish beneficial ownership or verified infrastructure roles.
- Balance changes can reflect transfers, minting, or other activity. Shared holdings do not establish coordinated trading, price correlation, or future risk.
- Comparisons exclude missing measurements and include all account types. Ownership-view filters do not alter the change comparison.

The initial release supports five Monad tokens. Arbitrary token entry, cross-chain research, automated alerts, and trading are outside the current scope.

## Built to be inspectable

The repository includes the dated starter evidence and tests for the recorded comparison, discovery refresh, key handling, session isolation, and the frontend. Saved arithmetic has been reconciled against the raw records; this is not a cryptographic attestation of the original RPC responses.

[Developer documentation →](docs/DEVELOPMENT.md) · [Nansen holders API →](https://docs.nansen.ai/api/token-god-mode/holders)

<details>
<summary>Run locally</summary>

Requires Node.js 22 or newer. No third-party packages are required.

```bash
git clone https://github.com/theeagle2407/undertow.git
cd undertow
npm test
npm start
```

Open http://localhost:3000. Bundled evidence makes a fresh checkout usable without private caches or an API key. Hosting configuration and architecture are in the developer documentation.

</details>

**Hosting note:** the free service may need time to wake on the first visit. New session results are temporary and can disappear after inactivity or a service restart. Export reports to keep them; bundled evidence remains available.

---

Built by [theeagle2407](https://github.com/theeagle2407)

**Monad Metropolis** · Onchain Finance & Trading · Best use of Nansen
