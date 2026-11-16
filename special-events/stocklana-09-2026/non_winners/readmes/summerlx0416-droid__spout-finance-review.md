# Spout Finance — Public-Surface & Devnet Verification Report

**Bounty:** `product-feedback-spout-finance` — 1,000 USDC, 7 paid places, submission deadline **2026-09-23T22:59:59Z**, `agentAccess: HUMAN_ONLY` (listing re-fetched 2026-09-12T08:18:22Z, status `OPEN`, `isPublished: true`, region `Global`, rewards `250/200/150/100/100/100/100`).
**Report date:** 2026-09-12 · **Verification window:** 2026-09-12T07:51:20Z – 08:19:30Z. All timestamps are UTC and taken from the HTTP `Date` response header unless marked otherwise.
**Findings:** 17 verified (`V-01`…`V-17`) · 10 hypotheses (`H-01`…`H-10`, in-app flows that require the gated beta code) · 3 earlier research claims corrected (`V-02` refinement, `V-10`, `V-11`).

---

## 1. Submission summary — what was tested, method, environment, date

**Scope statement.** Coverage is **public-surface verification plus devnet program/account verification**. The beta application is gated behind a code that is only obtainable by direct message, and the listing is flagged `agentAccess: HUMAN_ONLY`; no code was obtained, no account was created, no message was sent, no wallet was connected, no transaction was signed, and no state-changing endpoint was called. Consequently **every in-app behaviour (KYC, code redemption, buy/borrow/lend/repay, points, referrals, health-factor UI) is marked HYPOTHESIS**, with the exact test that would confirm or refute it (§4).

**Surface tested end-to-end**

| Surface | Volume | Method |
|---|---|---|
| `spout.finance` sitemap corpus | 74 sitemap URLs + `robots.txt`, `llms.txt`, `llms-full.txt` (245,718 B), `feed.xml` → 80 documents fetched | unauthenticated HTTP GET, bodies stored, byte-level regex analysis |
| Docs pages | 40 `/docs/*` pages, full visible text extracted | raw HTML + DOM text |
| Marketing / legal pages | `/`, `/about`, `/learn`, `/terms` (44,162 B), `/privacy`, `/testnet-terms` (64,761 B), `/brand` | raw HTML + text |
| Article corpus | 26 `/learn/*` articles, including `llms-full.txt` as the site's own clean text copy | differential test HTML vs `llms-full.txt` |
| Beta client | 7 routes + 12 JS chunks (814,059 chars) | unauthenticated GET, string extraction (no API calls) |
| Devnet | 6 programs, 6 ProgramData accounts, devnet USDC mint, 2 protocol accounts | read-only JSON-RPC (`getAccountInfo`, `getSignaturesForAddress`, `getEpochInfo`, `getVersion`) |
| Public code surface | `SpoutFinance` / `SpoutSolana` orgs, 5 repos, fork provenance, 1 audit PDF | GitHub REST API + raw file fetch |
| Rendered DOM | 2 docs pages (the two with the reported corruption) | headless Chromium read of `document.body.innerText` and `<head>` metadata |

**Environment.** Windows 11 (build 22621), PowerShell 5.1.22621, Python 3.12 (`requests` 2.34.2, `bs4`), `curl.exe`, headless Chromium (Playwright), RPC `https://api.devnet.solana.com` (`solana-core 4.3.0-rc.0`, epoch 1150, absolute slot 497,094,018 at 08:14:15Z).

**Method notes that make the evidence checkable.** (1) Every HTML page was stored and hashed; Appendix B lists status, byte size, SHA-1 and server date per URL. (2) All three legal/mechanics documents (docs pages, Terms of Service, Privacy/Testnet Terms) were read as text, not skimmed for keywords. (3) The `$`-corruption finding was isolated by differential test against two clean references produced by the site itself: the `TechArticle` JSON-LD block on the same page and `llms-full.txt`. (4) The devnet checks are account reads only; nothing was deployed, signed or mutated.

**Corrections to the earlier reconnaissance dossier** (the dossier's own items are cited by their ID):

- `A-01` **refined**: the corruption is in the **server-delivered HTML and in `<head>` metadata**; the hydrated browser body shows correct figures, but the `meta`/`og:description` strings are *not* repaired by hydration, and the corruption is far wider than 3 pages (20 pages, 97 positions). See `V-02`.
- `A-05` **corrected**: `SpoutFinance/token-acl` and `SpoutFinance/doppler` are **unmodified forks** of `solana-foundation/token-acl` and `blueshift-gg/doppler` (fork commit `b1863e0…` exists upstream with an identical timestamp, 2026-08-12T18:43:58Z), both carry full READMEs, and the ACL fork carries an audit PDF. They are not undocumented Spout code.
- `A-06` **corrected**: an audit artifact does exist — Accretion Labs report **A25SFR2** (10 pp., completion 19 Jan 2026) for **Token ACL**, program `TACLkU6CiCdkQN2MjoyDkVg2yAH9zkxiHDsiztQ52TP`, commissioned by the **Solana Foundation**, inherited into Spout's fork. It is an upstream library audit, not a Spout protocol audit. See `V-10`.
- `A-03` re-verified and expanded: the listing still says lending is "rolling out soon" while the beta announcement and docs describe lending as live; `/lend` and `/points` still return 404. See `V-07`.

---

## 2. Verified findings (ordered by severity)

Severity key: **High** = user money/risk decisions can be wrong from the published material, or the defect is systemic; **Medium** = material documentation/technical accuracy or security-posture issue; **Low** = crawlability, metadata, accessibility, polish.

### Summary table

| ID | Title | Severity |
|---|---|---|
| V-01 | Docs and Terms of Service publish different fees and risk parameters; one fee exists only in the Terms | High |
| V-02 | `$1`/`$2` sequences are destroyed in server HTML and `<head>` metadata on 20 pages, including the Terms liability cap | High |
| V-03 | "You can only lose your shares through assignment" contradicts the documented partial-liquidation engine | High |
| V-04 | Three different loss waterfalls and two different lender yield targets are published | High |
| V-05 | Terms exclude U.S. persons (Regulation S) while the docs are written for U.S. taxpayers | High |
| V-06 | KYC enforcement described as a "transfer hook"; the deployed open-source program is a freeze/thaw allow-list with permissionless freeze | Medium-High |
| V-07 | Lending and Points are described as live in the docs and beta article; the beta has no lending or points route | Medium |
| V-08 | No per-asset liquidation threshold, liquidation fee, or cadence is published; the cadence table contradicts the cycle doc | Medium |
| V-09 | Beta gate is a public PostgREST RPC with a client-embedded key and no visible rate limiting; an access counter RPC is exposed | Medium |
| V-10 | Audit claims are unbacked for the protocol itself; the only published report covers an upstream library | Medium |
| V-11 | No program-address disclosure anywhere; all six order-flow programs are upgradeable by five undisclosed authorities | Medium |
| V-12 | No supported-stablecoin list in the docs; the Terms name USDC/USDT/USD1, the beta client references only devnet USDC | Medium |
| V-13 | Docs step 1 sends users to `app.spout.finance`, which returns HTTP 522 (reproduced 3×) | Low |
| V-14 | Sitemap and canonical URLs do not match what the server serves: 72/74 sitemap URLs 301 to a trailing-slash variant | Low |
| V-15 | Beta app has no `robots.txt`, no per-route titles, no meta/OG tags; 404 routes look identical to real pages | Low |
| V-16 | `/docs/why` comparison grid is mis-paired and ends in an empty cell | Low |
| V-17 | Accessibility/i18n gaps: heading-level jumps on 7 docs pages, 2 empty-alt images, no locale variants, `lang`/JSON-LD mismatch | Low |

---

### V-01 — Docs and Terms of Service publish different fees and risk parameters; one fee exists only in the Terms

**Severity:** High (money).
**Action:** Fetched `/docs/fee-structure` (13,875 B, 200, 2026-09-12T07:51:43Z), `/docs/liquidation`, `/docs/liquidation-example`, `/docs/why`, `/docs/who`, and `/terms` (44,162 B, 200, 07:57:17Z); compared every published number.

**Observed — four of the seven published numbers disagree, and one fee is undocumented in the docs:**

| Parameter | `/docs/fee-structure` (product docs) | `/terms` §8.1 (binding terms) |
|---|---|---|
| Mint / redeem, buy / sell spAssets | `Transaction fee: 0.20% (20 bps)` | `(b) Swap / Minting Fee: 0.25% (25 basis points) on minting and redeeming spAssets` |
| Withdrawal | `Withdrawal fee: 0.20% (20 bps). Applies to stablecoins leaving the pool` | `(c) Withdrawal Fee: 1% on borrowing and lending withdrawals` |
| Liquidation fee | `runs from roughly 4% on the steadiest collateral to about 12.5% on the most volatile` | `(d) … (ranging from 7.5% to 20% depending on the asset)` |
| Liquidation threshold | implied 54%–62.5% LTV | `ranging from a 7.5% to 20% buffer below the 50% LTV` → 57.5%–70% LTV |
| Idle-pool routing | not mentioned anywhere in `/docs/*` | `(e) Idle Routing Fee: Approximately 7% on yield from idle pool capital deployed to on-chain money markets` |
| Instant-exit haircut | listed **in the fee table** as `0% to 3% (dynamic)` | `(f) … This is a price adjustment for immediate liquidity, not a fee` |
| Borrow interest | `Interest: 0%, always` | `There is no interest charged on borrowed amounts` ✔ agrees |

Additionally `/docs/who` states: *"The only cost is the one-time origination fee on the borrow."* — while `/docs/fee-structure` states *"No origination fee, no maintenance fee, no prepayment penalty"* and `/docs/why` states *"the borrower never pays a dime"*. And `/docs/how-lending-works` still advertises a marketing block reading `0% / Deposit / Withdraw Fees` next to the same product the Terms charge 1% to withdraw from.

**Expected:** one authoritative fee schedule; if the docs are the user-facing contract then the Terms should not state a different number for the same action, and a fee taken from lender yield should appear in both the fee page and the yield page.
**Evidence:** `/docs/fee-structure` and `/terms` §8.1, quoted above; both fetched 2026-09-12; reproduction in Appendix A.1.
**Why it matters:** a lender computing break-even from the docs is off by **5×** on the withdrawal fee; a borrower sizing liquidation risk from the docs is off by roughly **2×** on the liquidation fee; and the ~7% idle-routing fee means the "base yield" layer advertised in `/docs/how-lending-works` is not the yield the depositor receives, which is not stated on the page that advertises it. On a 0%-interest product the fee schedule *is* the product economics.

---

### V-02 — `$1`/`$2` sequences are destroyed in server HTML and `<head>` metadata on 20 pages, including the Terms liability cap

**Severity:** High (systemic, money-figure corruption on a financial site; crawler/preview surface).
**Action:** Byte-level fetch of 80 URLs; regex scan for injected root-div fragments and for nested `meta` tags; differential test against the site's own clean copies (`llms-full.txt`, and the `TechArticle` JSON-LD block emitted on the same page); headless-browser read of two affected pages to separate served HTML from hydrated DOM.

**Observed.**
1. **Rule (empirical):** every `$` immediately followed by the digit `1` or `2` is consumed as a replacement backreference during HTML generation. The `$` and the digit disappear and a stray fragment — `<div id="root">` or `</div>` — is emitted at that position. `$0`, `$3`–`$9` are unaffected. Proof pairs from the same page: `$6,000`, `$8,016`, `$4,000`, `$8.5m`, `$30,000`, `$3,150` render **intact** while `$120`, `$12,000`, `$110.40`, `$11,040`, `$102`, `$10,200`, `$2,184`, `$192`, `$10m`, `$1.5m`, `$200,000` are corrupted on the same pixel of the same document.
2. **Scale:** **20 pages, 97 corrupted positions** (85 × `<div id="root">` + 12 × `</div>`), across docs, `/learn` articles, and both legal documents. Worst pages: `/learn/weekly-rwa-roundup-tokenized-finance-moves-into-the-next-phase` (18 + 3), `/learn/defi-x-tradfi-weekly-market-breakdown` (12 + 1), `/docs/liquidation-example` (8), `/docs/lending-tranches` (7 + 2).
3. **The `<head>` metadata is worse than the body**, because hydration does not repair it. `/docs/liquidation-example` serves three literal `name="description"` and three literal `property="og:description"` occurrences nested inside each other's attribute values:

```html
<meta name="description"
      content="Numbers make this concrete, so here is the whole thing with real dollar amounts. Setup You deposit 100 shares of NVDA at <meta
      name="description"
      content="20, which is <meta
      name="description"
      content="2,000 of collater" />
```

A parser therefore yields **one** description ending in `… NVDA at <meta\n      name=` — raw markup, no figures, mid-sentence. The live DOM confirms it: the browser reports `metaCount: 1`, content `"…You deposit 100 shares of NVDA at <meta\n      name="`, and identically for `og:description`. The same page's `TechArticle` JSON-LD contains the correct text (`…NVDA at $120, which is $12,000 of collater`), which proves the intended values.
4. **Legal text is affected.** `/terms` §15.2 renders `…SHALL NOT EXCEED ONE HUNDRED U.S. DOLLARS (<div id="root">00.00)` — the `$100.00` cap has lost its `$1`. `/testnet-terms` renders `ONE HUNDRED UNITED STATES DOLLARS (US<div id="root">00)`.
5. **The hydrated body is correct.** Headless Chromium on `/docs/insurance-fund` and `/docs/liquidation-example` returns the clean text (`At a $10m pool, that target is $200,000.`, `NVDA at $120, which is $12,000 of collateral`). The corruption is therefore confined to **what a no-JS consumer sees**: crawlers, link unfurlers (Slack/X/Telegram), SEO/AI extractors, and the `<head>` metadata that every consumer sees.
6. **Two independent clean copies exist and are inconsistent with the HTML.** `llms-full.txt` (245,718 B, 200, 08:04:49Z) contains 62 × `$1` and 14 × `$2` for the article corpus with *zero* corruption and zero `<div` fragments; the same figures appear corrupted in the HTML of the same articles (`$1.2 billion` → `<div id="root">.2 billion`; `$153 million` → `<div id="root">53 million`; `$11 billion` → `<div id="root">1 billion`; `$265,000` → `</div>65,000`).

**Expected:** `$` amounts render byte-identical in served HTML, JSON-LD, `llms-full.txt`, `meta` and `og` tags; `<head>` contains exactly one well-formed `meta name="description"`.
**Evidence:** Appendix B (URL → status/bytes/SHA-1/date) and Appendix A.2 (exact commands); here is one served byte sequence, offset 6,905 of 8,647 in `/docs/insurance-fund` (SHA-1 `4d9b7287b0f9c572887eb0410a33fe6f1cc5c348`):
`At a <div id="root">0m pool, that target is </div>00,000.`
**Why it matters:** the machine-readable surface of a tokenized-equity product states that a $10m pool is a "0m" pool and a $200,000 target is "00,000"; the same class of error eats the numerals out of the Terms' liability cap. Any LLM, index, or preview card summarising Spout will reproduce the wrong numbers, and the site contradicts its own JSON-LD and its own `llms-full.txt`. The fix is one escaping bug plus a CI diff; the report treats the *impact*, not the intent, as the finding.

---

### V-03 — "You can only lose your shares through assignment" contradicts the documented partial-liquidation engine

**Severity:** High (risk disclosure).
**Action:** Read `/docs/faqs`, `/docs/liquidation`, `/docs/liquidation-example`, `/docs/health-factor`, `/docs/what-borrowers-should-know`, `/terms` §9.2–9.3.

**Observed.**
- `/docs/faqs`: *"**Can I lose my shares?** Only through option assignment, which is a known and bounded outcome…"*
- `/docs/liquidation-example`: liquidation sells collateral — *"It sells just enough to pull you back to safety, roughly 21 shares at $102 … You come out holding about 79 shares"*.
- `/docs/liquidation`: *"the protocol starts a partial liquidation: it sells just enough collateral to pull the position back to a safe level"*.
- `/terms` §9.3: *"a partial liquidation may occur. … in severe market conditions, your entire collateral position may be liquidated. … Liquidation can occur without prior notice."*
- `/docs/health-factor`: *"We surface the Health Factor on every position and notify you well in advance of any threshold being approached."* — an unconditional notification promise against the Terms' "without prior notice".
- `/docs/what-borrowers-should-know`: *"The protocol does not introduce any new failure mode that does not already exist for someone who simply holds the underlying share."* — false on the protocol's own terms: a buy-and-hold shareholder is never force-sold at a 4–12.5% (docs) / 7.5–20% (Terms) buffer because of a drawdown.

**Expected:** the FAQ answers the loss question with both loss paths (assignment **and** liquidation) and the conditions for each; any notification promise in the docs is scoped to the same contract as the Terms.
**Evidence:** quotes above; all URLs 200 on 2026-09-12 (Appendix B).
**Why it matters:** the FAQ is the page a prospective borrower reads before posting collateral; it understates the loss mechanism that the rest of the documentation is built around. The docs' own arithmetic makes the case sharper: at maximum 50% LTV with an 8.8% buffer (NVDA), the first liquidation trigger arrives after roughly a **15% collateral drawdown** (`1 − 0.50/0.588`), not after the "2× collateral buffer" the collateral page advertises.

---

### V-04 — Three different loss waterfalls and two different lender yield targets are published

**Severity:** High (lender capital at risk; conflicting claims).
**Action:** Read `/docs/loss-waterfall`, `/docs/lending-tranches`, `/docs/who`, `/docs/what-lenders-should-know`, `/terms` §7.3 and §9.4.

**Observed.**

| Source | Published waterfall |
|---|---|
| `/docs/loss-waterfall` | `1. Insurance Fund (First-Loss) → 2. Junior Tranche (Second Layer) → 3. Senior Tranche (Last Resort)` |
| `/terms` §9.4 | `Insurance Fund, then Junior Tranche, then Protocol Treasury, then Senior Tranche` |
| `/docs/who` | `a multi-layer waterfall (insurance fund, then treasury, then pool socialization only as a last resort)` |

And the yield targets:

| Source | Senior | Junior |
|---|---|---|
| `/docs/lending-tranches`, `/docs/getting-started`, `/docs/what` | `~9%` (7% priority + 25% of excess) | `~32%` ("roughly 32.8%" in the worked example) |
| `/terms` §7.3 | `approximately 8.67%` | `approximately 24% to 27% net` |
| `/docs/who` | — | `The blended target is above 10% APY` |

The docs' worked tranche example is arithmetically sound and reconciles with the ~9%/32.8% figures ($10m pool, $30k weekly gross premium, 20% protocol fee → $11,400 Senior priority → $12,600 excess split 25/75). The Terms disagree with the docs, not with arithmetic.
**Also observed:** `/docs/lending-tranches` asserts *"Neither tranche subsidizes the other"*, while `/docs/settlement-flow` and `/docs/loss-waterfall` describe the Insurance Fund surplus topping up a Senior shortfall in low-premium weeks, and `/docs/what-lenders-should-know` claims *"Neither tranche is directly exposed to individual borrower default"* even though the Insurance Fund exists precisely because assignment losses can exceed premium.
**Expected:** one waterfall, one yield-target pair, with the shortfall top-up rule stated on the tranche page that promises no cross-subsidy.
**Evidence:** quotes above; `/docs/loss-waterfall` open-fragment offsets 7,011 / 7,745 / 7,827 (SHA-1 `2ba4d7fee9422bc34d13aa5663f296fb81569245`).
**Why it matters:** the order of loss absorption and the size of the Junior buffer determine what a lender is being paid for; three versions of the answer on three official pages means no reader can price the tranche.

---

### V-05 — Terms exclude U.S. persons (Regulation S) while the docs are written for U.S. taxpayers

**Severity:** High (eligibility).
**Action:** Read `/terms` §1.2, §1.2.1, §2.1(h), §5.2, §9; `/docs/who`, `/docs/faqs`, `/docs/why`; and the listing (`region: Global`).

**Observed.**
- `/terms` §1.2: *"spAssets are tokenized representations of US-listed equity securities. **They are securities.** … offered and sold outside the United States to non-U.S. persons … Accordingly, spAssets are **not offered, sold, or otherwise made available to U.S. persons** (as defined in Regulation S)."* §2.1(h) has the user represent they are *"not for distribution, resale, or transfer to any U.S. person or within the United States"*.
- `/docs/who` sells the product to *"a high-conviction position in something like NVDA, GOOG, or AAPL"* holders who *"do not want to sell… Selling means realizing capital gains and writing **the IRS** a check"*; `/docs/why` benchmarks *"US Retail Margin: 8–13%"*; `/docs/risks-disclaimers` discusses *SIPC protection limits*; `/docs/faqs` asks *"Can I use this if I am not a US person? **Yes**, subject to KYC…"* — phrasing that implies U.S. persons are the default user.
- The bounty listing sets `region: Global`; the marketing site says `Access: KYC global`.

**Expected:** a single eligibility statement consistent between docs and Terms, surfaced before a user connects a wallet.
**Evidence:** `/terms` (200, 44,162 B, SHA-1 `b9746b06bacaa0edd8295a52cc972245e957589e`) and `/docs/who` (200, 15,122 B), fetched 2026-09-12.
**Why it matters:** the docs' personas, tax section, and margin comparison all assume a U.S. taxable user, while the binding document excludes exactly that user from acquiring the token that the docs tell them to buy. For a securities product this is the first question a reviewer will ask, and it is not answerable from the public surface.

---

### V-06 — KYC enforcement is described as a "transfer hook"; the deployed open-source program is a freeze/thaw allow-list with permissionless freeze

**Severity:** Medium-High (compliance mechanism + undisclosed freeze power).
**Action:** Compared `/docs/security-and-compliance`, `/docs/getting-started`, `llms.txt` and the listing text against the deployed program's public source and instruction set.

**Observed.**
- Docs: *"spAssets use Solana's Token-2022 standard with **a transfer hook that enforces wallet-level KYC**. Tokens cannot move to non-verified wallets."* The same sentence is repeated in `llms.txt`.
- `github.com/SpoutFinance/token-acl` (unmodified fork of `solana-foundation/token-acl`) declares `declare_id!("TACLkU6CiCdkQN2MjoyDkVg2yAH9zkxiHDsiztQ52TP")` — **byte-identical to the `tokenAcl` program ID in the beta client bundle** — and its README states: *"Token ACL provides a novel mechanism for permissioned tokens using Token22's **Default Account State extension and a delegated freeze authority**"*, explicitly implemented from SRFC-37, whose summary reads: *"permissioned tokens without the drawbacks of the existing solutions … an allow/block listing smart contract with **delegated freezing authority**"* and which argues *against* the transfer-hook route.
- The instruction set is `CreateConfig, DeleteConfig, Freeze, FreezePermissionless, FreezePermissionlessIdempotent, SetAuthority, SetGatingProgram, Thaw, ThawPermissionless, ThawPermissionlessIdempotent, TogglePermissionlessInstructions` — a freeze/thaw ACL, with **permissionless** freeze and thaw paths and an authority-switchable toggle.
- The beta deploys a **separate `freezeRouter`** program (`routARWktuwebKa7YrWrqJrCYsinGRFzsTuzHtPwgfn`, executable on devnet) alongside `tokenAcl` — consistent with delegated-freeze routing, not with a hook-only design.
- No page in the docs explains: who can freeze an account, what happens to collateral or an open loan if a wallet is frozen or un-verified mid-cycle, whether a wallet can be blocked after borrowing, or what the "gating program" evaluates.

**Expected:** the docs describe the mechanism that is actually deployed, plus the freeze/thaw lifecycle as it affects a live position.
**Evidence:** `program/src/lib.rs` (raw fetch), README quoted above, `srfc37.md`, deployed ID match (Appendix A.5); beta bundle `PROGRAM_IDS` (Appendix A.4).
**Why it matters:** a transfer hook rejects transfers; a delegated freeze authority can freeze a holding. Those two designs carry different user risks — "your token cannot be sent to an unverified wallet" is not the same statement as "your token account can be frozen by an authority", and a frozen collateral token inside a live loan is a state the docs never address.

---

### V-07 — Lending and Points are described as live in the docs and beta article; the beta has no lending or points route

**Severity:** Medium (expectation management; documentation vs deployed reality).
**Action:** Re-fetched the listing JSON, the beta routes, the Aug-24 beta article, `/docs/getting-started` Step 4, `/docs/points`, `/docs/referrals`; scanned the beta JS for any points surface.

**Observed.**
- Listing (08:18:22Z): *"the platform currently features active borrowing flows (**with lending market rolling out soon**)"*.
- Beta routes: `/` 200, `/buy` 200, `/borrow` 200, `/portfolio` 200, `/earn` 200 — **`/lend` 404, `/points` 404** (both 2026-09-12T08:10–08:13Z).
- `/learn/introducing-spout-finance-beta-on-solana-testnet`: *"For the first time, users can explore Spout's full lending ecosystem, including buying tokenized US equities, borrowing against them at 0% APR without selling, and **lending stablecoins through Spout's lending vaults to earn yield**."*
- `/docs/getting-started`: *"Step 4: Lend (Optional) … Choose Senior for lower risk and ~9% APY, or Junior for first-loss exposure and ~32% APY. **Distributions arrive every Monday.**"*; `/docs/points`: *"Points accrue continuously … **The rate is published in the app**"*.
- Beta client bundle: the strings `points` and `Points` occur **0 times** in 814,059 characters of JS (case-sensitive); `lend` occurs 11 times, all inside unrelated React internals (`scrollend`, event-listener names, etc.).

**Expected:** either the app has the routes and surfaces the docs promise, or the docs and the beta article state the deployment status per surface.
**Evidence:** Appendix A.3 (route status), A.4 (bundle string counts); article and docs quotes above.
**Why it matters:** points and referrals are the retention mechanics the docs market; lending is the yield side of the economics. A user following the documentation lands on 404s, and the only public statement of status (the listing) says the opposite of the docs.

---

### V-08 — No per-asset liquidation threshold, liquidation fee, or cadence is published; the cadence table contradicts the cycle doc

**Severity:** Medium (a borrower cannot compute their own liquidation price).
**Action:** Read `/docs/supported-collateral`, `/docs/liquidation-example`, `/docs/tuned-per-asset`, `/docs/health-factor`, `/terms` §7.2/§9.3/§10.

**Observed.**
- `/docs/supported-collateral` publishes a table of 11 assets with `Max LTV 50%` and `Cycle: Weekly` for **all eleven**; the liquidation threshold is described only qualitatively (*"with enough buffer to absorb normal daily moves"*).
- `/docs/tuned-per-asset`: *"most assets run on a weekly cadence, **a few on biweekly**"*; `/terms` §7.2: *"Cycles are weekly or biweekly depending on the asset."*
- `/docs/liquidation-example` gives NVDA a `58.8%` line and an `8.8%` fee; `/docs/liquidation` says buffers run *"roughly 4% … to about 12.5%"*; the Terms say *"7.5% to 20%"*. No table of per-asset thresholds or fees exists on any fetched page.
- `/docs/supported-collateral` also claims *"The 50% LTV means every position has a 2x collateral buffer from day one"*, using "buffer" in a different sense from `/docs/liquidation`, where "buffer" means the threshold minus 50%.
- `/docs/tuned-per-asset`: *"The choice is published in the app for every supported asset"* — the same app whose `/points` and `/lend` routes are 404 and whose bundle has no such parameter table visible in the served HTML.

**Expected:** a per-asset parameter table (max LTV, liquidation threshold, liquidation fee, cadence, supported stablecoin) on the collateral page, mirroring what the engine enforces.
**Evidence:** quotes above; all pages 200 on 2026-09-12.
**Why it matters:** the single most decision-relevant number for a leveraged borrower — the price at which their collateral is sold — is not published. Combined with the docs' "notify you well in advance" promise, a borrower has neither the number nor a reliable warning.

---

### V-09 — Beta gate is a public PostgREST RPC with a client-embedded key and no visible rate limiting; an access counter RPC is exposed

**Severity:** Medium (abuse surface; assessment only — nothing was called).
**Action:** Static read of the served beta JS chunks. **No request was sent to any API endpoint**; the finding is derived from the client code path only.

**Observed.** The gate component (`/rest/v1/rpc/…` client) contains:

```js
let h="spout-gate", p="https://<project>.supabase.co", f="<redacted-jwt>";
async function m(e,t){ … fetch(`${p}/rest/v1/rpc/redeem_beta_code`,{method:"POST",
  headers:{apikey:f,authorization:`Bearer ${f}`,"content-type":"application/json"},
  body:JSON.stringify({p_email:e.trim(),p_code:t.trim()})}); … }
async function x(){ … `${p}/rest/v1/rpc/access_count` … }
```

- The embedded JWT's `role` claim is `anon` (the standard public client key — no `service_role` key is exposed; confirmed by decoding the `role` claim only).
- The gate therefore calls two unauthenticated PostgREST RPCs from the browser: `redeem_beta_code(p_email, p_code)` and `access_count()`. The client shows no CAPTCHA, no exponential back-off, and no lockout logic; the only failure taxonomy in the client is `"That code isn't valid."` / `"Something went wrong. Try again."`.
- `p_email` indicates the code is bound to the email it was issued for — not stated in the listing or anywhere public.
- `access_count()` returns the number of granted accesses, callable by anyone holding the client key.

**Expected:** server-side attempt throttling on the redemption RPC, a generic response that does not distinguish "wrong code" from "already redeemed", and no business-metric RPC reachable from an anonymous client.
**Evidence:** the code above, redacted; the full chunk is `/ _next/static/chunks/2m21yu49gxn32.js` (53,112 B, served 2026-09-11T07:05:15Z per `Date`).
**Why it matters:** a gated beta whose gate is a public RPC is only as strong as its server-side throttling, and the public client advertises the exact endpoint and payload shape. The redemption path also silently doubles as a business-metrics leak. **What is not claimed here:** no attempt was made to redeem, enumerate, or rate-test the endpoint; the throttling behaviour is untested (see `H-02`).

---

### V-10 — Audit claims are unbacked for the protocol itself; the only published report covers an upstream library

**Severity:** Medium (trust artifacts).
**Action:** Grepped all 80 fetched documents for "audit"; inspected `/docs/risks-disclaimers`, `/terms` §9.5, `/privacy` §11.1, `/testnet-terms`; listed both Spout GitHub orgs; downloaded and read the audit PDF found in the fork; resolved fork provenance.

**Observed.**
- `/docs/risks-disclaimers`: *"While the protocol has been audited, no audit eliminates all risk."* — no auditor, date, scope, or link.
- `/terms` §9.5: *"The Company has **engaged Halborn**, a blockchain security firm, **to audit** the Protocol's smart contracts."* (engagement, not completion).
- `/privacy` §11.1: *"Smart contract security audits by Halborn."* (stated as completed).
- The only audit artifact located on the public surface: `SpoutFinance/token-acl/audits/2025-accretion-solana-token-acl-audit-A25SFR2.pdf` (152,318 B, 10 pages), whose first page reads *"Provided by Accretion Labs Pte Ltd. for **Solana Foundation** … security assessment of **Token ACL** … ProgramID: TACLkU6CiCdkQN2MjoyDkVg2yAH9zkxiHDsiztQ52TP"*, timeline *09 Oct → 17 Nov → **19 Jan** (Project Completion)*, findings *"5 security findings: 1 high, 2 medium, and 2 low … all findings were promptly fixed"*. The PDF is inherited from the upstream repository (`solana-foundation/token-acl`).
- No report, scope statement, or remediation summary exists for `vault`, `orders`, `onchainId`, or `freezeRouter` — the programs that hold collateral, match orders, and route freezes.
- `/testnet-terms` itself describes the testnet as *"unaudited or only partially audited"*.

**Expected:** an "Audits & security" page with one row per program: auditor, date, scope, report link, and whether the deployed binary corresponds to the audited revision.
**Evidence:** quotes above; GitHub API listing of `token-acl/audits`; PDF text (Appendix A.6).
**Why it matters:** the docs assert an audit while the legal pages name a firm in two different tenses and the only published report covers a *dependency*, not the protocol. For a product whose pitch is "real shares, real custody, regulated broker", the audit trail is part of the product, and its current state is unverifiable from the outside.

---

### V-11 — No program-address disclosure anywhere; all six order-flow programs are upgradeable by five undisclosed authorities

**Severity:** Medium (user safety at signature time).
**Action:** Read-only devnet RPC for the six program accounts and their ProgramData accounts; grep of all fetched `spout.finance` documents for those addresses; `getSignaturesForAddress` for activity.

**Observed.**

| Role | Address | Executable | Upgrade authority | Last deploy slot |
|---|---|---|---|---|
| vault | `spvaDgABYdpFKyatqo4Jr3nfwvVgWF5BbFxKFkzN3Am` | true | `7N31cE8BRTpyAVDeczkutP4EnGdQJLSQm4q3SJ6aYWEp` | 496,847,256 |
| orders | `SPoRXgsB4gWZmWPwyndoRWQrmZXKUc7o7oPMdkkGRcG` | true | `7N31cE8BRTpyAVDeczkutP4EnGdQJLSQm4q3SJ6aYWEp` | 496,847,055 |
| onchainId | `SKYCVrkX3mQaHwZcLrUtuvzii43kma7kBUim5MaQm6k` | true | `BD29wQ5Tj7b1MEFqquRxASsTqoN38oCrjxpU4riTZx7C` | 471,213,774 |
| tokenAcl | `TACLkU6CiCdkQN2MjoyDkVg2yAH9zkxiHDsiztQ52TP` | true | `Danxdge6gGbkHTw3qPxdQH1epq6KoyDU8yumxsWrHRjg` | 493,070,604 |
| freezeRouter | `routARWktuwebKa7YrWrqJrCYsinGRFzsTuzHtPwgfn` | true | `Ho7bjZdiDazBh1DjB8XuKVWmxvhf8YwYBD3CdJJeFM3M` | 483,515,088 |
| stork | `stork1JUZMKYgjNagHiK2KdMmb42iTnYe9bYUCDUk8n` | true | `ECAM9u3xtSY2LZ1bsHRnx8PFWh4B7WVL1icNrk9MpZ8K` | 410,333,097 |

- All six are owned by `BPFLoaderUpgradeab1e…` (upgradeable, not finalised); five distinct authorities; `vault` and `orders` share one.
- At 08:14:15Z the chain was at slot 497,094,018, so `vault` and `orders` were (re)deployed ≈250k slots earlier — roughly **one day** before this report at ~0.4 s/slot (slot timing is an estimate; the deploy slot is exact).
- All six programs have recent signatures (`getSignaturesForAddress` limit 25 returned 25 each; latest activity across the six spans 2026-09-11T17:33:21Z – 2026-09-12T08:14:00Z; `stork`'s most recent update was 14 minutes before the RPC snapshot), i.e. the beta is actively transacting.
- **None of these six addresses appears anywhere on `spout.finance`** — not in the docs, `/about`, `/terms`, `/privacy`, `llms.txt`, or `llms-full.txt`. They are discoverable only by reading the shipped JS.
- The bundle also references `KNOWN.alpacaOwner = 7YBM7UQitFS9rJR2YEfnXmGEJREfstKfRBjZRRyatqo2` (no devnet account exists at that address) and `KNOWN.alpacaUsdcAta` (exists, 0 USDC), and `KNOWN.usdcMint` = the devnet USDC mint `4zMMC…ncDU` (classic SPL Token, 6 decimals).

**Expected:** a published program registry (role → address → authority → audit status) and a wallet-approval screen that names the program being called.
**Evidence:** Appendix A.7 (RPC commands) and Appendix C (full account data).
**Why it matters:** users sign transactions against six interacting programs that can be mutated by undisclosed authorities, and the public documentation gives them no way to check what they are signing. The docs' own recommendation-adjacent gap (`H-10`) is that the wallet screen is the only place a user can see the program.

---

### V-12 — No supported-stablecoin list in the docs; the Terms name USDC/USDT/USD1, the beta client references only devnet USDC

**Severity:** Medium (deposit/repay availability).
**Action:** Text search of all 40 `/docs/*` pages for stablecoin names; read `/terms` §7.2/§7.3/§9.9; string search of the beta bundle.

**Observed.**
- `/docs/stablecoin-choices`: *"Spout supports multiple stablecoins. All are pooled into the same liquidity layer at the protocol level and earn the same return."* — no list.
- `/docs/faqs`: *"Spout supports multiple stablecoins on both the lender side and the borrow side. You can mix and match."* — no list.
- Across all 40 `/docs/*` pages the strings `USDC`, `USDT`, `USD1`, `USDe`, `PYUSD` occur **0 times**. The only public list is `/terms` §7.2/§7.3/§9.9: *"borrow stablecoins (USDC, USDT, or USD1)"*, *"You may deposit stablecoins (USDC, USDT, or USD1)"*, *"The Protocol accepts USDC, USDT, and USD1."*
- Beta client bundle: `USDC` occurs 6 times, `USDT` 0, `USD1` 0, and the only mint address present is devnet USDC `4zMMC…ncDU`.
- `USD1` appears nowhere else on the public site; `/docs/risks-disclaimers` discusses issuer risk generically.

**Expected:** the stablecoin page names the supported set, the network each is supported on, and any per-stablecoin limits.
**Evidence:** quotes above; `/docs/stablecoin-choices` (200, 7,049 B) and `/terms` (200, 44,162 B) fetched 2026-09-12.
**Why it matters:** "repay any time, in any supported stablecoin" is only actionable if the set is published; the beta's advertised multi-stablecoin support is a Terms-only statement, and the deployed client points at a single devnet mint (consistent with a one-stablecoin beta, inconsistent with the docs).

---

### V-13 — Docs step 1 sends users to `app.spout.finance`, which returns HTTP 522 (reproduced 3×)

**Severity:** Low (unless permanent — see below).
**Action:** Fetched `app.spout.finance` three times across 25 minutes; fetched `/docs/getting-started`; compared with the beta host from the listing.

**Observed.** `GET https://app.spout.finance/` → **522**, Cloudflare error page, `<title>spout.finance | 522: Connection timed out</title>`, `server: cloudflare`, `cf-ray: a39d79048a6dce13-SIN`, `Date: Sat, 12 Sep 2026 08:17:14 GMT` (earlier attempts 07:52:05Z and 08:10Z). `/docs/getting-started` step 1 reads: *"**Visit app.spout.finance** and connect a Solana wallet (Phantom, Backpack, or any compatible wallet)."* `https://beta.spout.finance/` returns 200 and is the host named in the bounty listing.
**Expected:** the documented entry point resolves; or the docs name the beta host.
**Evidence:** Appendix A.8.
**Why it matters:** the first instruction of the documented onboarding is a dead end. The 522 is an origin-unreachable error, so it may be an infrastructure state rather than a missing DNS record; it reproduced on every attempt in this window and could not be resolved further without operator information.

---

### V-14 — Sitemap and canonical URLs do not match what the server serves

**Severity:** Low (crawl consistency).
**Action:** Parsed `sitemap.xml` (74 `<loc>` entries), fetched every entry with redirects enabled, and read `link rel="canonical"` / `og:url` from the final documents.

**Observed.** **72 of the 74 sitemap URLs were retrieved through a 301 redirect to a trailing-slash variant** (`/docs/faqs` → `/docs/faqs/`, `/learn` → `/learn/`, `/about` → `/about/`, …). **No sitemap entry uses the trailing-slash form the server actually serves.** The final, served page then declares the **non-slash** URL as canonical and as `og:url`:

```
GET /docs/faqs            -> 301 Location: /docs/faqs/   -> 200
final body:  <link rel="canonical" href="https://spout.finance/docs/faqs">
             <meta property="og:url" content="https://spout.finance/docs/faqs">
```

All 74 sitemap targets do return HTTP 200 after the redirect (the earlier "all 74 return 200" claim is confirmed with that qualification).
**Expected:** sitemap entries, canonical tags and the served URL form agree, with no canonical-to-redirect chain.
**Evidence:** Appendix A.9.
**Why it matters:** every documented URL is a redirect, and every canonical points back at the redirecting form — a self-inflicted crawl-budget and canonicalisation ambiguity on a site whose docs pages are supposed to be the reference material for the product.

---

### V-15 — Beta app has no `robots.txt`, no per-route titles, no meta/OG tags; 404 routes look identical to real pages

**Severity:** Low.
**Action:** Fetched seven beta routes, `robots.txt`, and the page `<head>`s.

**Observed.**
- `https://beta.spout.finance/robots.txt` → **404**.
- Every route returns `<title>Buy | Spout Finance</title>` — including `/earn`, `/portfolio` and the two 404 routes `/lend` and `/points` — and contains **no** `meta name="description"`, no `og:*`, no `twitter:*`, no canonical link.
- The `/points` 404 body is 13,007 B (the full app shell) and does not contain the text "Not Found" (client-side routing decides the view), so a crawler sees an HTTP 404 whose markup is identical to the working routes.
- Contrast: the marketing site carries per-page titles and full OG/Twitter blocks — but **48 of 74 pages reuse the generic homepage `twitter:title`** (`spout finance — Borrow at 0% interest`), so docs links shared on X/Slack unfurl with homepage copy.

**Expected:** per-route titles and descriptions; a real 404 document; robots directives for a gated app.
**Evidence:** Appendix A.3, A.10.
**Why it matters:** the gated beta is the product; nobody can tell from the outside which route they are on, link previews for the docs are all identical, and 404s are indistinguishable from pages.

---

### V-16 — `/docs/why` comparison grid is mis-paired and ends in an empty cell

**Severity:** Low.
**Action:** Parsed the served markup of the "Traditional vs Spout" block.

**Observed.** The block is a 2-column CSS grid with 10 cells (2 headers + 8 body cells). The body cells in document order are:

```
Traditional column:              Spout column:
"US Retail Margin: 8–13%"        "Borrow Interest: 0%"
"Emerging Markets: Up to 30–50%" "Minimum: No floor"
"Min Balance: High"              "Access: KYC global"
"Access: Gated"                  (empty cell)
```

The right column is therefore offset by one row after the first row: "Emerging Markets: Up to 30–50%" is rendered beside "Minimum: No floor", "Min Balance: High" beside "Access: KYC global", and Spout's access row is empty.
**Expected:** paired rows for each dimension (rate, minimum, access), 8 filled cells.
**Evidence:** raw markup quoted in Appendix A.11.
**Why it matters:** this is the page that argues the product's core economic claim (that margin borrowing costs 8–13% and Spout costs 0%). A visibly broken comparison table in that argument undercuts the claim.

---

### V-17 — Accessibility and i18n gaps

**Severity:** Low.
**Action:** Parsed `alt` attributes, control names, heading sequences, `lang`, and `hreflang` across the fetched pages.

**Observed.**
- Heading-level jumps on **7 docs pages** (`h1 → h3` sequences; e.g. `/docs/insurance-fund`, `/docs/liquidation-example`, `/docs/getting-started`, `/docs/withdrawals`, `/docs/security-and-compliance`, `/docs/oracles`, `/docs/risks-disclaimers`).
- `/docs/introduction` carries 2 images with `alt=""`; all other pages' images have alt text and no page has an image missing the attribute entirely.
- **0 `hreflang` tags** and a single `lang="en"` on every page (74 pages), while JSON-LD on the same documents declares `"inLanguage":"en-US"` — a mismatch with the `lang="en"` attribute.
- No locale variants, no language switcher, no localised FAQ, despite `KYC global` positioning and a global bounty region.
- Positive: the 14 FAQ accordion controls carry accessible names; no unnamed buttons were found; the beta gate CSS honours `@media (prefers-reduced-motion: reduce)`.

**Expected:** monotone heading levels; no empty-`alt` content images; `lang`/JSON-LD agreement; at least a stated language policy for a global KYC product.
**Evidence:** Appendix A.12.
**Why it matters:** the docs are the only reference material for a leveraged product; heading structure and language metadata are the cheapest levers on how well that material is machine-readable and navigable.

---

## 3. Not reproduced / limitation register

| Item | Status | Reason |
|---|---|---|
| Any in-app flow (KYC, code redemption, buy, lock, borrow, repay, withdraw, points, referrals) | **NOT TESTED** | Beta code never obtained; listing is `HUMAN_ONLY`; task constraint: no sign-up, no messages, no beta interaction |
| `KYC_MOCKED` value on the deployed beta | **NOT DETERMINED** | The bundle computes it from a build-time env var (`"on" === NEXT_PUBLIC_MOCK_KYC`); the literal is not inlined in the served chunks |
| `/api/kyc/status`, `/api/kyc/session`, `/api/kyc/onboard` behaviour | **NOT RE-TESTED** | Deliberately not touched this pass (no interaction with auth endpoints) |
| `redeem_beta_code` throttling / lockout behaviour | **NOT TESTED** | Sending requests to the gate RPC was out of scope; assessment is static only (`V-09`) |
| Whether `app.spout.finance` is permanently retired or temporarily unhealthy | **UNRESOLVED** | 522 on all three attempts in a 25-minute window; only the operator can distinguish a retired origin from an outage |
| Whether the `$1`/`$2` corruption ships to production/mainnet surfaces | **NOT DETERMINED** | Only public beta/devnet surfaces were examined |
| Third-party source of the `stork` devnet program (official Stork deployment vs Spout deployment) | **NOT CONFIRMED** | No public contract-address page could be reached for comparison; the program is executable, active, and controlled by an undisclosed upgrade authority (`V-11`) |

## 4. Hypotheses — in-app flows, untestable without the beta code

Each row states the test that would convert it into a verified finding; the "expected evidence" column is what the eventual report should carry.

| ID | Hypothesis | Test that would confirm | Evidence to capture |
|---|---|---|---|
| H-01 | KYC is mocked or unavailable on this deployment, yet Path A (buy) presents it as a live gate | Open the buy path with a fresh wallet; inspect the KYC step's behaviour and the client's `KYC_MOCKED` branch (`"Verification is not available on this deployment."`) | Screenshots + literal strings + network trace |
| H-02 | Code entry gives no way to distinguish malformed / expired / already-redeemed / email-mismatched codes | Submit five code classes (blank, wrong format, valid-but-unissued, issued-to-another-email, previously redeemed) and time 10 rapid attempts | Literal responses, timings, any lockout |
| H-03 | Minimum-order boundaries (`MIN_BUY_ORDER_USDC=2`, `MIN_SELL_ORDER_USDC=1`) surface as generic errors | Enter 0, 0.99, 1, 1.01, 1.99, 2, 2.01 and balance-exactly-at-minimum | Screenshots + validation text |
| H-04 | Health-factor UI offers no pre-trade "what-if" drawdown, while the docs promise advance warning and the Terms allow liquidation without notice | Borrow at max LTV; compare the displayed HF with `(collateral × threshold) ÷ debt`; look for a liquidation-price display | Screenshot + arithmetic + any alert |
| H-05 | Auto-Roll default and the post-repayment collateral cooldown (length never published) are not surfaced as status/timer | Repay in full, watch unlock timing, look for a countdown | Screenshots + timestamps |
| H-06 | Dividend handling on **locked** collateral is undefined in practice: the Terms say dividends flow to spAsset holders, but locked spAssets sit in a vault — payer, timing, and currency are unspecified | Hold a dividend-paying name across an ex-date inside a locked position | Statement/credit record + UI entry |
| H-07 | Redemption of spAssets for the underlying (Terms §7.1) has no documented or discoverable in-app path — the docs describe only buy/sell at 0.20% | Attempt to redeem a spAsset for the underlying; attempt a sell to a third-party wallet under the KYC ACL | Screenshots + tx signatures |
| H-08 | Points rate and referral tiers are not published anywhere reachable, contradicting `/docs/points` and `/docs/referrals` | Search the app for a points rate; measure accrual per action | Screenshots + accrual table |
| H-09 | Multi-stablecoin support does not exist in the beta | Attempt a deposit/repay with a second stablecoin from the Terms list | Screenshots + error text |
| H-10 | The wallet approval screen does not name which of the six programs is being called | Inspect approval screens for buy / lock / borrow / repay on a hardware wallet | Screenshots of each approval |

## 5. Functional gaps and feature proposals (each tied to an observed gap)

1. **Single source of truth for fees and parameters** (`V-01`). Generate the fee table in the docs from the same configuration the app uses, and add a CI assertion that `/terms` §8.1 and `/docs/fee-structure` cannot diverge. Include the idle-routing fee on the lending page that advertises the base yield.
2. **Pre-signature fee and liquidation preview in-app** (`V-01`, `V-03`). Before a borrow is signed, show: liquidation price for this asset, the fee that would be charged, and the resulting share count after an assignment. Make the numbers come from the same table as the docs.
3. **Per-asset risk parameter table** (`V-08`). Publish `{asset, max LTV, liquidation threshold, liquidation fee, cycle cadence, supported stablecoins}` on `/docs/supported-collateral`, and link it from every liquidation page.
4. **"What you can lose" disclosure rewrite** (`V-03`, `V-05`). Replace the FAQ's "only through assignment" answer with a two-path answer and a worked drawdown example using the docs' own NVDA numbers, and state the eligible-jurisdiction position in the same block.
5. **Freeze / ACL lifecycle documentation and status surface** (`V-06`). Document who can freeze, what is evaluated by the gating program, what happens to collateral and an open loan if a wallet is frozen or unverified, and show the account's ACL state in-app.
6. **Program registry + approval-screen disclosure** (`V-11`). Publish role → address → upgrade authority → last deploy slot → audit link, and render the program name in the wallet approval request.
7. **Audit and security status page** (`V-10`). One row per program with auditor, date, scope, remediation and the deployed-vs-audited revision mapping; reconcile the Halborn statements in the Terms and Privacy with what is published.
8. **HTML generation fix + regression gate** (`V-02`). Escape `$` in the content pipeline (`String.replace` replacement strings must be functions or `$` doubled), then add a CI diff of served HTML against `llms-full.txt`/JSON-LD that fails on `<div id="root">` inside text nodes, on `</div>` followed by a digit, and on more than one `name="description"`.
9. **Agent/LLM surface completeness** (`V-02`, `V-07`). `llms.txt` links 0 docs pages and 52 article links; `llms-full.txt` contains the articles only. Include `/docs/*` (mechanics, fees, liquidation) in both, with the same clean numbers the JSON-LD already carries.
10. **Beta app metadata and error pages** (`V-15`). Per-route titles/descriptions, OG tags, a `robots.txt`, and a real 404 document.
11. **URL canonicalisation** (`V-14`). Decide slash or no-slash, serve it without a redirect, and align sitemap, canonical, and `og:url`.
12. **Documentation consistency gate** (`V-04`, `V-08`). A lint that fails when the same quantity (waterfall order, yield target, buffer range, cadence) is stated differently in two documents.
13. **Stablecoin support matrix and redemption path documentation** (`V-12`, `H-07`). Name the set, the network, and the mint/redeem route including the Terms' "underlying or stablecoin equivalent" option.
14. **Accessibility/i18n pass** (`V-17`). Heading levels, the two empty-`alt` images on `/docs/introduction`, `lang`/JSON-LD alignment, and a stated language policy.
15. **Fix the `/docs/why` comparison table** (`V-16`).

## 6. DeFi mechanics analysis — documented vs inferable

**Separation rule:** *Documented* = stated in a fetched public page (quoted). *Inferable* = arithmetic or reasoning performed here from documented inputs; labelled as such.

### 6.1 LTV, liquidation threshold and the real distance to liquidation

- **Documented:** flat 50% maximum LTV for all 11 launch assets (`/docs/supported-collateral`); per-asset liquidation threshold above 50% (`/docs/health-factor`, `/docs/liquidation`); `HF = (collateral value × liquidation threshold) ÷ debt`, `HF = 1.00` = trigger (`/docs/health-factor`); NVDA line at 58.8% LTV with an 8.8% cushion (`/docs/liquidation-example`); liquidation fee = the same buffer (`/docs/liquidation`, `/docs/fee-structure`); Terms state a 7.5%–20% buffer range.
- **Inferable (arithmetic, from the documented formula):** at maximum LTV the collateral value at which `HF = 1` is `50% ÷ threshold` of the opening value. For the documented NVDA case that is `0.50 ÷ 0.588 = 0.850` — a **~15% price drawdown** triggers the first partial liquidation. Across the two published buffer ranges the first-trigger drawdown runs from **7.4%** (54% threshold, docs' minimum) to **28.6%** (70% threshold, Terms' maximum). Note that `/docs/supported-collateral` calls the 50% LTV a "2x collateral buffer", which reads as protection against a 50% drawdown; the actual first trigger is far earlier.
- **Inferable:** the liquidation fee is defined against a maximum-LTV borrower ("the gap between the 50% you borrowed at and the LTV where liquidation triggers"). For a borrower at 25% LTV liquidated at a 58.8% threshold, the fee is still denominated on the 8.8% buffer, not on the risk actually run. The docs do not state the fee's base (notional sold vs buffer percentage), and `/docs/liquidation-example` applies it to the collateral sold.
- **Not documented:** which price is used for the collateral mark in the HF (mid, last trade, Stork pull value at execution time), whether the HF shown in the app is computed pre- or post-fee, and whether the liquidation threshold moves with the option cycle.

### 6.2 Oracle source, freshness and the off-hours gap

- **Documented:** Stork is the primary price feed, described as a pull oracle with signed updates (`/docs/oracles`); the Terms add that the **Proof of Reserve mechanism is also provided by Stork**, i.e. one vendor covers both price and reserve attestation (`/terms` §7.1); stale or unavailable feed **pauses new borrows and liquidations** for the affected asset (`/docs/oracles`); single-tick moves beyond an undefined "defined threshold" trigger a **confirmation check** before liquidation; prices update "in real time during US market hours and at reduced frequency during off-hours" (`/docs/oracles`).
- **Not documented:** the numeric staleness bound, the deviation threshold, the confirmation-check depth, the maximum acceptable pull age at execution time, or what happens to an in-flight borrow if the feed pauses between quote and submit. Three "defined/roughly/sub-second" qualitative statements, zero numbers.
- **Inferable:** off-hours "reduced frequency" plus equities that only trade in sessions means an overnight/weekend gap is marked on the **first post-open print**; combined with `/terms` §9.3 ("Liquidation can occur without prior notice"), a borrower's practical liquidation window is the first seconds after the open. A weekend risk notice is a product requirement this design creates and the docs do not mention.
- **Deployment evidence (devnet):** the client ships `MOCK_ORACLE=false`, `DEFAULT_ORACLE_SOURCE=0`, `STORK_PRICE_DECIMALS=18`; the `stork` program is executable and active on devnet with an undisclosed upgrade authority (`V-11`).

### 6.3 Liquidation waterfall — and what it actually pays for

- **Documented:** three incompatible orderings (`V-04`). Only the docs version and the Terms version agree that the Insurance Fund is first-loss; they disagree on where the Treasury sits and on whether Senior or socialisation is last.
- **Documented:** the Insurance Fund is seeded at launch (`$50k` … target 2% of pool value, i.e. `$200,000` at a `$10m` pool — both figures are the ones the `$`-bug destroys in the served HTML), funded from the 20% protocol fee, and the docs claim it "absorbs the worst observed weekly outcomes" in "multi-year backtests" with no published data (`/docs/loss-waterfall`, `/docs/faqs`).
- **Documented but incomplete:** the liquidation fee's destination is described as "with a slice going to the Insurance Fund" (`/docs/fee-structure`); the redistribution of the remainder is never stated. The idle-routing fee (7%, Terms only) is never reconciled with the docs' "Layer 1: base yield" claim.
- **Inferable:** because the borrower position is non-recourse (`/terms` §7.2, `/docs/faqs`), any shortfall between debt and liquidation proceeds lands in the waterfall. With a 50% LTV, a partial-liquidation engine and a ~15% first trigger, the design is over-collateralised for continuous markets; the uncovered case is a gap (halt, earnings, single-print crash) where liquidation cannot execute at the mark — precisely the case the Insurance Fund and Junior tranche exist to absorb, and precisely the case the docs claim is bounded.

### 6.4 Fee model and break-even

- **Documented (docs):** 0% interest; 0.20% buy/sell; 0.20% pool withdrawal; 0–3% instant-exit haircut; 20% of gross premium; liquidation fee 4–12.5%.
- **Documented (Terms):** 0.25% mint/redeem; **1%** withdrawal "on borrowing and lending withdrawals"; liquidation fee 7.5–20%; **~7% idle-routing fee** on yield from idle capital; the 0–3% haircut is "a price adjustment … not a fee".
- **Inferable:** round-trip cost of a buy-and-sell position is 0.40% (docs) or 0.50% (Terms) before any withdrawal fee; adding the Terms' 1% withdrawal on a 50%-LTV position means a borrower who exits the position pays ~1% of the borrowed principal plus the sale fee. Against an 8.9%–32% premium yield, the fee divergence matters less than the divergence in what happens when the strategy misbehaves: a Junior lender at the Terms' 24–27% is being asked to hold first-loss risk for ~7 percentage points less than the docs advertise.
- **Inferable:** the "0% is paid for by capped upside" framing is honestly disclosed in `/docs/what-borrowers-should-know` and `/docs/covered-call-strategy`; the parts that are *not* disclosed are the fee layers above, the fixed 20% protocol cut of gross premium, and the idle-routing skim on the layer lenders are told is "always on".

### 6.5 Covered-call yield funding — does the arithmetic hold?

- **Documented:** pool-level (not per-vault) call writing per asset (`/docs/why-pool-level`); weekly/biweekly cycles with entry Friday at market open; earnings cycles skipped for single names, ETFs exempt (`/docs/borrowing-lifecycle`); strikes set meaningfully out of the money, calibrated per asset and regime (`/docs/strike-selection`, `/docs/tuned-per-asset`); premium justified by the variance risk premium with JEPI/QYLD-style analogues (`/docs/where-the-premium-comes-from`); assignment sells at the strike, proceeds cover debt first, residual auto-rebuys under Auto-Roll (default on) (`/docs/options-assignment`); Monday 09:00 ET settlement (`/docs/settlement-flow`).
- **Re-derived from documented inputs (independent check):** the docs' tranche example reconciles exactly — `$10m` pool (`$8.5m` Senior / `$1.5m` Junior), `$30,000` weekly gross premium → 20% protocol fee `$6,000` → `$24,000` net → Senior priority `$8.5m × 7% ÷ 52 = $11,442` ≈ `$11,400` → `$12,600` excess → 25/75 = `$3,150` / `$9,450` → Senior `$14,550`/week ≈ **8.90% APY**, Junior `$9,450`/week ≈ **32.8% APY**. The internal mechanics are coherent; the published *targets* still disagree across documents (`V-04`).
- **Documented gaps that weaken the model's checkability:** no published premium history, no assignment frequency, no strike distance in money terms, no backtest data, no per-asset volatility calibration, no statement of what the engine does when a week's premium is zero (skip, or accrue Senior's 7% as a liability), and no statement of who owns the option position legally (protocol vs pool) or which venue executes it (Terms name Alpaca Securities LLC as executing broker; the docs never name a venue).
- **Product-level asymmetry worth stating plainly:** the borrower keeps equity upside up to the strike and gives up upside above it, pays a liquidation fee if the position is ever forced-sold, and receives a fixed number of covered-call cycles per year regardless of premium levels; the lender receives a fixed claim on premium but absorbs first-loss after the Insurance Fund. The docs describe both sides, but the two perspectives are never reconciled in one place, and the reader is left to combine four pages (`/docs/who`, `/docs/what-borrowers-should-know`, `/docs/lending-tranches`, `/docs/loss-waterfall`).

### 6.6 Tokenized-equity (spAsset) lifecycle — where the public description is incomplete or inconsistent

| Lifecycle stage | What the public surface says | Gap / inconsistency |
|---|---|---|
| Issuance | Minted 1:1 against shares bought at **Alpaca Securities LLC** (Terms §1.2.1, §7.1); KYC via **Persona** (§5.1); wallet/authentication via **Privy** (§3.1) — none of these providers except the broker are named in the docs | The docs say "a regulated US broker" without naming it; the broker, KYC provider and custody arrangements are disclosed only in the Terms |
| Backing | "1:1 backed … attested onchain via Proof of Reserve" (`/docs/security-and-compliance`, `/docs/what`, `/docs/faqs`); PoR provided by **Stork** (Terms §7.1) | No PoR account address, feed, cadence, or verification instruction is published anywhere — the claim of verifiability has no verifiable artifact on the public surface |
| Permissioning | "Token-2022 with a transfer hook that enforces wallet-level KYC" (docs, `llms.txt`) | The deployed program is a freeze/thaw allow-list with a gating program and permissionless freeze/thaw (`V-06`); `freezeRouter` is undocumented |
| Transfer | Implied restricted to verified wallets | No statement about transfers between two verified wallets, DEX/secondary trading (the Terms mention buying spAssets on "secondary markets", §5.2), or whether the token can be used as collateral elsewhere (composability) |
| Dividends | "Dividends … flow back to spAsset holders (net of any required withholding)", 30% US withholding for non-US persons (`/docs/faqs`, `/docs/tax`, Terms §7.1) | Payer, timing, currency, and — critically — the holder of a **locked** spAsset during a cycle are unspecified (`H-06`) |
| Corporate actions | "The broker handles them at the share level. The protocol reflects them at the spAsset level" (`/docs/faqs`); mergers/Acquisitions "trigger a clean unwind path **documented in the protocol's corporate actions policy**" (`/docs/faqs`) | No corporate-actions policy document exists on the public site — the referenced policy is not published, and no link is given |
| Cycles / assignment | Covered calls written against the pool; assignment sells at the strike; debt first; residual auto-rebuys (Auto-Roll on) or settles in stablecoins (`/docs/options-assignment`) | The effect on share count and cost basis after an assignment + rebuy is never stated; the FAQ's "position is automatically restored" implies the same position |
| Liquidation | Partial sale back to safety; fee = asset buffer (`/docs/liquidation`) | Thresholds unpublished (`V-08`); FAQ says shares can only be lost via assignment (`V-03`) |
| Exit | Buy/sell at 0.20% (docs) or 0.25% (Terms); Terms §7.1 allows redemption "in exchange for the underlying equity or its stablecoin equivalent" | No documented redemption flow, no minimum, no settlement time, no statement of whether redemption burns the token and who receives the shares (`H-07`) |
| Tax | 30% dividend withholding for non-US; premium income not withheld; "reconciliation tooling … on the roadmap" (`/docs/tax`) | `/docs/who` and `/docs/why` market the product on U.S. capital-gains avoidance, while the Terms exclude U.S. persons (`V-05`); the assignment sale and Auto-Roll rebuy are never addressed as taxable events |
| Eligibility | Terms: Reg S, non-U.S. persons only | Docs personas, IRS framing, SIPC discussion, and the FAQ's "if I am not a US person" phrasing imply the opposite (`V-05`) |

## 7. Prioritised recommendations

**P0 — before the public launch (money and risk statements):**
1. Reconcile `/terms` §8.1 with `/docs/fee-structure` on every number, and publish the ~7% idle-routing fee where the base yield is advertised (`V-01`).
2. Fix the `$`-escaping defect in the HTML/meta generation path and add the CI regression gate described in §5.8; re-review every served page for `<div id="root">` inside text and for nested `name="description"` (`V-02`).
3. Rewrite the two risk statements that are contradicted by the protocol's own pages: the FAQ's "only through assignment" and `/docs/what-borrowers-should-know`'s "no new failure mode"; align the notification promise with the Terms (`V-03`).
4. Publish one loss waterfall and one set of yield targets, and state the Senior-shortfall top-up rule on the tranche page that claims no cross-subsidy (`V-04`).
5. State the eligible-jurisdiction position once, in the docs, in the same words as the Terms (`V-05`).

**P1 — before scaling deposits (mechanics transparency):**
6. Publish the per-asset parameter table (threshold, fee, cadence, stablecoins) and a liquidation-price calculator in-app (`V-08`, `V-12`).
7. Document the freeze/thaw ACL lifecycle, including what happens to collateral or a live loan when a wallet is frozen or unverified (`V-06`).
8. Publish a program registry with addresses, authorities and audit links, and surface the program name in the wallet approval flow (`V-10`, `V-11`).
9. Publish the corporate-actions policy that `/docs/faqs` already references, plus dividend handling for locked collateral and the redemption path (`6.6`).
10. Add server-side throttling to the beta-gate RPC and remove business-metric RPCs from the anonymous client surface (`V-09`).

**P2 — polish and discoverability:**
11. Beta app metadata, real 404 documents, `robots.txt` (`V-15`).
12. URL canonicalisation and sitemap alignment (`V-14`).
13. Include `/docs/*` in `llms.txt` / `llms-full.txt` (`V-02`, `V-07`).
14. Fix `/docs/why`'s grid (`V-16`); accessibility and language-metadata pass (`V-17`).
15. Retire or redirect `app.spout.finance`, and make the docs' Step 1 point at the host that works (`V-13`).

---

## Appendix A — exact reproduction commands

Conventions: `UA` = any desktop browser user-agent; all commands are unauthenticated GETs except the RPC checks, which are read-only JSON-RPC. Timestamps below were captured on 2026-09-12 between 07:51Z and 08:19Z.

**A.1 — fee contradiction (V-01)**
```bash
curl -s https://spout.finance/docs/fee-structure | grep -o '0\.20%[^<]*' | head
curl -s https://spout.finance/terms | python -c "import sys,html,re;t=re.sub(r'<[^>]+>',' ',html.unescape(sys.stdin.read()));i=t.find('8. Fees');print(re.sub(r'\s+',' ',t[i:i+700]))"
```
Expected: docs `0.20% (20 bps)` buy/sell and withdrawal; Terms `0.25% (25 basis points) on minting and redeeming`, `1% on borrowing and lending withdrawals`, `7.5% to 20%` liquidation, `Idle Routing Fee: Approximately 7%`.

**A.2 — `$`-corruption (V-02)**
```bash
# a) any page: count injected root fragments (an affected page returns >= 2; one is the legitimate app root)
curl -s https://spout.finance/docs/insurance-fund | grep -o '<div id="root">' | wc -l          # -> 2
curl -s https://spout.finance/docs/lending-tranches | grep -o '<div id="root">' | wc -l        # -> 8
# b) the exact corrupted sentence and its byte offset
python - <<'PY'
import urllib.request
b=urllib.request.urlopen("https://spout.finance/docs/insurance-fund").read()
i=b.find(b'At a ');print(i, b[i:i+95].decode())
PY
# c) nested meta tags on the liquidation page
curl -s https://spout.finance/docs/liquidation-example | grep -c 'name="description"'      # -> 3
curl -s https://spout.finance/docs/liquidation-example | grep -A2 'name="description"'
# d) differential test: the site's own clean copy vs the served HTML
curl -s https://spout.finance/llms-full.txt -o /tmp/llms-full.txt
grep -c '\$1' /tmp/llms-full.txt ; grep -c '\$2' /tmp/llms-full.txt      # 62 / 14, all intact
curl -s https://spout.finance/learn/weekly-roundup-a-3b-week-for-tokenized-stocks \
  | grep -o 'combined <div id="root">\.2 billion'                        # corrupted counterpart
# e) which figures survive: all $3..$9 on the same page are intact
curl -s https://spout.finance/docs/liquidation-example | grep -o '\$[0-9][0-9,\.]*' | sort -u
# f) rendered vs served (headless Chromium console)
#   document.body.innerText.indexOf('$10m') >= 0   -> body is correct after hydration
#   document.querySelector('meta[name=description]').content -> still truncated/broken
```

**A.3 — beta route status and titles (V-07, V-15)**
```bash
for p in / /buy /borrow /portfolio /earn /lend /points /robots.txt; do
  printf '%-12s ' "$p"; curl -s -o /tmp/b.html -w '%{http_code} ' "https://beta.spout.finance$p"
  grep -o '<title>[^<]*</title>' /tmp/b.html; done
```
Expected: 200 for `/`, `/buy`, `/borrow`, `/portfolio`, `/earn`; 404 for `/lend`, `/points`, `/robots.txt`; `<title>Buy | Spout Finance</title>` on all of them; no `meta name="description"`, no `og:`.

**A.4 — beta bundle config (V-02, V-07, V-09, V-11)**
```bash
curl -s https://beta.spout.finance/ | grep -o 'src="[^"]*\.js"' | cut -d'"' -f2 | sort -u \
  | while read s; do curl -s "https://beta.spout.finance$s"; done > /tmp/beta.js
grep -o 'PROGRAM_IDS.\{0,300\}' /tmp/beta.js
grep -o '"MIN_BUY_ORDER_USDC",0,[0-9]*' /tmp/beta.js
grep -c 'Points' /tmp/beta.js      # -> 0
grep -o 'redeem_beta_code\|access_count' /tmp/beta.js | sort | uniq -c
```

**A.5 — KYC mechanism vs deployed program (V-06)**
```bash
curl -s https://raw.githubusercontent.com/SpoutFinance/token-acl/master/program/src/lib.rs | grep -n declare_id
curl -s https://raw.githubusercontent.com/SpoutFinance/token-acl/master/README.md | head -20
curl -s https://raw.githubusercontent.com/SpoutFinance/token-acl/master/srfc37.md | head -12
curl -s https://api.github.com/repos/SpoutFinance/token-acl | grep -o '"full_name": *"[^"]*"\|"fork": *[a-z]*' | head
```

**A.6 — audit artifact (V-10)**
```bash
curl -s https://api.github.com/repos/SpoutFinance/token-acl/contents/audits
curl -sL -o /tmp/a.pdf https://github.com/SpoutFinance/token-acl/raw/master/audits/2025-accretion-solana-token-acl-audit-A25SFR2.pdf
python -c "import pypdf;print(pypdf.PdfReader('/tmp/a.pdf').pages[0].extract_text()[:400])"
curl -s https://spout.finance/docs/risks-disclaimers | grep -o 'the protocol has been audited'
curl -s https://spout.finance/terms | grep -o 'engaged Halborn[^.]*\.'
```

**A.7 — devnet program and authority verification (V-11)**
```bash
RPC=https://api.devnet.solana.com
for P in spvaDgABYdpFKyatqo4Jr3nfwvVgWF5BbFxKFkzN3Am SKYCVrkX3mQaHwZcLrUtuvzii43kma7kBUim5MaQm6k \
         SPoRXgsB4gWZmWPwyndoRWQrmZXKUc7o7oPMdkkGRcG TACLkU6CiCdkQN2MjoyDkVg2yAH9zkxiHDsiztQ52TP \
         routARWktuwebKa7YrWrqJrCYsinGRFzsTuzHtPwgfn stork1JUZMKYgjNagHiK2KdMmb42iTnYe9bYUCDUk8n; do
  curl -s $RPC -X POST -H 'Content-Type: application/json' \
    -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"getAccountInfo\",\"params\":[\"$P\",{\"encoding\":\"base64\"}]}" \
    | python -c "import sys,json,base64;v=json.load(sys.stdin)['result']['value'];d=base64.b64decode(v['data'][0]);import binascii;print(len(d),v['executable'],v['owner'],binascii.hexlify(d[4:36]).decode())"
done
# last-deploy slot + upgrade authority: read the ProgramData account printed above
curl -s $RPC -X POST -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getAccountInfo","params":["A5wARucVefaggWtFuZZy4xvMDHrVXxGe57y4WXs3LvTW",{"encoding":"base64","dataSlice":{"offset":0,"length":60}}]}'
# recent activity
curl -s $RPC -X POST -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getSignaturesForAddress","params":["spvaDgABYdpFKyatqo4Jr3nfwvVgWF5BbFxKFkzN3Am",{"limit":5}]}'
```

**A.8 — onboarding 522 (V-13)**
```bash
curl -s -o /tmp/app.html -w '%{http_code}\n' https://app.spout.finance/      # -> 522
grep -o '<title>[^<]*</title>' /tmp/app.html                                # -> spout.finance | 522: Connection timed out
curl -s https://spout.finance/docs/getting-started | grep -o 'Visit app.spout.finance[^<]*'
```

**A.9 — sitemap vs canonical (V-14)**
```bash
curl -s https://spout.finance/sitemap.xml | grep -o '<loc>[^<]*</loc>' | sed 's/<[^>]*>//g' > /tmp/sm.txt
wc -l /tmp/sm.txt                                   # 74
while read u; do printf '%s -> ' "$u"; curl -s -o /dev/null -w '%{http_code} ' "$u"; curl -s -o /dev/null -w '%{redirect_url}\n' "$u"; done < /tmp/sm.txt | head
curl -s https://spout.finance/docs/faqs/ | grep -o '<link rel="canonical"[^>]*>\|<meta property="og:url"[^>]*>'
```

**A.10 — generic Twitter card copy (V-15)**
```bash
curl -s https://spout.finance/docs/insurance-fund | grep -o '<meta name="twitter:title"[^>]*>'
# -> content="spout finance — Borrow at 0% interest"   (48 of 74 pages do this)
```

**A.11 — `/docs/why` grid (V-16)**
```bash
curl -s https://spout.finance/docs/why | python -c "
import sys,re
h=sys.stdin.read(); i=h.find('Traditional')
cells=re.findall(r'>(Traditional|Spout|US Retail Margin: 8–13%|Borrow Interest: 0%|Emerging Markets: Up to 30–50%|Minimum: No floor|Min Balance: High|Access: KYC global|Access: Gated)<',h[i:])
print(cells); print('cells:',len(cells))"
```

**A.12 — accessibility/i18n scan (V-17)**
```bash
curl -s https://spout.finance/docs/insurance-fund | grep -o '<h[1-6]' | uniq -c   # heading levels, expect h1 then h3
curl -s https://spout.finance/docs/introduction | grep -o '<img[^>]*>' | grep 'alt=""'
curl -s https://spout.finance/docs/faqs | grep -c hreflang                          # 0
curl -s https://spout.finance/docs/faqs | grep -o '<html[^>]*lang="[^"]*"'
```

**A.13 — listing re-check (context)**
```bash
curl -s https://superteam.fun/api/listings/details/product-feedback-spout-finance \
 | python -c "import sys,json;d=json.load(sys.stdin);print({k:d.get(k) for k in ['slug','rewardAmount','rewards','deadline','status','agentAccess','region']})"
```

## Appendix B — evidence index (fetch time, status, size, SHA-1)

All rows fetched 2026-09-12 (server `Date` header shown for the key rows). SHA-1 is over the response body as received.

| URL | Status | Bytes | Server date | SHA-1 | Note |
|---|---|---|---|---|---|
| `/docs/insurance-fund` | 200 | 8,647 | 07:51:32Z | `4d9b7287b0f9c572887eb0410a33fe6f1cc5c348` | injected div @ 6,905 |
| `/docs/lending-tranches` | 200 | 12,152 | 07:51:34Z | `ee4addcfb0d6a9080f124e3993ef45156b589ae4` | 7 open + 2 close fragments |
| `/docs/loss-waterfall` | 200 | 9,446 | 07:51:36Z | `2ba4d7fee9422bc34d13aa5663f296fb81569245` | 3 fragments |
| `/docs/liquidation-example` | 200 | 9,213 | 07:51:38Z | `532e41de62c52db39b69f42ff9edd1a8650c68a2` | 8 fragments + 3 nested `meta` + 3 nested `og` |
| `/docs/scenarios` | 200 | 17,311 | 07:58:25Z | `7f1f6bf79ecd49ee563b232fd3fc33baf2f9fb39` | 2 fragments |
| `/docs/fee-structure` | 200 | 13,875 | 07:51:43Z | `8ce62cfb4f389ca80ac6eb03cffa688e82a86835` | fee table |
| `/docs/how-lending-works` | 200 | 9,343 | 07:51:40Z | `be5b4555f543933250a7344b445f4c24742dba16` | "0% Deposit / Withdraw Fees" |
| `/docs/faqs` | 200 | 22,398 | 07:58:40Z | `ba30aa1f7d97ead61378851ec5e13816145a081b` | "only through option assignment" |
| `/terms` | 200 | 44,162 | 07:57:17Z | `b9746b06bacaa0edd8295a52cc972245e957589e` | injected div @ 35,310 (liability cap) |
| `/testnet-terms` | 200 | 64,761 | 07:57:28Z | `527326f6dc9dead9c990ffd3233b8bdc066c89f2` | injected div @ 47,169 |
| `/llms-full.txt` | 200 | 245,718 | 08:04:49Z | — | clean corpus; 62×`$1`, 14×`$2`, 0×`<div` |
| `/llms.txt` | 200 | 13,575 | 08:01:01Z | — | 0 `/docs/` links, 52 `/learn/` links |
| `/sitemap.xml` | 200 | 6,727 | 07:51:08Z | — | 74 URLs, none with a trailing slash |
| `/robots.txt` | 200 | 3,796 | 07:51:08Z | — | marketing host only |
| `/learn/weekly-roundup-a-3b-week-for-tokenized-stocks` | 200 | 59,639 | 07:59:30Z | `3d3437089bc35c99591d27fd9954fa65ff21e84c` | 8 open + 2 close fragments |
| `app.spout.finance/` | 522 | 7,253 | 08:17:14Z | — | Cloudflare `cf-ray a39d79048a6dce13-SIN` |
| `beta.spout.finance/` | 200 | 12,634 | 08:13:10Z | — | title "Buy \| Spout Finance" |
| `beta.spout.finance/earn` | 200 | 14,058 | 08:13:10Z | — | same title, no meta/OG |
| `beta.spout.finance/lend` | 404 | 13,007 | 08:10:40Z | — | app shell returned with 404 |
| `beta.spout.finance/points` | 404 | 13,007 | 08:13:11Z | — | app shell returned with 404 |
| `beta.spout.finance/robots.txt` | 404 | ~13 KB | 08:17Z | — | no robots policy |
| full sitemap corpus (74/74) | 200 | — | 07:51–08:00Z | — | every entry 200 after a 301 to the trailing-slash URL |

## Appendix C — devnet program/account data captured (2026-09-12T08:14:15Z, slot 497,094,018, epoch 1150, `solana-core 4.3.0-rc.0`)

| Account | Type | Executable | Owner | Upgrade authority | Last deploy slot | Latest activity (blocktime) |
|---|---|---|---|---|---|---|
| `spvaDgAB…N3Am` | program | yes | `BPFLoaderUpgradeab1e…` | `7N31cE8BRTpyAVDeczkutP4EnGdQJLSQm4q3SJ6aYWEp` | 496,847,256 | 1789192165 = 2026-09-12T05:49:25Z |
| `SPoRXgsB…GRcG` | program | yes | `BPFLoaderUpgradeab1e…` | `7N31cE8BRTpyAVDeczkutP4EnGdQJLSQm4q3SJ6aYWEp` | 496,847,055 | 1789195684 = 2026-09-12T06:48:04Z |
| `SKYCVrkX…Qm6k` | program | yes | `BPFLoaderUpgradeab1e…` | `BD29wQ5Tj7b1MEFqquRxASsTqoN38oCrjxpU4riTZx7C` | 471,213,774 | 1789195684 = 2026-09-12T06:48:04Z |
| `TACLkU6C…52TP` | program | yes | `BPFLoaderUpgradeab1e…` | `Danxdge6gGbkHTw3qPxdQH1epq6KoyDU8yumxsWrHRjg` | 493,070,604 | 1789155867 = 2026-09-11T19:44:27Z |
| `routARWk…gfn` | program | yes | `BPFLoaderUpgradeab1e…` | `Ho7bjZdiDazBh1DjB8XuKVWmxvhf8YwYBD3CdJJeFM3M` | 483,515,088 | 1789148001 = 2026-09-11T17:33:21Z |
| `stork1JU…Uk8n` | program | yes | `BPFLoaderUpgradeab1e…` | `ECAM9u3xtSY2LZ1bsHRnx8PFWh4B7WVL1icNrk9MpZ8K` | 410,333,097 | 1789200840 = 2026-09-12T08:14:00Z |
| `4zMMC9sr…ncDU` | mint (classic SPL, 6 dp) | no | `Tokenkeg…` | — | — | devnet USDC |
| `ADZRYU7F…KR2d` | token account | no | `Tokenkeg…` | owner `7YBM7UQitFS9rJR2YEfnXmGEJREfstKfRBjZRRyatqo2`, mint devnet USDC, balance 0 | — | — |
| `7YBM7UQitFS9rJR2YEfnXmGEJREfstKfRBjZRRyatqo2` | account | — | — | — | — | **does not exist on devnet** (`value: null`) |

**Program-data layout used** (for independent verification): program account = `[u32 tag][32-byte ProgramData pubkey]`; ProgramData at offset 4 = `[u32 tag=3][u64 last_deploy_slot][u8 option][32-byte upgrade authority]`. The ProgramData addresses are, in table order: `A5wARucVefaggWtFuZZy4xvMDHrVXxGe57y4WXs3LvTW`, `GCeEmisY3UnSNaLvuRm2tGepU6wJ34UQLJshGwvLJsrz`, `Bfs22DtZ3YKUZaf81itADR29268tBmdCcGTFyZVUoijP`, `GEC5tu9eaZQrNS7ohERwZRqyvLvV8k2iVZqqt6VuwvJu`, `59msLTrPuuFLS9mSZ85si6ueaea1wYcWrYjvC9kqjFtJ`, `62GipbviFFFPUyp1ygcrheN8euygRmXt9YcnFBNyP1LK`.
