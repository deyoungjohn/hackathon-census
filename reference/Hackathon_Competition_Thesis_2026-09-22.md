---
document_type: hackathon_competition_decision_thesis
schema_version: "1.0"
as_of_utc: "2026-09-22"
decision_scope:
  - Monad Metropolis
  - BNB Hack: Tokenized Stocks Edition
  - Colosseum Crypto World's Fair
monitoring_only:
  - Bitget AI x Crypto Hackathon
primary_recommendation: Monad Metropolis
primary_recommendation_status: conditional_on_age_and_organizer_eligibility_confirmation
secondary_recommendation: BNB Hack: Tokenized Stocks Edition
secondary_recommendation_status: conditional_on_age_legal_and_financial_platform_eligibility
colosseum_status: blocked_unless_written_case_by_case_age_approval_is_obtained
decision_confidence: moderate
---

# 2026 Hackathon Competition Thesis

## 1. Decision

**Compete in Monad Metropolis if the organizer confirms that the entrant satisfies its age and jurisdiction rules.** It has the best current fit with the patterns in the winner corpus: a product can combine AI and Web3, the four tracks permit differentiated positioning, sponsor technology can be made load-bearing, and the available evidence does not require a financial-platform account or a live-market trading demonstration.

**Treat BNB Hack: Tokenized Stocks Edition as the second choice, and only proceed if every age, jurisdiction, account, and financial-service condition is independently satisfied.** Its judging rubric is unusually explicit and the narrow theme reduces problem ambiguity, but the required tokenized-stock integration, BSC mainnet demonstration, and self-funded-wallet requirement create legal, operational, and eligibility risks. This document does not recommend or instruct an underage entrant to access a financial or trading service.

**Do not plan around Colosseum unless Colosseum gives written case-by-case permission.** The official rules require an entrant to be at least 18 or the age of majority, whichever is older, but permit a prospective underage entrant to request an individual determination. Even if permission is granted, it is the highest-competition option and is better understood as a startup/fundraising campaign than as the easiest route to a hackathon win.

**Bitget is monitoring-only.** Its submission deadline has passed. Its winner announcement is relevant to the census, not to the present competition decision. Because its rewards and participation infrastructure involve a trading platform, no participation or account-access recommendation is made here.

## 2. Machine-readable decision object

```json
{
  "as_of": "2026-09-22",
  "decision": {
    "first_choice": {
      "event": "Monad Metropolis",
      "status": "conditional",
      "hard_gate": "obtain organizer confirmation of age and jurisdiction eligibility before entering",
      "reason": "strongest fit with observed AI-Web3 winner patterns and lowest observed financial-platform dependency"
    },
    "second_choice": {
      "event": "BNB Hack: Tokenized Stocks Edition",
      "status": "conditional_high_risk",
      "hard_gate": "confirm age, jurisdiction, account, and financial-service eligibility without circumvention",
      "reason": "clear rubric and narrow scope, offset by mainnet, wallet-funding, and tokenized-stock constraints"
    },
    "third_choice": {
      "event": "Colosseum Crypto World's Fair",
      "status": "blocked_without_written_permission",
      "hard_gate": "written case-by-case approval under the official age rule",
      "reason": "official adult-age rule plus very high observed competition"
    },
    "monitor_only": {
      "event": "Bitget AI x Crypto Hackathon",
      "status": "submissions_closed",
      "reason": "retain only for winner-announcement extraction"
    }
  }
}
```

## 3. Decision standard

The ranking uses hard gates before comparative scoring.

The canonical census's USD 1,000–100,000 extraction band is not used as a live-entry disqualifier here. That band controls which completed events enter the historical corpus; it does not imply that a builder should avoid a currently open event above USD 100,000. The historical corpus is used for winner-pattern evidence, while the live decision uses eligibility, fit, competition evidence, execution cost, and timing.

1. **Eligibility gate:** published age, jurisdiction, team, and platform conditions must permit participation. Unknown age eligibility is not treated as permission.
2. **Safety and legal-operability gate:** an option is not recommended when participation depends on access to a restricted financial product or service that the entrant cannot lawfully use.
3. **Time gate:** the submission deadline must remain open long enough to build and document a credible product.
4. **Evidence gate:** the recommendation must be supportable by official event evidence plus the canonical winner corpus. Unknown registrations or submissions remain unknown; they are not estimated.
5. **Fit comparison:** among options that pass the gates, prefer the event whose tracks, judging, deliverables, and technical demands match recurring traits in rewarded projects.

No numeric “chance of winning” is reported because Monad and BNB do not currently publish registrations or submissions, while Colosseum publishes builders rather than final eligible submissions. Converting those incomparable denominators into probabilities would be false precision.

## 4. Existing-corpus evidence

The canonical corpus contains **13 hackathons and 77 officially rewarded projects** as of 2026-09-22. The figures below were computed directly from `hackathons.jsonl` and `projects.jsonl`; they describe the selected winner corpus, not all entrants.

| Observed winner trait | Count | Share of 77 projects | Decision implication |
| --- | ---: | ---: | --- |
| AI is the core product role | 49 | 63.64% | An AI-native product is well represented among recorded winners. |
| Web3 is the core product role | 74 | 96.10% | Blockchain functionality should be central, not cosmetic. |
| Sponsor technology is load-bearing | 77 | 100.00% | The sponsor integration should be required for the product's main value proposition. |
| High or very-high assessed complexity | 61 | 79.22% | A shallow wrapper is poorly aligned with the observed winner set. |
| Public repository recorded | 43 | 55.84% | A clear repository strengthens verifiability, but missing corpus links are not proof of private code. |
| Public demo recorded | 18 | 23.38% | A working demo is valuable; missing links must not be interpreted as no demo. |
| Pre-event public commit verified | 13 | 16.88% | Starting during the event remains normal in the observed data; prior code is not required for most recorded winners. |
| Deployed contracts verified | 20 | 25.97% | Deployment matters when the product needs it, but it is not universal across winning projects. |

Two prior BNB events show why organizer reputation cannot substitute for event-specific competition data:

- `bnb:us-college-hackathon:2026` recorded 51 registrations, about 4 submissions, and 3 rewarded projects.
- `bnb:good-vibes-only:2026` recorded 617 registrations, 239 submissions, and 9 rewarded projects, an observed rewarded-project share of 3.77%.

Therefore, no low-competition assumption is made for the Tokenized Stocks event until its own registration and submission counts are published.

## 5. Current-event comparison

| Factor | Monad Metropolis | BNB Tokenized Stocks | Colosseum World's Fair |
| --- | --- | --- | --- |
| Build/submission window | 2026-09-01 to 2026-10-13 | 2026-09-16 to 2026-10-11 | 2026-09-14 to 2026-10-12 |
| Announced results timing | 2026-11-03 | Week of 2026-10-26 | By 2026-12-05 |
| Advertised opportunity | More than $250,000 | $20,000 | $840,000 prizes plus a stated $2.5M seed-funding program |
| Tracks | 4 | 1 | 8 named ecosystem tracks plus global awards |
| Published award structure | $30,000 per track, $25,000 grand prize, sponsor bounties; total unique winner count not verified | Five main placements plus two $2,000 special prizes; special prizes may overlap | 20 next-project awards, grand/public-goods/university awards, and 60 named track slots; overlap is possible |
| Competition evidence | Registrations/submissions not published in retrieved evidence | Registrations/submissions not published in retrieved evidence | 5,316 builders displayed on the event platform as of 2026-09-22; Spring 2026 reported 2,858 submissions |
| Solo participation | Reported as permitted by the official announcement's linked event summary; exact official terms should be checked | Explicitly allowed | Explicitly allowed, but one team and one submission only |
| Existing work | Not verified in accessible official terms | Existing product can qualify through a new integration | Pre-existing code is permitted if disclosed; judging is focused on competition-period work |
| Main judging signal | Exact official rubric not retrieved | Technical execution 30%; creativity 25%; developer-experience report 25%; UX 20% | Functionality/code, market impact, novelty, UX, open-source/composability, and business/team execution |
| Age/eligibility status | Age rule not verified; confirmation required | Age, jurisdiction, account, and service eligibility require confirmation | Officially 18/age-of-majority minimum unless case-by-case permission is granted |
| Financial-platform dependency | No such dependency found in retrieved evidence | Material: tokenized stocks, BSC mainnet demonstration, and entrant-funded wallet | No trading-platform account dependency found in the core rules |
| Best interpretation | Best fit if eligibility is confirmed | Narrower, rubric-driven alternative with material eligibility risk | Highest-upside but highest-competition startup program; presently blocked by age rule |

## 6. Thesis by event

### 6.1 Monad Metropolis — conditional first choice

The case for Monad is based on fit, not on an invented odds estimate.

- Its four tracks allow a project to target a specific judge narrative rather than compete in a single narrow financial-product category.
- The Trust/Identity/AI Infrastructure and Consumer Products/Payments tracks align especially well with the corpus: 63.64% of recorded winners use AI as a core component, 96.10% use Web3 as a core component, and every recorded project uses sponsor technology in a load-bearing way.
- The stated sponsor-bounty structure creates more ways to differentiate, but the exact number of independently rewarded projects is not yet verified. It must not be converted into a probability.
- The deadline leaves roughly three weeks from this thesis date. That is short but workable for a focused prototype, especially because the corpus does not show that pre-event public commits are a universal prerequisite.
- Available official evidence confirms the pool, tracks, deadline, and winner date. The exact official age rule and judging rubric were not retrievable from the event page during this review, so eligibility confirmation is a mandatory pre-entry action.

The strategic build thesis is: choose one painful user problem; make Monad essential to the solution; use no more sponsor technologies than can be made genuinely load-bearing; produce a working end-to-end path; and explain the product's differentiation in the vocabulary of the selected track. This is a product-selection principle, not a guarantee of winning.

### 6.2 BNB Tokenized Stocks — conditional second choice

BNB offers the clearest scoring model. A team can explicitly allocate effort to technical execution, creativity, the required developer-experience report, and UX. Its seven named award slots provide multiple recognition paths, although special prizes may stack with main placements, so seven slots do not prove seven unique winners.

The disadvantages are more important for the current entrant:

- The project must make tokenized stocks central and use BNB Smart Chain mainnet.
- The rules require a small live demonstration after dry-run testing and state that teams fund their own wallets.
- The geographic exclusion list is substantial.
- Any required financial-service account or tokenized-asset access must be independently verified as legally available to the entrant. No workaround, concealment, or eligibility bypass is acceptable.

If all eligibility gates are affirmatively satisfied, BNB becomes attractive for a builder who can deliver a reliable integration and unusually strong documentation. If any gate is uncertain, choose Monad instead.

### 6.3 Colosseum — do not enter without written permission

Colosseum has the largest published opportunity and the broadest reward surface, but that does not make it the best near-term competition target.

- The platform displayed 5,316 builders on 2026-09-22, and the preceding Spring 2026 competition reported 2,858 submissions.
- The rules evaluate market size, business plan, team execution, and likely user impact in addition to code and UX.
- The process can include shortlisting and interviews, and accepted accelerator teams may receive $250,000 in pre-seed funding. This is founder selection, not merely a prototype contest.
- Most decisively, the official rules impose an adult-age gate, subject only to an individual written determination from the organizer.

If permission is obtained, Colosseum can be reconsidered for long-term startup value. It should still rank below Monad for probability-adjusted near-term execution because the observed competitor pool is much larger and the evaluation surface is broader.

### 6.4 Bitget — monitoring only

The Bitget AI x Crypto Hackathon launched on 2026-09-03, closed submissions on 2026-09-21, scheduled public voting for 2026-09-22 through 2026-09-28, and scheduled winners for 2026-10-08. It advertised $50,000 in rewards across Alpha Factory, Agentic Trading, and AI Trading Desk themes. Some prize categories can overlap, so award-line count is not a unique-winner count.

The deadline has passed. On 2026-10-20, the research task should verify whether the complete rewarded-project roster is public and append qualifying records to the canonical corpus. No participation recommendation is made.

## 7. Required action sequence

1. Ask Monad for explicit confirmation that the entrant satisfies its age and jurisdiction requirements. Do not begin registration on an assumption.
2. If confirmed, choose Monad as the primary target and select one track before product design.
3. Consider BNB only after receiving affirmative confirmation of every age, jurisdiction, account, and financial-service condition. If confirmation is incomplete, do not proceed.
4. Do not enter Colosseum unless written case-by-case permission is granted under its rules.
5. Treat Bitget solely as a future winner-data extraction target.
6. Recompute the ranking if an organizer publishes registration counts, materially changes a deadline or award structure, or clarifies age eligibility.

## 8. Scheduled winner-announcement check specification

Check date: **2026-10-20 at 08:00 Africa/Lagos**.

Events:

1. Monad Metropolis
2. BNB Hack: Tokenized Stocks Edition
3. Colosseum Crypto World's Fair
4. Bitget AI x Crypto Hackathon

For each event:

- verify whether the event has concluded;
- verify whether judging has concluded;
- verify whether the complete officially rewarded roster is public;
- if all three conditions are satisfied, extract every canonical hackathon field and every rewarded-project field, reconcile prize allocations, create stable IDs, preserve the two-way hackathon/project relation, append or upsert the canonical JSONL, regenerate derived artifacts, synchronize Notion, and validate the corpus;
- if any condition is not satisfied, keep the event deferred with the next expected result date and source evidence;
- never infer unannounced winners from finalists, public votes, partial celebratory posts, or prize-slot counts.

The 2026-10-20 check is expected to find Bitget results if the announced timetable was met. Monad's announced results date is 2026-11-03, BNB's is the week of 2026-10-26, and Colosseum's is by 2026-12-05, so those events may correctly remain deferred.

## 9. Provenance registry

Facts are assigned source IDs so another agent can trace every material claim.

| Source ID | Source | Authority | Material claims used |
| --- | --- | --- | --- |
| C1 | `hackathons.jsonl`, canonical local corpus, validated snapshot dated 2026-09-22 | Canonical project evidence | 13-event total; event-level registrations, submissions, and winner counts |
| C2 | `projects.jsonl`, canonical local corpus, validated snapshot dated 2026-09-22 | Canonical project evidence | 77-project total and winner-trait aggregates |
| M1 | https://monad.xyz/developers/hackathons/metropolis | Official event page | Event identity; page was not fully retrievable during review |
| M2 | Official Monad announcement indexed at https://x.com/monad/status/1962929064660381830 | Official organizer social source | More than $250,000, four tracks, 2026-10-13 deadline |
| M3 | https://www.risein.com/bootcamps/monad-metropolis | Linked event-program summary | Six-week global online format, track details, solo/team participation, schedule, prize outline, sponsor list |
| B1 | https://www.bnbchain.org/en/hackathons/tokenized-stocks?tab=prizes | Official event page | Dates, online status, prize structure, judging weights, solo participation, restrictions, deliverables, mainnet demonstration requirements |
| B2 | https://www.bnbchain.org/en/blog/bnb-hack-tokenized-stocks-edition | Official organizer blog | Theme, schedule, judging, submission requirements, existing-product integration allowance |
| S1 | https://colosseum.com/worldsfair | Official event platform | Event identity, dates, current displayed builder count, tracks, prizes |
| S2 | https://arena.colosseum.org/hackathon-rules.pdf | Official rules | Age rule, one-team/one-submission rule, judging criteria, pre-existing-code rule, result deadline |
| S3 | https://colosseum.com/hackathon | Official organizer archive | Spring 2026 project count and prior-event scale context |
| G1 | Official Bitget AI x Crypto Hackathon announcement and event page, retrieved 2026-09-22 | Official organizer source | 2026-09-21 submission deadline, voting period, 2026-10-08 results date, $50,000 pool, theme and award structure; direct participation link intentionally omitted from this decision document |

## 10. Evidence limitations

- Monad's official page could not be fully extracted during this review. Official announcement metadata and its linked event-program summary support the current facts, but official terms remain the controlling authority.
- Monad and BNB registrations and submissions were not published in the retrieved evidence. Their win probabilities are unknown.
- Colosseum's displayed builder count is not the same as eligible submissions. It is used only as a competition-scale signal.
- Prize slots can overlap. This thesis does not equate award-line count with unique winners unless the organizer says they are mutually exclusive.
- The canonical corpus contains rewarded projects only. It can identify recurring winner traits but cannot, by itself, prove that those traits cause success.
- Event terms can change. Revalidate deadlines, eligibility, and prize rules immediately before any decision or submission.
