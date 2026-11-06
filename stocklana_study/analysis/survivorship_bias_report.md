# Stocklana: A Survivorship-Bias Autopsy

**Prepared:** 2026-10-23  
**Hackathon:** Stocklana (Solana Foundation) — `hackathons.solana.com/hackathons/stocklana`  
**Window:** 2026-09-11 → 2026-09-25 20:00 UTC (extended from Sep 18)  
**Scale:** 1,182 registered · 604 submissions · $126,000 prize pool  
**Results:** published 2026-10-22

---

## 1. Executive summary

- **The platform exposes only 13 of 604 submissions (2.2%).** Six are winners; seven are public non-winners. The other **591 submissions (97.8%) are private** and cannot be enumerated through any public API, query parameter, sitemap, or robots route. A complete 598-project census is impossible from the platform alone.
- **OSINT recovered a 209-project non-winner sample (35% of 598)** with explicit or strong Stocklana evidence, plus 94 weaker "possible" matches. The 209 come from 200 distinct GitHub builders; total OSINT reach is 303 repos / 283 builders.
- **The winners were not the most technically complete projects.** Zero of the six winners deployed a custom program to mainnet. One winner (Neo, $15k) submitted no repository at all. One (Draw, $20k) is a mainnet-fork prototype with no custom program and no deployed app. One (Afterhours, $5k bounty) has a dead submitted demo URL and says in its own repo that execution is "still being built."
- **Meanwhile, the non-winner sample contains real on-chain work:** 24 repos link at least one mainnet transaction, 23 link a devnet transaction, 91 contain Anchor code or references, and 166 of 209 checked demos returned HTTP 200.
- **AI-assisted authorship is concentrated at the top.** 139/140 Roster commits (99.3%), 762/870 Xorr commits (87.6%), and 37/1,078 CRESCO commits (3.4%, plus 40 commits authored as "Claude") carry AI co-author trailers. Draw (0/72) and Afterhours (0/10) do not.
- **Pre-existing code was repackaged as hackathon work.** Xorr has 277 commits and 2,009 files before the start, including an EVM/ETH Online core and 4.6 MB of Solidity. Six other projects date from Feb–Sep 2026 and were retrofitted with Stocklana narratives.
- **Bounty and payout accounting is incomplete.** Only the $5,000 Clawpump bounty has a published winner (Afterhours) and a confirmed on-chain disbursement (2026-10-13, tx `397TQA…`). The $10k PreStocks, $6k Tessera, $5k Meteora DBC, and non-cash Pyth bounties are **escrowed and unclaimed**, with no winner set. The five main-track prizes are announced, but every invoice is still `pending` and no payout is recorded.
- **The core finding is survivorship bias by construction.** Judges saw polished pages, videos, and demos; the public sees 13 survivors. The 591 private submissions — including unknown numbers of working products — are structurally invisible. Any conclusion of the form "the best projects won" is unsupported by the available data.

---

## 2. Method and data availability

### 2.1 Sources

| Source | What was captured |
|---|---|
| Hackathon page + Next.js flight payload | Hackathon metadata, winners, 13 public submissions, bounties, main-track results |
| 13 public project pages | Verbatim page text, builder profiles, links, long descriptions |
| GitHub REST search | 356 unique repos; 332 created inside the window; 342 READMEs fetched (332 successful) |
| GitHub repo metadata | Creation/push dates, stars, languages, licenses, sizes, topics, homepages |
| Git clones (winners only) | Full history, branches, authors, AI trailers, pre-start files, additions/deletions |
| Solana RPC | Program accounts, transactions, token mints, governance realms |
| YouTube / Loom | Winner pitch and technical transcripts (Drive-hosted videos were not transcribed) |

### 2.2 What "recovered" means

- **Explicit (167 non-winner repos):** README or description directly says Stocklana / Stocklana hackathon / built for Stocklana / submission.
- **Likely (42):** README references Stocklana plus a direct topical match, or description is explicitly a Stocklana entry without a long README trail.
- **Possible (94):** tokenized-stock project created in the window with no explicit Stocklana reference. These may include other-hackathon projects, components, or abandoned ideas. They are reported separately and **not** counted in the 209.
- **Winners (6)** and **platform-public non-winners (7)** are tracked separately to avoid double counting.

### 2.3 Limits

- 591 private submissions are inaccessible. The 209 are a **GitHub-visible, English-language, self-promoting subsample**, not a random sample.
- Non-winner commit histories were not cloned (per the study design). Dates are GitHub `created_at` / `pushed_at`, not commit timestamps.
- HTTP 200 is not proof of a functioning app; some demos may be parked or client-rendered shells.
- Mainnet transaction links were spot-checked, not exhaustively re-verified. Public RPC prunes old history, so a null result is not proof of fabrication.
- X/Twitter presence is opportunistic: 13 non-winner READMEs link an X handle. No exhaustive X search was possible without login/API access.
- Video presence is likewise README-derived: 24 non-winner repos link a video (23 YouTube, 1 Loom); 22 YouTube titles/authors were resolved via oEmbed.
- Bounty status is a 2026-10-23 snapshot and may change.

---

## 3. The visibility problem: 604 → 13 → 209

```
604 submissions
├── 13 public on platform (2.2%)
│   ├── 6 winners
│   └── 7 public non-winners
└── 591 private (97.8%)  ← no public listing endpoint
```

The platform's public project page renders exactly 13 cards. Query parameters (`?page=`, `?limit=100`, `?all=true`, `?status=submitted`) do not change the result. The Next.js bundle exposes auth, bounty, registration, notification, rewards, and Solana-RPC routes — but **no public submissions listing**. `robots.txt` and `sitemap.xml` return 404.

**Consequence:** the only public "population" of non-winners is 7 projects (1.2% of 598). This is the definition of survivorship bias: the visible comparison group is selected by the same platform that selected the winners.

GitHub partially compensates. A `stocklana in:readme` search returns 239 repos; the name/description search returns 85. After date filtering, deduplication, README retrieval, and evidence grading, **209 non-winner repos (35% of 598) carry explicit or strong evidence of Stocklana participation.**

---

## 4. The winners

### 4.1 Winner scorecard

| Project | Award | Public repo | Commits | Pre-start | Post-deadline | AI-coauthored | Custom program | Cluster | Demo |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| **Roster Finance** | 1st — $35,000 | yes | 140 | 0 | 19 | 139 (99%) | Anchor `FJUds…` | Devnet | 200 |
| **Draw** | 2nd — $20,000 | yes | 72 | 0 | 0 | 0 | none | Mainnet fork | 200 (landing) |
| **Neo** | 3rd — $15,000 | **no** | n/a | n/a | n/a | n/a | none published | unknown | 200 (shell) |
| **CRESCO** | 3rd — $15,000 | yes | 1,078 | 0 | 300 | 37 (+40 Claude-authored) | Anchor `ABjE…`, `7pgP…` | Devnet | 200 |
| **Xorr Finance** | 3rd — $15,000 | yes | 870 | **277** | 22 | 762 (88%) | none (SPL delegate) | Mainnet integration | 200 |
| **Afterhours** | Clawpump — $5,000 | yes | 10 | 0 | 2 | 0 | none (Realms + Token-2022) | Mainnet DAO/token | 200 root; **404 submitted URL** |

### 4.2 Roster Finance — 1st, $35,000

Roster is the most complete winner: an Anchor options engine, a quoting service, an indexer, a polished Next.js app, 14 configured markets, and unusually detailed documentation. The program exists on Devnet and is executable; a `Quote` instruction succeeded on 2026-10-23 (slot 514311739).

But the "14 markets live on Solana" claim is **Devnet-live, not mainnet-live**. The registry is explicitly `"cluster": "devnet"`, `.env.example` uses a local fork RPC, and the README says "Next: mainnet seeding." The escrow transactions embedded as registry proofs could not be re-fetched from the public Devnet RPC. The winning submission is a strong devnet/fork product with mainnet as a documented next step — not a live mainnet options venue.

### 4.3 Draw — 2nd, $20,000

Draw is a clean, honest prototype: 72 commits from one author, no AI trailers, a single-transaction borrow-and-spend flow (17 instructions, 1,036 bytes), Kamino/xStocks integration, and a README that explicitly says everything runs against a **mainnet fork, not mainnet**. There is no custom Solana program, no devnet deployment, and no deployed app — the live URL is a landing page.

The second-place prize therefore went to a **fork-only prototype with no on-chain deployment**. Its strength is product clarity and a genuinely differentiated transaction design, not production readiness.

### 4.4 Neo — 3rd, $15,000

Neo submitted **no GitHub repository**, no program ID, no transaction, and no token address. The public evidence is a 5:25 Loom technical walkthrough and a 7.2-second pitch video with no audio. The demo at `neo.blueshift.gg` returns a client-rendered shell.

A $15,000 third-place prize with zero inspectable code is the single strongest survivorship-bias data point in the study. Whatever the judges saw privately, the public cannot verify the build, the authorship, or the on-chain claims.

### 4.5 CRESCO — 3rd, $15,000

CRESCO has the largest history: 1,078 commits across 69 branches, 860,709 additions, two Anchor programs on Devnet, Pyth and Orca integrations, and 16 devnet explorer links. It is now explicitly a **Crypto World's Fair (October 2026)** project; the Stocklana build was an earlier September state.

The Devnet programs are real and executable. A verified `ExecuteSwapOnceWithPyth` transaction succeeded on **2026-10-12** (slot 510373601), invoking Pyth and Orca — 17 days after the Stocklana deadline. 300 commits landed after the deadline. The submission was Devnet-only and explicitly disclaims mainnet execution, custody, brokerage, and real securities.

### 4.6 Xorr Finance — 3rd, $15,000

Xorr is the most important integrity case. The GitHub repo was created on 2026-09-17, but its first commit is **2026-09-06** and its first commit subject is `"xorr-eth: EVM core for ETH Online (Privy, 1inch, The Graph)"`. **277 commits and 2,009 files predate the hackathon.** The repo still contains 4.6 MB of Solidity and 135 branches.

The Solana product itself is real: a non-custodial agent using SPL `ApproveChecked` delegate permissions, Jupiter, Pyth, xStocks and pre-IPO tokens. A mainnet payer transaction on **2026-09-26 00:00 UTC** succeeded, involving the delegate `ACik…` and USDC. The delegate account is now closed/revoked. The specific mainnet proof transactions cited in the docs could not be re-fetched, and the full `docs/MAINNET-LOG.md` exists only on unmerged branches — `main` carries a 17-line stub.

So Xorr's mainnet delegate flow is real, but the submission is a **pivot of a pre-existing multi-chain codebase**, not a two-week from-scratch build.

### 4.7 Afterhours — Clawpump bounty, $5,000

Afterhours is a 10-commit, two-day repo. The mainnet DAO and token are real: the Realms realm `HLbz…` exists under SPL Governance, and the `$AFTERHOURS` Token-2022 mint has 785,999.999007 supply, no mint authority, and on-chain metadata. The agentic-DAO narrative is clear.

But the submitted demo URL `afterhouragent.xyz/markets` returns **HTTP 404** (the root domain is live), and the repo's own agent prompt says: "The trading execution connections are still being built." The bounty rewarded the framing and demo, not a working autonomous treasury execution loop.

---

## 5. What the 209 non-winners built

### 5.1 Themes

| Theme | Repos |
|---|---:|
| Long-tail / infrastructure / uncategorized | 83 |
| Pre-IPO / private markets / PreStocks | 37 |
| Trading terminal / brokerage / execution | 22 |
| Baskets / index / ETF | 19 |
| Risk / compliance / data | 13 |
| Meteora DBC / launchpad | 8 |
| Dividends / corporate actions | 7 |
| Payments / spend | 7 |
| Lending / credit / margin | 6 |
| Social / gaming / prediction | 4 |
| AI agent | 3 |

### 5.2 Track mentions (overlapping)

| Track | Repos mentioning it |
|---|---:|
| Pyth | 115 |
| PreStocks | 105 |
| Meteora DBC | 67 |
| Tessera | 37 |
| Main track | 31 |
| Clawpump | 16 |

Pyth and PreStocks were the dominant integration surfaces. Clawpump, despite funding a $5k bounty, appears in only 16 READMEs — the Afterhours winner was competing in a thin field.

### 5.3 Execution evidence

| Signal | Count / 209 |
|---|---:|
| Demo returns HTTP 200 | 166 (79%) |
| Demo dead (4xx/5xx/timeout) | 20 (10%) |
| No demo URL | 15 (7%) |
| Demo unchecked | 8 (4%) |
| At least one mainnet tx link | 24 (11%) |
| At least one devnet tx link | 23 (11%) |
| Any explorer tx link | 46 (22%) |
| Anchor code/reference | 91 (44%) |
| Video link (YouTube/Loom/Drive) | 24 (11%) |
| X/Twitter handle in README | 13 (6%) |
| Pushed after deadline | 85 (41%) |
| Mentions World's Fair / Colosseum | 18 (9%) |
| Zero GitHub stars | 186 (89%) |

The non-winner sample is not a wasteland. Nearly four in five checked demos are live, 24 projects link real mainnet transactions, and 91 contain Anchor code. Many are more production-shaped than Draw or Afterhours.

### 5.4 The long tail is where the real experiments are

The most common non-winner patterns were:

- **Pre-IPO pricing and risk desks** (PreStocks premium monitors, NAV checks, issuer-risk screens, conversion-deadline tools).
- **Best-execution and fairness checks** (issuer-aware routing, price-gap detection, pre-trade verification, cost calculators).
- **Baskets and recurring investing** (ETF-like baskets, DCA, savings circles, giftable stock).
- **Stock-paired memecoins and Meteora DBC launchpads** (Pyth-anchored curves, stock-quoted pools, fee accounting).
- **Payments and spend** (cards, paychecks, merchant checkout, cashback in tokenized equity).
- **Agentic trading and delegation** (scoped approvals, kill switches, policy engines).

These are exactly the categories the main-track brief asked for — yet only one non-winner theme (baskets/pre-IPO) is represented in the winner list.

### 5.5 Pre-existing code and double-targeting

Six repos predate the hackathon and were repurposed:

| Repo | Created | What it was |
|---|---|---|
| `sneldao/claflin` | 2026-02-09 | Voice-first trading desk |
| `Poglavar/rwa-sonar` | 2026-02-13 | Broad RWA catalogue |
| `eternally-black/Hedge-Fun` | 2026-06-23 | Hedging project |
| `cryptoduke01/hanko` | 2026-07-17 | Tokenized-stock refraction mechanism |
| `nazmiefearmutcu/flowmap-solana` | 2026-07-28 | Solana liquidity heatmap |
| `nazmiefearmutcu0/flowmap-solana` | 2026-09-06 | Rewritten flowmap fork |

Another 18 projects explicitly mention Crypto World's Fair / Colosseum, and several are openly submitted to both events (e.g., `mikemoulder/conduit`, `alemaxxx/meteora-dbc-stocklana-hackathon`, CRESCO). The "one-week build" framing is not accurate for a meaningful fraction of the field.

---

## 6. Survivorship bias: what actually predicted winning

### 6.1 The winners are not a technical elite

| Dimension | Winners | Non-winner sample |
|---|---|---|
| Custom mainnet program | **0 / 6** | 24 repos link mainnet txs; 91 contain Anchor code |
| Public repo | 5 / 6 | 209 / 209 |
| No code at all | 1 / 6 (Neo) | 0 / 209 |
| Submitted demo live | 5 / 6 (Afterhours `/markets` 404) | 166 / 209 |
| Devnet-only | 2 / 5 repos | 22 claim devnet; 17 fork-only |
| Fork-only | 1 / 5 (Draw) | 17 mention a mainnet fork |
| Post-deadline commits | 4 / 5 repos | 85 / 209 pushed after deadline |
| Median commits (5 known) | 140 | not measured (no clones) |
| Median README size | 22,204 chars | 8,191 chars |
| Zero stars | 3 / 5 repos | 186 / 209 |

The winners cluster around **narrative clarity, demo polish, and judge-facing documentation**, not verifiable mainnet execution. Roster and CRESCO have real Devnet programs; Xorr has a real mainnet delegate flow; Draw and Afterhours have neither. Neo has no code at all.

### 6.2 The "working demo" criterion was applied unevenly

The hackathon brief says judges look for "a working end-to-end demo." Yet:

- **Neo** won $15k with no repo and a client-rendered shell.
- **Draw** won $20k with a landing page and a local fork.
- **Afterhours** won $5k with a 404 submitted URL and unbuilt execution.
- **166 non-winners** had live demos; most won nothing.

Either the private judging materials contained evidence the public cannot see, or the criterion was interpreted as "convincing demo video" rather than "working product." The public record cannot distinguish these.

### 6.3 The visibility funnel selects for polish, not quality

The platform's 13 public projects are the only ones with a durable public surface. Winners get:
- a permanent project page,
- a place in the showcase,
- social amplification,
- and a prize that funds continuation.

Non-winners, even those with live mainnet products, disappear into private submission IDs. This is the mechanism that produces survivorship bias: the visible cohort is not a random sample, and the invisible cohort cannot be evaluated.

### 6.4 AI-era authorship changes the baseline

Three of five winner repos show heavy AI co-authorship (Roster 99%, Xorr 88%, CRESCO 3.4% plus 40 Claude-authored commits). This does not disqualify them — AI-assisted code can be good — but it changes what "2 weeks of work" means. A solo builder with Claude can generate a 1,000-commit repo and a polished README in days. Judges comparing commit counts or README length are measuring tooling, not effort or quality.

Xorr is the extreme case: 277 pre-start commits, an imported EVM history, 4.6 MB of leftover Solidity, and 762 AI-coauthored commits. The repo looks enormous, but much of it predates the event.

---

## 7. Integrity red flags

| Project | Red flag | Evidence |
|---|---|---|
| **Xorr** | Pre-existing EVM codebase imported into a "Stocklana" repo | First commit 2026-09-06; 277 pre-start commits; first subject "xorr-eth: EVM core for ETH Online"; 4.6 MB Solidity |
| **Xorr** | Mainnet proof log not on `main` | `docs/MAINNET-LOG.md` on `main` = 17 lines; full log only on unmerged branches |
| **Roster** | "Live" ambiguity | 14 markets are Devnet; README says "Next: mainnet seeding"; registry escrow txs not retrievable |
| **Roster** | Nearly all commits AI-coauthored | 139/140 |
| **CRESCO** | Post-deadline continuation presented as submission | 300 commits after deadline; verified tx 2026-10-12; now a World's Fair project |
| **Neo** | No inspectable code | No repo, no program ID, no tx; 7.2s silent pitch |
| **Draw** | No deployed app / no program | Mainnet fork only; landing page |
| **Afterhours** | Dead submitted demo; unbuilt execution | `/markets` 404; "trading execution connections are still being built" |
| **Non-winners** | Boilerplate mainnet claims | 77 READMEs use deployment-like "mainnet" language; only 24 link a mainnet tx |

None of these are proven fraud. They are **evidence gaps and claim/code mismatches** that a judging process should have caught or disclosed.

---

## 8. Bounty accounting

| Bounty | Cash | Published winner | Platform status | Disbursement |
|---|---:|---|---|---|
| Main track | $100,000 | Roster, Draw, Neo, CRESCO, Xorr | Announced; all invoices `pending` | none recorded |
| Clawpump — Stocknized Agent | $5,000 | Afterhours | `claimed` | **Confirmed** 2026-10-13, tx `397TQA…` |
| PreStocks — Best Use of PreStocks | $10,000 | none | `unclaimed`; escrow `deposited` | none |
| Tessera — Pre-IPO stocks | $6,000 | none | `unclaimed`; escrow `deposited` | none |
| Meteora — Best Use of DBC | $5,000 | none | `unclaimed`; escrow `deposited` | none |
| Pyth — Best use of market data | non-cash (3 months Pro) | none | `unclaimed`; escrow `deposited` | none |

**Announced:** $105,000 of $126,000. **Confirmed disbursed:** $5,000 (Clawpump). **Unallocated:** $21,000 cash plus Pyth Pro access.

This is anomalous given the field: 105 non-winner repos mention PreStocks, 115 mention Pyth, 67 mention Meteora, and 37 mention Tessera. Either the bounties were judged but not published, the sponsors did not select winners, or the platform does not display them. The study cannot distinguish these; the platform should. The main-track invoices being pending three weeks after the results is also worth monitoring.

---

## 9. Lessons and recommendations

### For the Solana Foundation / platform

1. **Publish the non-winner census after judging.** At minimum: project name, builder handle (with consent), track, demo URL, repo URL, and status. Private-by-default submissions make longitudinal ecosystem research impossible.
2. **Require a submission tag/commit hash and a public repo at deadline.** This makes "what was judged" auditable and prevents post-deadline rewrites from being conflated with the submission.
3. **Verify demos and on-chain claims at judging time.** A URL check and an RPC check would have caught the 404, the fork-only "mainnet" claims, and the missing Neo repo.
4. **Normalize cluster language.** "Live on Solana" must mean mainnet, devnet, or fork — explicitly. Roster's "14 markets live" is technically true only on Devnet.
5. **Publish bounty winners and scores.** $21,000 in unallocated bounty money with no public explanation undermines trust.
6. **Separate "demo" from "deployed."** Reward working end-to-end products, but define the evidence bar (program ID + tx + reproducible instructions) before judging.

### For builders

1. **Make the repo public on day one and commit incrementally.** A last-day import of pre-existing code is visible and damages credibility.
2. **Deploy something public** — even Devnet — and link the program ID and a transaction. "Fork-only" reads as unshipped.
3. **Put the demo URL in the README and keep it alive.** A 404 at judging time is a self-inflicted wound.
4. **Disclose pre-existing code and post-deadline work.** Judges reward honesty; hidden history is easy to find.
5. **Do not let AI-generated commits substitute for verification.** Commit volume and README length are not quality signals.

### For researchers

1. Treat platform showcases as **selected samples**, not populations.
2. Triangulate GitHub, X, YouTube, and on-chain data; no single source covers the field.
3. Record claim/code mismatches separately from fraud. Most gaps are marketing, not malice.
4. Preserve timestamps and raw payloads; pages and repos change after judging.

---

## 10. Data appendix

### 10.1 Files

| Path | Contents |
|---|---|
| `master_index.json` | 6 winners + 7 platform-public non-winners + 303 OSINT non-winners |
| `master_index.csv` | Flat table for analysis |
| `analysis/quantitative_summary.json` | Counts, themes, tracks, demo/on-chain metrics |
| `winners/<slug>/submission_page.md` | Verbatim public page text |
| `winners/<slug>/profile.json` | Builder, links, prize, GitHub metadata, git stats, on-chain artifacts |
| `winners/<slug>/git_forensics.md` | Full commit/branch/authorship/on-chain analysis |
| `winners/<slug>/video_transcripts.md` | YouTube/Loom transcripts or Drive notes |
| `non_winners/public_projects/<slug>/` | The 7 platform-public non-winners |
| `non_winners/readmes/` | 332 archived READMEs (OSINT sample) |
| `analysis/survivorship_bias_report.md` | This report |

### 10.2 Winner git summary

| Project | Commits | During | After | Pre-start | Additions | Deletions | Branches | AI coauthored |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Roster | 140 | 121 | 19 | 0 | 71,357 | 6,399 | 3 | 139 |
| Draw | 72 | 72 | 0 | 0 | 27,756 | 3,699 | 3 | 0 |
| CRESCO | 1,078 | 778 | 300 | 0 | 860,709 | 772,694 | 69 | 37 (+40 Claude) |
| Xorr | 870 | 571 | 22 | 277 | 902,021 | 40,974 | 135 | 762 |
| Afterhours | 10 | 8 | 2 | 0 | 22,559 | 322 | 3 | 0 |
| Neo | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |

### 10.3 Caveats

- The 209 non-winner sample is **not** a random sample of 598. It over-represents GitHub-using, English-language, self-promoting builders.
- The 94 "possible" repos are excluded from headline counts because they lack explicit Stocklana evidence.
- Demo liveness was checked once on 2026-10-23; a 200 response does not prove functionality.
- GitHub `pushed_at` includes README edits and post-judging changes; it is not a measure of hackathon-window work.
- Public RPC history pruning prevents verification of some Devnet/mainnet transactions cited in READMEs.
- Bounty status is a snapshot; sponsors may announce winners later.

---

**Bottom line:** Stocklana produced a large, technically diverse field, but the public record is a 13-project keyhole. The winners include real builders (Roster, CRESCO, Xorr) and narrative-driven submissions with thin public evidence (Neo, Draw, Afterhours). The 209-project non-winner sample contains live demos, mainnet transactions, and Anchor programs that never entered the visible cohort. Until the 591 private submissions and the bounty results are published, any claim about meritocracy at Stocklana is a claim about the showcase, not the hackathon.
