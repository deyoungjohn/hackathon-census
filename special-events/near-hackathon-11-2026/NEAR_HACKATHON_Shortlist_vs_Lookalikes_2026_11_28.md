# NEAR HACKATHON: shortlisted projects versus same-idea entrants

Study date: 28 November 2026. Data used:

- the shortlist (75 projects in 13 tracks), published by Illia Polosukhin on 27 November 2026 and supplied by the user;
- the official public project directory at nearhackathon.com (2,454 entries, read on 27–28 November);
- the event's HACKATHON.md rules and FAQ;
- public GitHub repositories and READMEs.

This is a separate study. Winners have not been announced, so nothing here is in the census yet.

## The event

- **Dates.** NEAR HACKATHON ran from 1 to 14 November 2026. The deadline was 14 November at 23:59 UTC and judging ran from 16 to 18 November.
- **Prizes.** A $55,000 grand prize, plus first, second and third places ($10,000 / $3,000 / $2,000) in each of 13 tracks, all paid in NEAR.
- **Rules relevant here.**
  - Repositories had to be public by the deadline.
  - The README had to work for a machine reader and for humans, with "do X, see Y" steps.
  - Claude Code and Codex screen the entries first, and humans decide (FAQ Q-017).
  - Existing products are allowed if the new work is kept separate (Q-002/003).
  - Each person may enter at most two projects, and must disclose both (Q-015).
  - Testnet deployments are allowed (Q-010).
- **Shortlist.** The 75 projects were chosen from "more than 2,500" submissions. The directory lists 2,454, so about 3% of entries made the shortlist.

## What was collected

- **Finalists.** A public repository was found for 73 of the 75 finalists, and all 73 were cloned. No public code was found for Last Call or Code Blue ($ROSC).
  - Each clone was measured at its last commit before 15 November 00:00 UTC, and that version of the README is saved in `readmes/finalists/`.
  - Twelve repositories were matched through the directory's X post or the builder's account. Four were corrected by hand after the first match pointed to the wrong team (PatchBond, Warrant, NEAR Books, KAMERTON).
- **Field.** 135 GitHub searches returned 6,250 repositories, which were sorted into four classes:
  - "explicit" (2,019): the README names NEAR HACKATHON or its tracks;
  - "probable" (852): a NEAR project created during the event that names no other event;
  - "directory_name_match" (17);
  - "unrelated" (3,362), which were dropped.

  That leaves a field of 2,818 non-finalist repositories, and 2,085 of them share a name with a directory entry. The directory itself gives no repository links, so this field covers the entrants who documented publicly.
- **Look-alikes.** These are non-shortlisted projects with a similar idea or pitch.
  - Each field README's opening summary was compared with each finalist's pitch and opening summary using TF-IDF cosine similarity. The score is 0.5 × summary similarity + 0.5 × pitch similarity, multiplied by 0.8 when the tracks differ. Generic NEAR terms were removed first.
  - A look-alike was kept if its score was at least 0.09, its track was not known to differ, and no more than eight were kept per finalist.
  - Five pairs were then excluded: four look-alikes belonged to the finalist's own GitHub account (for example 10kobo's own frontend), and one was a ZECATHON entry.
  - The result is 368 pairs and 327 repositories (325 with a README), covering 68 finalists. Their READMEs are in `readmes/lookalikes/`.
  - Pairs are tiered by score: strong ≥ 0.15, moderate 0.11–0.15, weak below 0.11.

## What the shortlisted projects did differently

The README signals below are pattern matches (the definitions are in `method/signals.py`). The "paired gap" compares each finalist with its own look-alikes: the finalist's 0/1 value minus the share of its look-alikes that have the signal, averaged over finalists, in percentage points. The strict column repeats the paired gap using only pairs scoring 0.12 or more (182 repositories, 57 finalists).

| README signal | Finalists (n=73) | Look-alikes (n=327) | Whole field (n=2,818) | Paired gap | Strict gap |
|---|---|---|---|---|---|
| Keyless or locked account (access keys deleted) | 48% | 20% | 15% | +27 | +22 |
| Names the AI tool used (Claude Code, Codex…) | 67% | 41% | 38% | +30 | +27 |
| NEAR explorer link (nearblocks and similar) | 81% | 59% | 50% | +19 | +17 |
| NEAR Intents / 1Click | 73% | 57% | 53% | +20 | +20 |
| Screenshots | 56% | 37% | 34% | +17 | +19 |
| Video or X post link | 42% | 24% | 18% | +20 | +19 |
| Mainnet (not "mainnet planned") | 78% | 64% | 61% | +14 | +14 |
| TEE or private-inference attestation | 67% | 53% | 50% | +13 | +18 |
| Deployed `.near` / `.testnet` account named | 96% | 86% | 83% | +13 | +15 |
| Evidence / proof / verification section | 41% | 28% | 32% | +10 | +11 |
| Chain Signatures | 30% | 19% | 18% | +8 | +13 |
| Judge steps ("try it", "do X, see Y") | 88% | 79% | 73% | +11 | +8 |
| Links to a JUDGES.md or TEST_ME file | 11% | 3% | 3% | +8 | +8 |
| Pre-hackathon work disclosed | 32% | 23% | 23% | +7 | +5 |
| Tests claimed | 82% | 78% | 74% | +2 | +4 |
| Live demo link | 99% | 95% | 93% | +4 | +4 |
| Architecture section | 63% | 55% | 51% | +5 | −2 |
| Limitations section | 12% | 15% | 13% | −2 | +1 |
| "Track" in the opening | 44% | 61% | 48% | −11 | −8 |
| Median README length (words) | 4,213 | 2,297 | 2,142 | | |

**1. Finalists prove that the thing runs on-chain, and in ways the reader can check.** The largest gap is the keyless or locked account: the contract's access keys are deleted, so nobody, including the team, can change it. 48% of finalists say so, against 20% of same-idea entrants. A stricter pattern ("no access keys", "cannot be upgraded", "no owner") gives 52% against 24%. The pattern is spread across ten tracks and is not specific to one. Explorer links, named deployed accounts, mainnet and evidence sections all point the same way. Finalists give the judge a transaction to look at, not only a claim.

**2. Finalists use NEAR's newer stack more.** NEAR Intents (+20), TEE or private-AI attestation (+13), Chain Signatures (+8) and Shade agents / OutLayer (+10) all favour finalists. Look-alikes often have the same idea but build it as a plain contract.

**3. They say which AI tool built the project.** 67% of finalists name Claude Code, Codex or a similar tool (70% on a stricter pattern), against 41% of look-alikes. The rules say AI tools screen first and ask for READMEs written for a machine reader. Naming the tool goes with READMEs that are longer and more structured (median 4,213 words, against 2,297).

**4. They show the product: screenshots (+17) and a video or X post (+20).** Almost everyone links a live demo (99% against 95%), so a demo link alone separates nothing.

**5. Generic packaging doesn't separate the groups.**
- Architecture sections, limitations sections, test claims and "problem first" openings are within a few points.
- Opening with the track name is *less* common among finalists (−11), which suggests that an opening describing the product reads better than one describing the event entry. The pattern also matches words like "tracking", so this is a weak signal.

**6. Finalist code is substantial and mostly solo** (73 repositories, measured at the deadline).

| Measure | Finalists |
|---|---|
| Median commits by the deadline | 71 (quartiles 29 and 153) |
| Median source size | 1,062 KB (quartiles 555 and 1,690) |
| Has a near-sdk Rust contract | 64 |
| Has test files | 69 (median 16 test files) |
| Licence file | 67 |
| CI | 50 |
| Judge document (JUDGES.md or similar) | 26 |
| Single commit author | 51 |
| AI co-author commit trailers | 34 |

Fourteen finalists (Clausehold, Veto, SpactVault, PatchBond, Accord, Tontine, adytus, Tender, Aftercall, Satchel, Hearthmarket, Kibble, NEAR Books, IPSOMNIA) have commits before 1 November, which the rules allow if the new work is kept separate.

**7. Small tracks were far easier to reach.** Each track has five to eight finalists regardless of how many entries it drew. The rates below count every entry that listed a track; entries can list several.

| Track | Entries listing it | Finalists | Rate |
|---|---|---|---|
| Open Innovation | 734 | 3 | 0.4% |
| AI Agents | 935 | 5 | 0.5% |
| Real World | 588 | 4 | 0.7% |
| Security | 966 | 7 | 0.7% |
| Agent Swarms | 295 | 3 | 1.0% |
| Privacy | 556 | 7 | 1.3% |
| Business / Social / NFTs / DeFi | 291–463 | 5–8 | 1.7% |
| Games | 294 | 7 | 2.4% |
| Memecoins | 199 | 7 | 3.5% |
| Investment Thesis | 196 | 7 | 3.6% |

**8. Ideas were seldom unique.** Most finalists have several non-shortlisted entrants pitching almost the same thing. Some examples:
- Kibble against Petto and nearling;
- Tender against sealed-swarm and a second project also named Tender;
- AgentGuard against another repository named agentguard (CodeMasterLabs);
- CHAIR against another repository named chair.

Several directory names are used by different teams (Assay, AgentGuard, Veil, Tender). Within a pair the signals often run the other way (in AgentGuard's case the look-alike has more of them), so the gaps above are tendencies across the shortlist, not rules a single README can follow to qualify.

## Caveats

- **Timing.** Finalist READMEs are the versions at the deadline commit. Look-alike READMEs were read on 26–28 November, so any improvements made after the deadline count in the look-alikes' favour. The gaps are therefore conservative.
- **Matching.** Look-alikes are matched on text, not judged by hand. Weak pairs (score below 0.11, 123 of 368) include some loose matches, such as Chainmind and a haggling app. The strict column shows the gaps hold without them.
- **Coverage.** The field covers entrants with a findable public repository; the directory has no repository links, and some entries submitted the same repository under more than one name. A few look-alike READMEs are almost empty.
- **Signal accuracy.** Signals are regular expressions. "Mainnet" and "testnet" are mentions, not verified deployments, and no RPC checks were made for this study. "Cursor" can match the ordinary word, which is why the AI disclosure row was rerun with a stricter pattern.
- **Scope.** The shortlist is the first phase of judging only, and winners may follow different criteria.
- **No code run.** No project code, wallet or demo was run. Two game seeds in look-alike READMEs were redacted by the secret scan; no keys were found.

## Files

| Path | What it holds |
|---|---|
| `finalists.csv` / `.json` | One row per finalist: track, pitch, repository, directory entries and X posts, deadline commit, code metrics, number of look-alikes |
| `lookalikes.csv` / `.json` | One row per pair: score, both similarities, tier, entrant evidence, directory entry, exclusion reason |
| `field_index.csv` | 2,888 repositories classified as entrants (including finalist repositories) |
| `official_directory_2026_11_28.csv` | The public directory (id, name, tracks, X post) |
| `study_summary.json` / `study_summary_strict.json` | The numbers above |
| `readmes/finalists/` | 73 READMEs at the deadline |
| `readmes/lookalikes/` | 325 READMEs |
| `method/` | Search queries and the field, look-alike, signal and study scripts |
