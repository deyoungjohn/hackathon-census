# Monad Metropolis: what the winners did differently

16 November 2026 · Young John

This is a separate field study. Its results are not part of the canonical census, which holds the winners themselves (22 award units, 43 records).

## Answer

The track winners and the bounty winners won in different ways.

**Bounty winners won on proof.** Partner bounties went to projects that showed the sponsor's technology working on chain:

- 70% of them linked Monad mainnet activity in their README at the deadline, against 32% of non-winners.
- 45% linked specific transactions, against 32% of non-winners.
- Their median README held 6 explorer links; the median non-winner README held 1.
- 75% named three or more sponsor technologies, against 46% of non-winners.

**Track winners won on the idea and the user.** Of the seven track and champion winners with public code, only one claimed Monad mainnet at the deadline, and five were testnet-only. Their READMEs looked much like the field's. What set them apart was where they aimed:

- Three of the 13 track and champion awards went to markets for compute: PIRY (GPU rental-price hedges), Agate (an onchain price for GPU-hours) and Corpus, the grand champion (tokenized compute machines). Only 15 of 574 non-winning projects (3%) worked on compute.
- Three more went to games that make trading or prediction feel like play: Rip Trade, Chart Arena and Makeo.
- The most crowded theme won no track award. Identity, reputation and ERC-8004 trust layers appear in 183 non-winning READMEs (32%). Those that won took sponsor bounties instead (Kanmani, Moolam).

The track rubric explains part of this. Founder & Market Readiness (25%) and Traction & Path Forward (20%) together outweighed Technical Execution (20%).

**Some signals did not separate winners from the field.** A live demo link appeared in 96% of cash winners and 84% of non-winners. A listed contract address appeared in 74% and 72%. Claiming a track (37% vs 36%) and mentioning tests (81% vs 72%) did not separate them either.

**Confidence is moderate for bounties and low for tracks.** Only 7 of the 13 track and champion winners have public code, and 10 cash-winning projects have no public repository at all. The comparison uses READMEs, not code, for non-winners.

## The field

Monad's winners article (11 November) reports 885 teams and 1,256 builders from 76 countries. The hackathon platform shows projects only to signed-in users, and its robots.txt disallows them, so the field was rebuilt from GitHub.

305 GitHub repository and code searches returned 15,343 distinct repositories. They used the event name, URL and track names, bounty titles, sponsor names and date-sliced Monad queries. Each candidate's README was read and classified:

| Class | Repositories | Rule |
| --- | ---: | --- |
| Explicit entry | 565 | README or description names Monad Metropolis, its URL, or a Metropolis track with Monad |
| Likely entry | 36 | Mentions Metropolis and Monad as a chain, created from August 2026 |
| Possible | 39 | A Monad hackathon repository created during the build window without a Metropolis mention; not used |
| Unrelated | 5,623 | Metropolis-Hastings samplers, Haskell monads, lists, unrelated code hits |

After removing forks and the aggregator copies (below), and merging one team's front-end and back-end repositories, the study has **574 non-winning projects and 32 winning projects with public code**. Adding the 10 cash winners without public code gives **616 of 885 teams (70%)**.

The sample is biased toward teams that published a repository naming the event. Teams that kept code private are missing, as are teams whose README names neither Metropolis nor its tracks.

| Group | Projects in study | Notes |
| --- | ---: | --- |
| Track and champion winners | 7 of 13 | No public repository for Agate, Rip Trade, Chart Arena, rizz.town, Makeo and XooX |
| Cash bounty winners (not track winners) | 20 of 24 | No public repository for Money Moves, Orbital, Invoices on Monad and Pact |
| Credits-only bounty winners | 5 of 8 | Kept apart; not in the census |
| Non-winners | 574 | 209 declared a track: Trust, Identity & AI 83, Consumer & Payments 54, Onchain Finance 54, Social 18 |

Five winners are public only as copies in **CryptoInnovators**, a GitHub organization that republishes hackathon winners' code: Eros Markets, Tab, jagomoko, Trendr and Desk. The copies were created on 11 November, the announcement day. **PayZoll** is public only as a front-end copy in another aggregator, **Blockchains**. Their histories were used; their creation dates were not.

## Winners and the field, side by side

Winners are scored on their README at the last commit before the 14 October 03:59 UTC deadline. Non-winners are scored on their current README, because their repositories were not cloned. Percentages are shares of projects in each group.

| README signal | Track & champion winners (7) | Cash bounty winners (20) | All cash winners (27) | Non-winners (574) |
| --- | ---: | ---: | ---: | ---: |
| Monad mainnet claim or mainnet explorer link | 14% | 70% | 56% | 32% |
| Testnet only | 71% | 30% | 41% | 60% |
| Transaction link | 14% | 45% | 37% | 32% |
| Contract address | 57% | 80% | 74% | 72% |
| Median explorer links | 2 | 6 | 4 | 1 |
| Three or more sponsor technologies named | 43% | 75% | 67% | 46% |
| Architecture or how-it-works section | 71% | 70% | 70% | 58% |
| Video link | 29% | 25% | 26% | 17% |
| AI coding tool disclosed | 57% | 45% | 48% | 36% |
| Live app or demo link | 86% | 100% | 96% | 84% |
| Tests mentioned | 71% | 85% | 81% | 72% |
| Problem or why section | 57% | 50% | 52% | 48% |
| Traction or user-testing claim | 14% | 15% | 15% | 12% |
| Track declared | 29% | 40% | 37% | 36% |
| Median README words | 1,900 | 2,480 | 2,210 | 1,645 |

From GitHub metadata, which is comparable across groups:

- The median cash winner's repository was 5.4 MB, against 2.3 MB for non-winners.
- Half of the non-winning repositories were created in the last week before the deadline (from 6 October).

## Ideas

Themes for the 13 track and champion winners were coded by hand from the official one-line descriptions. Non-winner themes are keyword tags on the README, so they over-count projects that mention a theme in passing.

| Theme | Non-winners mentioning it (of 574) | Track & champion winners (of 13) | Where winners sit |
| --- | ---: | ---: | --- |
| Identity, reputation, ERC-8004 | 183 | 0 | Kanmani (Cleanverse) and Moolam (Chainlink) won bounties |
| Agent payments, x402 | 108 | 3 | Aria (ads for AI apps), Tab (credit for agents), Corpus |
| Payments and remittance | 104 | 1 | PayZoll; Henad (Agora) and Kova (Aurora Intents) won bounties |
| Perps and trading | 94 | 4 | Eros Markets, PIRY (capped hedges traded on Kuru), Rip Trade, Chart Arena; Perpl tools won the Perpl bounties |
| Games | 45 | 3 | Rip Trade, Chart Arena, Makeo |
| Security and audits | 43 | 0 | — |
| Compute and GPU markets | 15 | 3 | PIRY, Agate, Corpus (Rackrate won the Chainlink bounty) |
| Launchpads and tokens | 20 | 1 | XooX |
| Prediction markets | 18 | 2 | Eros Markets, Makeo |

Compute markets stand out most. Few entrants built them, and they took the grand champion and two of three Onchain Finance awards. Rackrate, which won the Chainlink bounty with GPU-rental forwards, links press reports of exchanges preparing GPU-rental futures.

## What the winners' code shows

The winners' repositories were cloned and read at the deadline commit. These figures have no non-winner counterpart, because non-winners were not cloned.

| Measure (median) | Track & champion (7) | Cash bounty (20) |
| --- | ---: | ---: |
| Commits by the deadline | 181 | 182 |
| Source lines | 28,931 | 38,423 |
| Test files | 74 | 51 |
| Solidity files | 9 | 10.5 |
| First public commit | 29 Sep | 3 Oct |

- 22 of the 27 cash winners use Foundry, and 16 run CI workflows.
- 10 carry AI co-author trailers in their commits.
- 19 kept committing after the deadline, which is why winners are scored on their deadline READMEs.

Public history is a weak guide to when work happened:

- **Corpus** (grand champion): first public commit on deadline day, 15 commits in total. It extends an existing pricing business.
- **PIRY**: first commit on 11 October.
- **PerplScope**: one commit, made after the deadline.
- **Trendr**: evenly spaced timestamps from 1 September 09:00, which suggests a rewritten history.
- **Levra**: 615 commits all dated 13 October.
- **PayZoll**: history back to July 2025. The rules allowed existing projects if the work shown was new.

Judges were told to verify work by other means, and open source was not required.

## Method and limits

- **What judges saw that this does not:** demo videos, the platform write-ups and pitch materials, the live apps, and the code of the 10 winners without public repositories. No video was watched, no app was used and no code was run.
- **Non-winners are judged by README only**, at its current version, by the user's instruction. Some non-winners also edited their READMEs after the deadline; 20 non-winning repositories were first created after it.
- **Signals are text matches**, not verified facts. On-chain claims were checked only for winners (Monad RPC, 16 November). That check found pre-deadline mainnet activity for Kanmani, Moolam and Levra, and testnet activity for PIRY, Sigilo, Spoke and Isotherm. Every transaction Kova links is dated after the deadline.
- **Winner identities.** Matching Trendr and Likeness to the two $2,500 Mera bounties is an inference. A Metropolis repository named PACT MARKETS exists but does not match the Aurora Intents winner "Pact" and was left out of both groups.
- **Not part of the census:** these results are kept out of the canonical corpus.

Files in this folder:

- `participants_index.csv` and `participants_index.json`: the per-repository signals.
- `winners_repo_metrics.json`: the winner code metrics.
- `readmes/`: the READMEs, at the deadline for winners and current for non-winners. Three 64-character private-key values in non-winner READMEs were replaced with `0x<redacted>`.
- `method/`: the search queries and the on-chain checks.

Sources: [Metropolis page and winners](https://monad.xyz/developers/hackathons/metropolis), [Monad, "Meet the Metropolis Winners" (X, 11 Nov 2026)](https://x.com/monad/status/2120551113610953111), [Rise In event summary](https://www.risein.com/monad/monad-metropolis-hackathon). Participant repositories are listed in `participants_index.csv`.
