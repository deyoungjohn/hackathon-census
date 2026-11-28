# Solverr and the projects that pitched the same thing

Study date: 28 November 2026. Solverr is a NEAR HACKATHON finalist in the Real World track. It describes itself as "A non-custodial checkout widget: customers pay with any coin on 31 chains, merchants receive the one they chose." Its repository is <https://github.com/forcequitx/solverr>. This file compares it with every other NEAR HACKATHON entry found on GitHub that shipped the same kind of product. Every repository, Solverr's included, was measured at its last commit before 15 November 00:00 UTC.

## How the cohort was found

1. The 2,818-repository entrant field from the main study was scanned. A README counted as a match if it used at least two checkout or merchant terms in its first 3,000 characters (checkout, payment gateway, merchant, invoice, payment link, pay button, point of sale, accept payments, get paid) and at least one any-coin or cross-chain term (any coin/token/chain, cross-chain, N chains, 1Click, NEAR Intents). 205 READMEs matched.
2. Fifteen extra GitHub searches were run for projects created in October and November ("near intents checkout", "payment gateway near", "x402 near intents", "woocommerce near", "shopify near intents" and others). They found one new repository, an x402 demo that is not a merchant product, so the field was already close to complete.
3. Each of the 205 openings was read by hand. Projects that were not merchant or business payment collection were dropped:
   - AI accounts-payable agents that pay invoices for the buyer;
   - spending firewalls;
   - games;
   - entries to other events (MLH Solana, Nimiq);
   - a commercial SDK with no hackathon link.

   Where one project had several repositories (NearPay has five), only its main one was kept.
4. The 72 projects that remain were split into two tiers:

| Group | n | What it is |
|---|---|---|
| Tier 1: same product | 32 | A merchant or business checkout or gateway. The customer pays with any coin on many chains and the merchant receives the asset it chose, through a widget, hosted checkout, payment links or SDKs. |
| Tier 2: same rails, different customer | 40 | The same NEAR Intents payment engine, sold to someone else: freelancer invoice links (30) or a shop QR code, point of sale or chat checkout (10). |

Solverr is the only finalist out of all 73 shipped projects. No other shortlisted project in any track is a merchant checkout. The Real World track drew 588 entries and shortlisted four.

## Solverr in numbers

| Measure | Solverr | Tier 1 median | Tier 2 median |
|---|---|---|---|
| Commits by the deadline | **1** | 24 | 14 |
| Files in the repository | 837 | 118 | 63 |
| Test files | 124 | 11 | 3 |
| README length (word tokens) | 3,809 | 2,818 | 1,536 |
| near-sdk Rust contract | **No** | 12 of 32 | 14 of 40 |
| CI | Yes | 16 of 32 | 10 of 40 |

Solverr's public history is a single commit, "Initial Commit", made on 13 November at 20:29 UTC, the day before the deadline. It contains the whole product: a Next.js app, a worker, Prisma migrations, seven packages (embed, React, Node, PHP, Python, x402 and an agent kit), a WooCommerce plugin, OpenAPI, a deployment guide and a test suite. Its build history is not public, so the judges could not see when or how it was built.

## What Solverr did that its rivals mostly didn't

The table compares what each README described at the deadline, using pattern matches on the README text.

| In the README | Solverr | Tier 1 (n=32) | Tier 2 (n=40) |
|---|---|---|---|
| NEAR Intents 1Click as the engine | Yes | 91% | 85% |
| Refund handling | Yes | 94% | 78% |
| Non-custodial stated | Yes | 56% | 28% |
| **No gateway fee** ("0% gateway fee") | Yes | 16% | 0% |
| Payment links | Yes | 59% | 48% |
| Embeddable button or widget | Yes | 69% | 30% |
| Hosted checkout | Yes | 47% | 8% |
| Webhooks | Yes | 53% | 18% |
| **SDKs in more than one language** (Node, PHP, Python) | Yes | 6% | 0% |
| **WooCommerce plugin** | Yes | 19% | 2% |
| Shopify | No | 16% | 5% |
| **Telegram bot** | Yes | 3% | 15% |
| **MCP server** (for code editors and agents) | Yes | 28% | 8% |
| **x402 / AI agents pay** | Yes | 16% | 5% |
| **Underpayment handled** (too little sent is refunded) | Yes | 28% | 22% |
| Subscriptions or revenue splits | Yes | 16% | 15% |
| **Private payments** (Confidential Intents) | Yes | 12% | 10% |
| **Team roles** (owner, developer, viewer) | Yes | 0% | 2% |
| Test mode or simulated payment for judges | Yes | 62% | 62% |
| Judge section ("Try it as a judge") | Yes | 62% | 65% |
| Screenshots | Yes (one per checkout step) | 41% | 30% |
| Sequence or architecture diagrams | Yes (three) | 31% | 20% |
| Deployment guide | Yes | 22% | 20% |
| **Mainnet named in the README** | **No** | 75% | 85% |
| Demo video in the README | No | 28% | 20% |

Five things stand out.

**1. It is the most complete version of the idea.** Counting nine integration routes (payment links, embed, hosted checkout, SDKs, WooCommerce, Shopify, Telegram, MCP, x402), Solverr has eight. Only PayRouta also has eight, and Openrail has seven. No other project has the full set Solverr describes:
- six no-code or low-code routes for businesses (payment link, Telegram bot, pay button, WooCommerce, an MCP prompt for code editors, server SDKs);
- an agent route (x402 paywall plus an agent wallet with spending limits);
- the merchant back office (refunds, payouts, subscriptions, revenue splits, team roles, CSV export).

The README's "Integrate in Minutes" table sorts these by effort, from "No code" to "A few lines", so a judge can see the coverage at a glance. Breadth alone does not explain the result, though. PayRouta matches it route for route and adds Shopify, a mainnet video and fiat payout. The things PayRouta lacked are in points 2 and 5: a zero fee, and a code base and track claim limited to this event.

**2. It wrote the business case as a payments company would.** The opening paragraph names three faults of current crypto gateways: "Most crypto payment gateways hold the business's money, accept a fixed list of coins and take a fee on every payment. AI agents cannot pay them at all." Every feature then answers one of them:
- non-custodial, with payouts only to a wallet the business verified by signing;
- 31 chains;
- 0% gateway fee, stating that the customer pays the NEAR Intents swap fee on top and that "the invoice amount is what the business receives";
- x402 for agents.

Some rivals charge a fee (PayRouta 0.375 USDC on a $25 order, Cascade 0.5%) and many leave fees unstated. Only 16% of tier 1 READMEs say there is no gateway fee; Payminto is one of them.

**3. It gave judges one short path, in one repository, with nothing to install.**
- Solverr has one live site on its own domain (solverr.xyz) with a demo store in test mode. Three numbered steps end with a Simulate panel and a receipt, and a 2×2 grid of screenshots shows each step.
- Solverr was not alone in this: PayRouta and Cascade also offer a simulated payment on a live site.
- Some rivals of similar depth were harder to review:
  - NearPay offers five verification paths across 25 repositories, and its entry repository holds no product code.
  - Tendr's reviewed code sits on a separate `deploy` branch, pinned to a commit.
  - Tendr's real test payment needs a passkey wallet set up first.

**4. It explained NEAR's part in one table.** "How Solverr uses NEAR" lists the 1Click API, Confidential Intents, NEAR wallets, NEAR RPC and the agent kit, one row each saying what it does. The README also has three diagrams: an invoice payment, an agent paying for an API call, and what runs where.

**5. It kept its track claim narrow.** In the directory Solverr lists only Real World and Agent Economy. Among its strongest rivals, PayRouta and Payminto list six tracks each and Tendr lists four.

## What Solverr did *not* need

Several things the main study found more often among finalists were missing from Solverr, and its rivals had them.

- **No on-chain proof.** Solverr's README never says "mainnet", gives no transaction hash and its demo moves no real money. Payminto, Dues, Cascade, PayRouta, NearPay and Openrail all documented real mainnet payments with explorer links. NearPay even showed a live third-party customer (Degen Market). Openrail published frozen mainnet totals ($562.41 across 21 payments).
- **No smart contract.** Solverr is off-chain software around the 1Click API. Twelve tier 1 rivals wrote a Rust contract; Openrail's gives each invoice its own keyless account.
- **No video in the README** (a video link is in the X post).
- **No visible build history.** One squashed commit, where rivals showed 24 to 550 commits.

For this idea, the judges appear to have rewarded a finished-looking, coherent product over on-chain proof. This differs from the shortlist-wide pattern (keyless accounts, explorer links, mainnet), which comes mostly from projects whose product *is* a contract.

## The strongest projects that were not shortlisted

| Project | What it had that Solverr did not | Where it fell short of Solverr |
|---|---|---|
| PayRouta (hackcat29) | Mainnet WooCommerce demo video, Shopify, fiat payout to bank and mobile money, 230 tokens / 39 chains | Charges a fee; code started in September (61 commits before 1 November, with a diff provided); listed in six tracks |
| Payminto | Same headline ("by people and by AI agents"), mainnet payment with transactions, agent budgets with Merkle proofs, two videos | Agent contract only on a local node; listed in six tracks; README splits between checkout and agent infrastructure |
| Openrail (deyoungjohn) | Mainnet contract `openrail.near`, a keyless account per invoice, $562.41 processed, confidential balances, read-only live dashboard | Eight chains rather than 31; positioned as invoicing and stablecoin settlement rather than a checkout for any coin; no Telegram bot, x402 agent payments or multi-language SDKs, and no zero-fee statement |
| NearPay | Live on mainnet with a real third-party merchant, 25 repositories, an independent co-signing service | Entry repository has no code; five verification paths |
| Tendr | Hosted WooCommerce store demo, passkey wallet, payouts, contractor invoices | 313 commits before 1 November; reviewed code on a separate branch; listed in four tracks |
| Cascade | Mainnet proof, on-chain receipts anyone can verify, 41 Rust contract tests, POS, DAO payroll | Charges 0.5%; testnet site on a workers.dev address |
| Dues | Real $2 mainnet payment, narrated video, gasless invoices | Freelancer-first; far smaller integration surface |

## Caveats

- The shortlist is the first phase of judging. Nothing here says why judges chose Solverr; it only shows what was different about it.
- The cohort is entrants with a findable public README that describes the product. Directory entries without a public repository could not be checked. 18 of the 72 cohort repositories have no directory name match, so their entrant status rests on the README naming the hackathon or on timing (the main study's "probable" class).
- The features are pattern matches on README text, checked by hand only for the rivals named above. No project code was run and no payment was made.
- Two tier 1 repositories, frenzypay and manexus-intents, have identical README openings and may be one project.
- Openrail is in the repository owner's own GitHub account. It is treated here like any other entrant.

## Files

| File | Contents |
|---|---|
| `cohort.csv` / `cohort.json` | One row per repository: tier, kind, directory entry and tracks, deadline commit, code measures and README features |
| `cohort_selection.tsv` | The hand-made tier assignment |
| `readmes_at_deadline/` | Every cohort README at the deadline commit, plus Solverr's |
