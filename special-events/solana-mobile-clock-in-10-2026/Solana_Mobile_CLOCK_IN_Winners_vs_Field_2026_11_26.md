# Solana Mobile CLOCK IN: winners versus the field

Study date: 26 November 2026. Data: the official winners post (10 November 2026), the launch post (8 September 2026), the public CLOCK IN site's rules text, public GitHub repositories and READMEs, and Solana RPC reads. This is a separate study. The winners are also in the census (`solana-mobile:clock-in-2026:*`).

## The event

CLOCK IN was Solana Mobile's hackathon with RadiantsDAO for mobile-first Seeker apps. Submissions opened on 8 September 2026. The launch post gave 8 October as the close; CoinDesk (via KuCoin) reports that submissions closed on 12 October, and winner repositories show commits up to 12 October. Every entry needed a working Android APK, a GitHub repository, a demo video and a pitch deck. Judges scored stickiness and product-market fit, user experience, innovation, and presentation. Pre-existing projects were allowed if they showed significant new mobile work, and only teams without VC or angel funding could win USDC.

Sources disagree on the entry count. The winners post's body says 659 apps, the same post's summary line says 469, and CoinDesk says 438. This study uses 659 as the upper bound.

Prizes: $125,000 USDC across ten ranked places ($30k, $25k, $20k, $15k, $10k, then five at $5k), a separate $10,000 SKR-integration prize, and an ORE matching award. ORE advertised $30,000 for ORE integrations among the top ten; one $10,000 award was paid, to Gali.

| Place | Project | Prize | What it is | Public code at the close |
|---|---|---|---|---|
| 1 | Sprouts | $30,000 | Round-up savings into SKR, stORE and lending, with an AI yield manager and a garden widget | Private (the APK repository says the source was shared with judges); public later |
| 2 | Vanna Protocol | $25,000 | Lending pools, leveraged long and short positions, one health indicator | None found |
| 3 | Glyf | $20,000 | Payments, token buys and calendar tools inside the phone keyboard | None found |
| 4 | Battle Cities | $15,000 | Tank base-defence game with seasonal leaderboards; SKR buys fuel | None found |
| 5 | Gali | $10,000 + $10,000 ORE | Open-world pixel game built on ORE's live mining board | Public |
| 6 | Mobiloot | $5,000 | SOL staking rewards pay a UK eSIM phone plan | Public |
| 7 | Polaris | $5,000 | Pay now or in four instalments; credit grows with on-time payments, daily check-ins and locked SKR | Public |
| 8 | OnePlan Travel | $5,000 | Group trip planner with a shared USDC vault and VietQR merchant payments | Public snapshot of the web3 part |
| 9 | Beatking | $5,000 | Rhythm game; gems craft or trade gear | None found |
| 10 | Envelope | $5,000 | Private payments with Token-2022 confidential transfers; proofs made on the phone | Public |
| SKR track | PAYtience | $10,000 in SKR | Name a target price and date, earn a premium up front (a covered-option style product) | Partial: mobile app and quote backend public; no on-chain program source or SKR code in them |

## How the field was found

GitHub search found 9,957 candidate repositories through 107 queries: repository and code searches for the event name, the Radiants site, Seeker, Mobile Wallet Adapter, Seed Vault, the dApp Store, SKR (including its mint address) and the Solana Mobile SDK packages. The full list is in `method/`. Each README was then classified:

- **explicit**: the README or description names CLOCK IN with the hackathon, Solana Mobile, Seeker or Radiants (161 non-winning projects);
- **likely**: "clock in" plus Seeker or Solana Mobile and Solana terms, created after 15 August (21);
- **possible**: a Seeker or Solana Mobile app that mentions a hackathon, created 1 September–13 October, naming no other hackathon (47);
- **probable**: a Solana app built for Seeker (it names Seeker, Mobile Wallet Adapter, Seed Vault or the dApp Store, or uses the Solana Mobile SDK packages, plus an Android client stack), created 1 September–13 October and naming no other hackathon, but not naming any hackathon either (177).

The probable tier is counted as entrants because Seeker development spiked during the event. Among Seeker apps found by the searches that have no date filter (Solana Mobile SDK package searches and GitHub topics), new repositories appeared at 2.5 a week from 1 June to 7 September, 14.8 a week from 8 September to 12 October, and 3.0 a week from 13 October to 25 November: about six times the background rate, falling back as soon as submissions closed. Most new Seeker apps from the window are therefore CLOCK IN builds, though some will not be. Earlier spikes in the same series (September 2024, February–March 2026) also line up with Solana Mobile hackathons.

That gives **406 non-winning projects** (411 repositories) and **11 winners**: 417 of the reported 659 entries, or 63%. Forks, mirrors, templates and repositories created after the close were dropped. Non-winner repositories were not cloned; only their READMEs were read. Winner repositories were cloned and measured at the last commit before 13 October 00:00 UTC.

Seven winning projects have public code to compare. With so few winners, the percentages below are directional only.

## What the winners did differently

**1. Most of the money went to closed code.** Places 1 to 4 ($90,000 of the $125,000) had no public source at the close. Sprouts kept its repository private and shared it with judges; Vanna, Glyf, Battle Cities and Beatking have no public repository at all. The rules asked for "a GitHub repository", not a public one. Public code was not what separated winners from the rest.

**2. Winners picked everyday money uses; the field crowded elsewhere.** Four of eleven winners are payment apps (Glyf, Polaris, OnePlan, Envelope), against 7% of the non-winning field. Two more turn yield into something consumers want (Sprouts' savings, Mobiloot's phone plan), and two are leverage or option products (Vanna, PAYtience). Games won three places (27%), close to their share of the field (19%). Several popular themes won nothing:

| Theme in the field (first 1,500 characters of README) | Non-winners (n=406) | Winners (n=11) |
|---|---|---|
| Quests, streaks, daily check-ins, loyalty, cashback | 84 (21%) | 0 |
| Games | 79 (19%) | 3 |
| Trading, swaps, perps, tokenized stocks | 68 (17%) | 2 |
| AI agents or assistants | 58 (14%) | 0 |
| Savings, staking, yield | 56 (14%) | 2 |
| Identity, attestation, proof of presence | 39 (10%) | 0 |
| Fitness and move-to-earn | 39 (10%) | 0 |
| Privacy and confidential payments | 36 (9%) | 1 |
| P2P and merchant payments | 28 (7%) | 4 |
| Prediction markets and betting | 27 (7%) | 0 |
| NFTs and collectibles | 22 (5%) | 0 |
| DePIN, NFC, sensors | 21 (5%) | 0 |

The event's name invited daily check-in apps, and that turned out to be the most crowded theme. Polaris is the only winner with a check-in, and there it feeds a credit limit rather than being the product.

**3. Every winner with public code shipped Expo / React Native, with a real on-chain program.**

| README or repository signal | Winners with code (n=7) | Confirmed non-winners (n=182) | All non-winners (n=406) |
|---|---|---|---|
| Expo / React Native client | 100% | 54% | 48% |
| Native Kotlin client | 0% | 32% | 24% |
| Program ID or address listed | 100% | 43% | 37% |
| Anchor program | 71% | 35% | 33% |
| Tests mentioned | 100% | 54% | 54% |
| Live app or demo link | 100% | 73% | 72% |
| APK or build link | 71% | 60% | 44% |
| Architecture / how-it-works section | 57% | 44% | 41% |
| Problem / why section | 14% | 35% | 25% |
| Video link in README | 0% | 19% | 12% |
| Explorer link | 0% | 27% | 20% |
| Mobile Wallet Adapter named | 71% | 90% | 75% |
| SKR named | 71% | 63% | 39% |
| AI feature in the product | 29% | 48% | 46% |
| AI tool disclosed in README | 0% | 9% | 10% |
| Median README length (words) | 2,004 | 1,348 | 1,229 |

The confirmed column is the cleaner comparison; the wider column adds the probable tier, whose READMEs by definition never name the event, so they are less likely to mention event-specific items such as SKR or an APK. The video and pitch deck went to the platform, not the README, so winners rarely linked them there. Pitch sections ("the problem", traction) did not mark winners either. What did was a program that exists on-chain: every winner with code listed an address, and the RPC checks below confirm it.

**4. Devnet was enough.** At the close, the programs of Envelope, OnePlan, PAYtience, Mobiloot, Polaris and Gali were executable on devnet, each with its first transaction on or before 12 October. Two winners touched mainnet before the close. Sprouts' leash program was on mainnet from 5 October; Gali's player deploys and claims are plain instructions on ORE's mainnet board, while Gali's own program is on devnet. Envelope's vault program reached mainnet only on 19 November, after judging.

**5. Builds were short, mostly solo and often AI-written.** Every public winner repository starts after 8 September, except OnePlan's snapshot, which has two commits from 22 August; the rules allowed existing products. Each repository has one commit author by the close, except Polaris and OnePlan with two. Commits carrying an AI co-author trailer: Polaris 676 of 694, Sprouts 671 of 694, Mobiloot all 36, PAYtience all 5; Gali and Envelope none. The two largest winners (Sprouts and Polaris, each about 690 commits) were built in about two and a half weeks.

**6. SKR integration was common, so it didn't set winners apart.** 63% of confirmed non-winners name SKR (39% across all non-winners). The SKR-track winner, PAYtience, names it in neither public README nor its public code at the close, so its SKR integration is not visible from public sources. Partner protocols don't separate the groups either: 74% of confirmed non-winners and 71% of winners with code name at least one (Jupiter, Pyth, Helius, Phantom and others).

## Caveats

- Only seven winners have public code, so the comparison is a description, not a statistical test.
- About a third of entries are not in the field set. Entries without a public repository, or whose README names neither the event nor Seeker, cannot be found this way. The field skews towards builders who document publicly.
- The probable tier is inferred from timing and stack, not from an event mention. Some of its 177 projects will be unrelated Seeker apps or entries to other events held at the same time, such as Stocklana (deadline 25 September).
- Themes and signals are pattern matches on README text. "Mainnet" and "devnet" matches are mentions, not deployments, so this study relies only on the RPC checks for networks.
- One account, nickthelegend (the Polaris builder), has five public repositories labelled as CLOCK IN builds (Polaris plus four others). The rules forbid multiple submissions per person. Whether the others were submitted, or by other team members, is not known.
- No demo video was watched, no app was installed and no project code was run.

## Files

`participants_index.csv` / `.json` (one row per repository, with group and signals), `study_summary.json`, `winners_repo_metrics.json`, `readmes/winners/` (READMEs at the last commit before the close), `readmes/non_winners/` (READMEs retrieved on 26 November 2026), and `method/` (search queries and RPC checks).
