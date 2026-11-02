# Global x402 Challenge — Algorand Foundation

**Research findings and winner reference**  
Compiled **2026-10-31** from the official announcement, Algorand Foundation blog, challenge page, official rules, GoPlausible transparency report and public scoring sheet.  
Final USDC ranking was announced **2026-10-30**.

> **Scope note:** This is a research report, not a canonical-census import. No endpoint was called, no video was watched, no payout was verified, and no project code was executed. Figures are as published; leaderboard metrics come from the transparency sheet with data through **2026-10-06 11:40:37 UTC**.

## 1. Executive summary

- The **Global x402 Challenge** was an Algorand Foundation competition to ship paid **x402** HTTP endpoints on **Algorand MainNet**, settle real **USDC** through the **GoPlausible** facilitator, and drive measurable usage.
- It offered **$100,000 USDC** for the top five finalists and **500,000 ALGO** for the top 20 leaderboard projects.
- **115 projects** put a paid x402 endpoint live. **20** shared the ALGO pool, **10** reached the live final, and **5** shared the USDC pool.
- Final USDC ranking: **1 Moltworld ($25k), 2 Finality ($22.5k), 3 Earnest ($20k), 4 Tendril ($17.5k), 5 SiteLenz ($15k)**.
- The final ranking was decided at the **2026-10-30 live final**, not purely by leaderboard volume. The shortlist judges score is a separate pre-final signal. Moltworld dominated counted volume (73.1% of the top-20 total) and won; Finality had the highest shortlist judges score; Earnest reached 3rd from leaderboard #11 on the strength of its conditional-payment/escrow use case.
- The winning pattern is **agent-native pay-per-request infrastructure**: AI model access, market/on-chain intelligence, compute rental, conditional payments, website intelligence, unified data APIs, verification and release testing.

## 2. Event overview

| Item | Detail |
|---|---|
| Event | Global x402 Challenge |
| Organizer | Algorand Foundation (Algorand Foundation Cayman) |
| Theme | Turn APIs into live pay-per-request services using x402; agentic payments, API monetization and on-chain settlement |
| Chain / asset | Algorand MainNet; USDC (ASA 31566704) |
| Payment protocol | x402 (HTTP 402 Payment Required) |
| Facilitator | GoPlausible (`facilitator.goplausible.xyz`) |
| Discovery | x402 Bazaar; required tag `x402-global-challenge` |
| Challenge opened | Mid-July 2026; “live” blog published **2026-07-21** |
| Challenge closed | **2026-10-06** |
| Top 20 + 10 finalists announced | **2026-10-22** |
| Live final / USDC winners | **2026-10-30** |
| Live projects with paid endpoints | **115** |
| Registered developers | **1,300+** (secondary report, 2026-09-22; not the same population as 115 live projects or 82 registration rows) |
| Top-20 ALGO winners | **20** |
| Finalists | **10** |
| USDC winners | **5** |
| Prize pools | **$100,000 USDC** + **500,000 ALGO** |
| Partners | Sabre, Token Terminal |
| Official rules | [PDF](https://algorand.co/hubfs/Hackathon%20Terms%20and%20conditions/x402%20competition%20Official%20Rules_Sep3rd26_.pdf) |

### Why x402 / why Algorand

x402 turns a normal HTTP request into a paid request: an unpaid call receives **HTTP 402** with payment terms, the client signs a stablecoin transfer, and the server returns the resource after verification/settlement. Algorand is positioned for this because of low fees, fast finality and native USDC support. GoPlausible sponsors network fees, so a payer can transact with **USDC and zero ALGO**, and the Bazaar catalog makes paid resources discoverable by agents.

## 3. Prize structure

### USDC final prizes

| Final place | Prize |
|---|---:|
| 1st | $25,000 |
| 2nd | $22,500 |
| 3rd | $20,000 |
| 4th | $17,500 |
| 5th | $15,000 |
| **Total** | **$100,000** |

### ALGO leaderboard prizes

| Leaderboard positions | ALGO each | Subtotal |
|---|---:|---:|
| 1–5 | 50,000 | 250,000 |
| 6–10 | 25,000 | 125,000 |
| 11–15 | 15,000 | 75,000 |
| 16–20 | 10,000 | 50,000 |
| **Total** | — | **500,000 ALGO** |

ALGO was not converted to USD here because the event did not publish a fixed conversion rate. The five USDC winners also received their ALGO leaderboard prizes; those awards stack.

## 4. Final USDC winners (top 5)

| Final rank | Project | USDC | Leaderboard rank | ALGO | Counted USDC | Settlements | Payers | Shortlist judges score |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **1** | Moltworld | $25,000 | #1 | 50,000 | $12,041.70 | 20,480 | 54 | 78.5 (#9) |
| **2** | Finality [ Market Intelligence ] | $22,500 | #2 | 50,000 | $2,230.00 | 1,237 | 10 | 88.3 (#1) |
| **3** | Earnest | $20,000 | #11 | 15,000 | $55.00 | 11 | 9 | 86.0 (#3) |
| **4** | Tendril | $17,500 | #3 | 50,000 | $810.65 | 636 | 2 | 87.0 (#2) |
| **5** | SiteLenz | $15,000 | #5 | 50,000 | $211.24 | 652 | 19 | 80.5 (#6) |

### What each USDC winner does

| Project | Core product | x402 role | Notable implementation / stack | Links |
|---|---|---|---|---|
| **Moltworld** | One API for leading chat, image and voice models; no account, API key or prepaid credits. Every call is priced from the request and paid in USDC. | x402 is the only payment path. The 402 challenge carries the exact per-request price; payment settles on Algorand and returns an Ed25519-signed receipt. Agent spending mandates enforce caps on-chain. | TypeScript; Algorand mainnet; USDC; GoPlausible; smart-contract spend counter (app 3755263517); MCP/A2A/Bazaar; TypeScript and Python SDKs. | [moltworld.xyz](https://moltworld.xyz) · [GitHub](https://github.com/hackcat29/moltworld-x402) · [X](https://x.com/moltworld_x402) |
| **Finality [ Market Intelligence ]** | Pay-per-request market data, signals, analysis and Algorand on-chain intelligence for humans and agents. | x402 resource server with a catalog, OpenAPI, `.well-known/x402` and agent cards. GoPlausible verifies/settles; the client never holds an agent mnemonic. | TypeScript; Hono; Next.js; Binance/CoinGecko/Dexscreener/Alternative.me; Nodely algod/indexer; Gemini/Groq/Ollama; fail-closed production modes. | [finality.accuracy.wtf](https://finality.accuracy.wtf) · [GitHub](https://github.com/Kali-Decoder/finality-x402-challenge) · [X](https://x.com/FinalityAI) |
| **Earnest** | “If this, then pay” for x402: hold a payment in Algorand escrow until enough buyers join and/or the deliverable matches a committed SHA-256. | Adds conditional/group-purchase semantics to x402. Buyers pay into an escrow app, not the seller; failed conditions refund the paying wallet. | Python; Algorand escrow application; USDC; SHA-256 commitment; GoPlausible; Algorand x402 Route Index product. | [earnest.lxfoundry.ai](https://earnest.lxfoundry.ai) · [GitHub](https://github.com/lxfoundry/earnest402) · [X](https://x.com/lx_foundry) |
| **Tendril** | Pay-per-use compute marketplace: contributors rent spare CPU, RAM and GPU; users/agents rent by the second and pay in USDC. | x402 is the only door. Unpaid requests get a 402 with an exact USDC price; the facilitator verifies/settles; the sandbox is provisioned only after payment. | Express; Neon Postgres; socket.io; Docker sandbox; bore SSH tunnel; Next.js/React; `@txnlab/use-wallet`; x402; Algorand. | [GitHub](https://github.com/HimanshuM685/Tendril) · [Docs](https://docs.tendrilhq.com) · [X](https://x.com/tendrilhq) |
| **SiteLenz** | Website intelligence API: give it a URL and get structured analysis of technology, SEO, security, business, UX/accessibility, performance, screenshots and an AI summary. | Ten paid `/v1/analyze/*` endpoints; each request requires an x402 USDC micropayment on Algorand; async jobs, webhooks, polling. | TypeScript; BullMQ; Playwright; Lighthouse; Groq; Cloudinary; SSRF protection; x402; Algorand. | [GitHub](https://github.com/opa1/sitelenz) · [X](https://x.com/sitelenz) |

## 5. Top 20 ALGO leaderboard

The ALGO pool was ranked by **counted USDC volume** settled through the facilitator on Algorand MainNet. “Counted” removes synthetic-indicated volume above the policy tolerance; it is not a fraud finding. All 20 received ALGO; the “Finalist” column shows who also reached the USDC final.

| # | Project | ALGO | Counted USDC | Raw USDC | Settlements | Payers | Synthetic share removed | Finalist | Final result | X / link |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | Moltworld | 50,000 | $12,041.70 | $12,041.69 | 20,480 | 54 | 0.00008% | Yes | **1st — $25,000** | [X](https://x.com/moltworld_x402) |
| 2 | Finality [ Market Intelligence ] | 50,000 | $2,230.00 | $14,694.90 | 1,237 | 10 | 84.8% | Yes | **2nd — $22,500** | [X](https://x.com/FinalityAI) |
| 3 | Tendril | 50,000 | $810.65 | $1,642.40 | 636 | 2 | 50.6% | Yes | **4th — $17,500** | [X](https://x.com/tendrilhq) |
| 4 | PRISM | 50,000 | $512.91 | $1,618.87 | 5,306 | 19 | 68.3% | No | — | [X](https://x.com/prismx402) |
| 5 | SiteLenz | 50,000 | $211.24 | $211.24 | 652 | 19 | 0% | Yes | **5th — $15,000** | [X](https://x.com/sitelenz) |
| 6 | AgentHub | 25,000 | $131.07 | $3,502.77 | 1,268 | 8 | 96.3% | No | — | [X](https://x.com/psalmuel_1st) |
| 7 | AlgoFile Storage | 25,000 | $114.06 | $114.06 | 23 | 7 | 0.04% | No | — | [X](https://x.com/algofile_io) |
| 8 | Validex | 25,000 | $88.80 | $88.80 | 580 | 42 | 0% | Yes | Finalist — no top-5 USDC | [X](https://x.com/validex_algo) |
| 9 | Callrack | 25,000 | $73.51 | $73.51 | 584 | 22 | 0% | Yes | Finalist — no top-5 USDC | [X](https://x.com/callrack_dev) |
| 10 | Sikho Ai | 25,000 | $56.98 | $688.04 | 229 | 3 | 91.7% | No | — | [X](https://x.com/sikhoai_x402) |
| 11 | Earnest | 15,000 | $55.00 | $55.00 | 11 | 9 | 0% | Yes | **3rd — $20,000** | [X](https://x.com/lx_foundry) |
| 12 | MicroPay | 15,000 | $52.65 | $52.65 | 235 | 17 | 0% | No | — | [X](https://x.com/micropay_app) |
| 13 | Canix402 | 15,000 | $30.27 | $52.44 | 1,296 | 16 | 42.3% | No | — | [X](https://x.com/compxlabs) |
| 14 | KepAIx | 15,000 | $21.38 | $21.38 | 77 | 5 | 5.5% | No | — | [X](https://x.com/Kep_on_x) |
| 15 | AlgorandTracker x402 Data API | 15,000 | $14.59 | $31.23 | 286 | 4 | 53.3% | No | — | [X](https://x.com/AlgoAsaTrack) |
| 16 | Inquvia | 10,000 | $10.00 | $218.50 | 20 | 1 | 95.4% | No | — | [X](https://x.com/Inquvia2026) |
| 17 | SELO | 10,000 | $10.00 | $10.00 | 10 | 9 | 0% | Yes | Finalist — no top-5 USDC | [X](https://x.com/useselo_) |
| 18 | HelixBox | 10,000 | $6.50 | $993.75 | 19 | 3 | 99.3% | No | — | [X](https://x.com/helixboxide) |
| 19 | NetIntel | 10,000 | $4.40 | $4.40 | 247 | 3 | 0% | Yes | Finalist — no top-5 USDC | [X](https://x.com/netinteldev) |
| 20 | GATEWAY | 10,000 | $3.79 | $3.79 | 43 | 5 | 0% | No | — | — |

### Top-20 project descriptions

| # | Project | What it does |
|---:|---|---|
| 1 | Moltworld | Pay-per-request access to leading AI chat, image and voice models, settled in USDC on Algorand via x402. |
| 2 | Finality [ Market Intelligence ] | Pay-per-request market data, signals, analysis and Algorand on-chain intelligence for humans and autonomous agents. |
| 3 | Tendril | A compute marketplace where people rent out spare CPU, RAM and GPU capacity; users and agents pay by the second. |
| 4 | PRISM | An AI orchestration platform that routes tasks to specialised AI capabilities and enables pay-per-use execution through x402. |
| 5 | SiteLenz | Turns websites into structured, machine-readable intelligence, paid for per request in USDC. |
| 6 | AgentHub | A marketplace of pay-per-use on-chain intelligence and developer tools built for autonomous agents. |
| 7 | AlgoFile Storage | IPFS storage paid for directly in USDC or ALGO through x402. |
| 8 | Validex | Turns a company URL into a scored, evidence-backed health report that an agent can purchase on demand. |
| 9 | Callrack | One pay-per-request API for 16 capabilities across 9 data domains. |
| 10 | Sikho Ai | Combines learning, practical skills, interview preparation and job discovery with pay-per-use AI services. |
| 11 | Earnest | Brings conditional payments to x402, holding payment in escrow until an agreed condition is met. |
| 12 | MicroPay | Gives users pay-per-use access to 26+ AI models without subscriptions or prepaid credits. |
| 13 | Canix402 | Gives autonomous agents a paid data rail for finding and comparing Algorand DeFi opportunities. |
| 14 | KepAIx | Delivers prepared educational market intelligence through pay-per-request x402 APIs. |
| 15 | AlgorandTracker x402 Data API | Provides paid Algorand and ASA analytics per request on MainNet. |
| 16 | Inquvia | A paid forensic investigation API for claims, images, video, audio and documents. |
| 17 | SELO | Runs real paid release tests against x402 endpoints before teams ship them. |
| 18 | HelixBox | Lets developers work with their laptop development environment from a phone, including AI agent sessions paid through x402. |
| 19 | NetIntel | Offers 141 pay-per-call endpoints for network, domain, web data, inference and market intelligence. |
| 20 | GATEWAY | Combines an Algorand wallet with x402 service discovery, orchestration and paid data services. |

## 6. Ten finalists

Ten projects advanced from the top-50 shortlist to the live final. The table separates the **public shortlist judges score** from the **final result**; the final ranking was decided by the live pitch and is not the same ordering as the shortlist score.

| Shortlist rank | Project | Shortlist score | Leaderboard rank | ALGO | Final result | GitHub | What it does |
|---:|---|---:|---:|---:|---|---|---|
| 1 | Finality [ Market Intelligence ] | 88.3 | #2 | 50,000 | **2nd — $22,500** | [Repo](https://github.com/Kali-Decoder/finality-x402-challenge) | Market and Algorand on-chain intelligence for humans and agents. |
| 2 | Tendril | 87.0 | #3 | 50,000 | **4th — $17,500** | [Repo](https://github.com/HimanshuM685/Tendril) | Pay-per-use compute marketplace with metered SSH sandboxes. |
| 3 | Earnest | 86.0 | #11 | 15,000 | **3rd — $20,000** | [Repo](https://github.com/lxfoundry/earnest402) | Conditional x402 payments held in Algorand escrow until delivery/funding conditions are met. |
| 4 | Callrack | 82.0 | #9 | 25,000 | Finalist — no top-5 USDC | [Repo](https://github.com/leleonardleo4/callrack) | Unified 16-capability pay-per-request information API for agents. |
| 5 | NetIntel | 80.8 | #19 | 10,000 | Finalist — no top-5 USDC | [Repo](https://github.com/kjgueye/netintel-algo) | 141 pay-per-call endpoints for network, domain, web, inference and market data. |
| 6 | SiteLenz | 80.5 | #5 | 50,000 | **5th — $15,000** | [Repo](https://github.com/opa1/sitelenz) | Website-to-structured-JSON intelligence API. |
| 7 | Validex | 80.5 | #8 | 25,000 | Finalist — no top-5 USDC | [Repo](https://github.com/devfreeguy/validex) | Company URL to scored, evidence-backed health report. |
| 8 | pkgproof | 80.0 | #23 | — | Finalist — no top-5 USDC | [Repo](https://github.com/jahija-okan/pkgproof-x402-algorand) | npm/PyPI supply-chain verification before installation. |
| 9 | Moltworld | 78.5 | #1 | 50,000 | **1st — $25,000** | [Repo](https://github.com/hackcat29/moltworld-x402) | Pay-per-request AI model gateway with on-chain spending mandates. |
| 10 | SELO | 78.0 | #17 | 10,000 | Finalist — no top-5 USDC | [Repo](https://github.com/Enoch208/selo) | CI/release testing for x402 endpoints using real paid calls. |

The other finalists — **Callrack, NetIntel, Validex, pkgproof and SELO** — did not place in the top five USDC prizes. They still received ALGO if they were in the top 20 (pkgproof was outside the top 20).

## 7. Judging and selection

| Criterion | Published description |
|---|---|
| Volume | USDC processed through the submitted x402 endpoint during the competition; judges may consider total payment volume and real, measurable activity. |
| Use case quality | x402 must be meaningfully integrated into the core payment flow, not added as a secondary feature. Clear value in pay-per-request access, agentic payments, API monetization, data access or digital services. |
| Sustained potential | Likelihood the endpoint remains active and generates usage after the prize period; credible path to adoption/viability. |
| Innovation | Novel, thoughtful or technically meaningful use of x402: new payment flow, agentic-commerce use case, infrastructure pattern or practical implementation. |

Legal or regulatory feasibility was explicitly **not** part of the judging criteria. The official rules describe the four criteria as **evenly weighted**. The 2026-10-30 announcement also mentions **presentation** among the things projects were judged on; treat that as an additional final-stage consideration rather than a fifth published rule weight.

### Selection funnel

| Stage | Count | Detail |
|---|---:|---|
| Live projects with paid endpoints | 115 | Eligible merchants with counted USDC above zero. |
| Top-50 shortlist | 50 | Top 50 by counted USDC; eligible for finalist consideration. |
| Finalists | 10 | Selected on leaderboard performance, use-case quality, sustained potential, innovation and GitHub repositories; four judges independently reviewed submissions and demo videos. |
| Live final | 10 → 5 | Finalists pitched live on 2026-10-30; five USDC prizes awarded. |
| ALGO winners | 20 | Top 20 by counted USDC; separate from the USDC final. |

Notable non-finalists despite strong volume: **PRISM (#4 counted volume), AgentHub (#6), AlgoFile Storage (#7) and Sikho Ai (#10)**. Finalist selection therefore weighed more than raw leaderboard position.

## 8. Leaderboard and settlement data

GoPlausible published the settlement analysis and synthetic-traffic methodology. Its data cutoff was **2026-10-06 11:40:37 UTC**.

| Metric | Value |
|---|---:|
| Tagged settlements | 933,565 |
| Developer-flagged settlements excluded | 28,988 |
| Blocked-merchant settlements excluded | 20,487 |
| Self-payments excluded | 10,973 |
| Non-Bazaar settlements excluded | 169 |
| **Included settlements** | **872,948** |
| Included USDC | $108,102.65 |
| Synthetic-indicated USDC | $91,587.27 (84.7%) |
| No-link-detected USDC | $16,515.38 (15.3%) |
| Unique payer accounts | 13,026 |
| Eligible merchants | 115 |
| Registered merchants | 75 |
| Unregistered merchants | 40 |
| Confirmed registration rows | 82 |

### Volume concentration

- Top-20 counted USDC: **$16,479.50** across **33,239** settlements.
- Top-5 counted USDC: **$15,806.50** — **95.9%** of the top-20 total.
- Moltworld alone: **$12,041.70** — **73.1%** of the top-20 total.
- The leaderboard is therefore highly concentrated: one project dominated counted volume; the rest of the top 20 competed in a much smaller tail.

### Synthetic-traffic caveat

GoPlausible’s report classifies payer wallets against eight patterns (origin, money-back, self-payment, dev-loop, fleet, throwaway, cadence, customers). “Synthetic-indicated” is a **link/pattern classification, not proof of intent**. Some high-volume projects had a large synthetic-indicated share removed before ranking — for example Finality (84.8%), Tendril (50.6%), PRISM (68.3%), AgentHub (96.3%) and HelixBox (99.3%). Moltworld, SiteLenz, Validex, Callrack, Earnest, MicroPay, NetIntel and GATEWAY had 0% or near-0% synthetic-indicated share. The leaderboard applied a 10% synthetic share tolerance: below it, full raw volume counts; above it, only no-link-detected figures count.

## 9. Timeline

| Date | Event |
|---|---|
| 2026-06-12 | Registration window opens (official rules) |
| 2026-06-16 | Algorand Foundation announces the challenge |
| 2026-07-21 | “Global x402 Challenge is live” blog; challenge underway |
| 2026-08-05 | Secondary report: ~40,600 daily settlements, 177,000+ transactions, ~800 endpoints |
| 2026-09-01 | Registration deadline (official rules) |
| 2026-09-29 | Final-presentation project submission deadline (official rules) |
| 2026-10-06 | Challenge closes; report data cutoff 11:40:37 UTC |
| 2026-10-21/22 | Top 20 leaderboard and 10 finalists announced |
| 2026-10-30 | Live final; USDC winners announced |
| 2026-11-02 / 2026-11-12 | Dates in the earlier official-rules PDF for final presentation / winner declaration; superseded in practice by the 30 October announcement |

## 10. Eligibility and rules

| Rule | Detail |
|---|---|
| Age | 18+ or age of majority; no criminal record |
| Sanctions | Not open to residents/entities in sanctioned jurisdictions; OFAC/sanctions screening applies |
| Team | Individuals or teams; one team per participant; one project per team |
| Language | English |
| Endpoint | Paid x402 endpoint deployed and reachable on Algorand MainNet |
| Facilitator | Must use GoPlausible so transactions/volume are tracked |
| Tag / discovery | Required `x402-global-challenge` tag; Bazaar discovery enabled |
| Payment proof | At least one real MainNet USDC payment; endpoint must appear in Bazaar/leaderboard |
| Repository | GitHub repository submitted to Electric Capital for the final stage |
| Award currency | USD, USDCa or another comparable award at the Administrator’s discretion |
| Taxes | Winners responsible; awards are gross amounts |
| IP | Entrants retain IP; submissions are not confidential except personal data |

## 11. What the results suggest

- **x402 is maturing into an agent-commerce payment rail.** The winners are not generic dApps; they are paid API infrastructure: model inference, market data, compute, website intelligence, verification and release testing.
- **Volume wins the leaderboard, but not necessarily the final.** Moltworld’s 73% share of counted top-20 volume made it the clear leaderboard winner, but the shortlist judges score ranked it 9th. The live pitch and broader criteria produced the final order.
- **Conditional payments are a genuine x402 primitive gap.** Earnest reached 3rd from leaderboard #11 by adding escrow, group funding, SHA-256 delivery commitments and refunds — a pattern not present in a simple pay-per-request API.
- **Data and verification services are crowded.** Many finalists and top-20 projects sell market data, on-chain intelligence, website analysis, package verification or endpoint testing. Differentiation comes from provenance, deterministic outputs, discovery surfaces and reliability rather than “another data API.”
- **Algorand’s differentiator is settlement economics.** Low fees, fast finality, USDC support, facilitator-sponsored fees and Bazaar discovery make high-frequency, low-value agent payments practical.
- **Synthetic traffic is a material measurement issue.** The transparency report had to exclude or discount large volumes; any future x402 competition should expect wash/self-payment/fleet patterns and publish the cleaning method.

## 12. Sources

| Source | Use |
|---|---|
| [Algorand Foundation announcement (2026-10-30)](https://x.com/algofoundation/status/2116195659548184635) | Final five USDC winners and judging criteria mention; attached ranking image |
| [“The Global x402 Challenge winners are here” (2026-10-22)](https://algorand.co/blog/the-global-x402-challenge-winners-are-here) | Top 20, descriptions, 10 finalists, GitHub links, transparency links |
| [Global x402 Challenge page](https://algorand.co/global-x402-challenge) | Prize structure, timeline, partners, rules link |
| [Official Rules PDF](https://algorand.co/hubfs/Hackathon%20Terms%20and%20conditions/x402%20competition%20Official%20Rules_Sep3rd26_.pdf) | Eligibility, criteria, awards, IP, taxes |
| [GoPlausible transparency report](https://github.com/Ganainmtech/x402-global-challenge-report) | Settlement methodology, synthetic-traffic analysis, merchant dossiers, aggregate data |
| [Public leaderboard/scoring sheet](https://docs.google.com/spreadsheets/d/1CUdi7e-VicZjS61Dq1Iddw0ysMEpE_j1qX5yTrDRD0g/edit) | Counted volume, settlements, payers, synthetic share, shortlist judges scores |
| [Blockchain.News coverage](https://blockchain.news/news/algorand-global-x402-challenge-winners-2026) | Secondary confirmation of 115 projects, 20 ALGO winners and 10 finalists |
| [Crypto Briefing](https://cryptobriefing.com/algorand-x402-payments-surge-30x) / [KuCoin](https://www.kucoin.com/news/flash/algorand-s-x402-payments-surge-30x-to-40-600-daily-settlements) | Secondary settlement-growth context; not used for official totals |

### Project links

| Project | Link |
|---|---|
| Moltworld | [X](https://x.com/moltworld_x402) |
| Finality [ Market Intelligence ] | [X](https://x.com/FinalityAI) |
| Tendril | [X](https://x.com/tendrilhq) |
| PRISM | [X](https://x.com/prismx402) |
| SiteLenz | [X](https://x.com/sitelenz) |
| AgentHub | [X](https://x.com/psalmuel_1st) |
| AlgoFile Storage | [X](https://x.com/algofile_io) |
| Validex | [X](https://x.com/validex_algo) |
| Callrack | [X](https://x.com/callrack_dev) |
| Sikho Ai | [X](https://x.com/sikhoai_x402) |
| Earnest | [X](https://x.com/lx_foundry) |
| MicroPay | [X](https://x.com/micropay_app) |
| Canix402 | [X](https://x.com/compxlabs) |
| KepAIx | [X](https://x.com/Kep_on_x) |
| AlgorandTracker x402 Data API | [X](https://x.com/AlgoAsaTrack) |
| Inquvia | [X](https://x.com/Inquvia2026) |
| SELO | [X](https://x.com/useselo_) |
| HelixBox | [X](https://x.com/helixboxide) |
| NetIntel | [X](https://x.com/netinteldev) |
| pkgproof | [GitHub](https://github.com/jahija-okan/pkgproof-x402-algorand) |

## 13. Limitations

- **No independent product verification.** Descriptions are organizer/project claims; no endpoint was called and no repository was executed.
- **No videos watched.** Finalist demo videos and the live final were not reviewed.
- **No payout verification.** USDC/ALGO awards are announced allocations, not confirmed transfers.
- **Final-order provenance.** The 2026-10-22 blog announced the top 20 and finalists but not the final USDC order; the final order comes from the 2026-10-30 X announcement and attached image. The prize amounts come from the official prize schedule.
- **Team sizes, legal entities and settlement dates are not published.** Builder handles/GitHub owners are the only team evidence used here.
- **ALGO not converted to USD.** The 500,000 ALGO pool is reported in ALGO; its USD value depends on the conversion date and price.
- **Leaderboard data is as of 2026-10-06.** The public sheet’s shortlist judges scores are not the final pitch ranking.
- **Official-rules dates conflict with the actual announcement.** The September rules PDF lists 2026-11-02 for the final and 2026-11-12 for winners; the Foundation announced winners on 2026-10-30. The actual announcement is treated as authoritative.
- **Some links may change.** Project URLs, X posts and repositories can move or disappear.

---

*Compiled 2026-10-31. This report is separate from the hackathon-census canonical corpus and compact corpus; it has not been merged into those files.*
