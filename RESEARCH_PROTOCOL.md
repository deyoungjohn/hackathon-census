# Hackathon Winner Research Protocol

This file is the durable operating policy for future census and deep-research passes. The canonical JSONL, CSV, workbook, and Notion databases must remain field-for-field aligned.

## Current state — 29 October 2026 release, updated 27 November 2026

Main census: **143 award units / 737 rewarded submissions**, 49/30 canonical fields, 59 verified pre-start commit flags. The census is continuous from January 2026 with no closing month. The current working package is `2026_10_29_nimiq_update/`; the complete portable release is `2026_Hackathons_Census_2026_10_29.zip`. Detailed operating rules, file contracts and dated methods are in `Research_Strategy_2026_10_29.md`. How agents share the repository (commits to `main`, agent identifiers, claims) is described in `AGENTS.md`. Dated sections below remain history: their counts were correct on their own dates only. Always recompute counts from the canonical JSONL files.

Notion reads and writes have been paused since 22 October 2026 by user instruction. The Notion databases were last confirmed at 77/419 and are therefore behind the canonical files. Do not read or write Notion until the user explicitly re-authorizes it; the Notion alignment rule above applies again from that point.

This protocol summarizes policy; it never overrides the research strategy. If they disagree, apply the strategy and correct this file.

## Scope and inclusion

- Research online, hybrid, and in-person hackathons. Participation mode is contextual evidence and never, by itself, an exclusion reason. Apply every other qualification gate identically.
- Solo participation is presumed allowed when the published rules are silent. Mandatory multi-person teams are eligible for the research census. Never exclude or defer solely because solo participation is prohibited.
- `solo_allowed` is the canonical field: use `"no"` only with explicit evidence of a multi-person minimum; otherwise use `"yes"`. Both values are eligible for research; actual entry requirements still govern personal competition advice. A separate minimum-team-size field is redundant and prohibited.
- Canonical hackathons must be concluded, judged, and have winners clearly announced.
- Canonical projects are rewarded winning projects only; `winner` and `finalist` flags are therefore redundant and prohibited.
- A project may be connected to its hackathon only through stable `project_id`, `hackathon_id`, the hackathon `winner_project_ids` array, and the reciprocal Notion relation.
- Earlier events excluded only because judging occurred before a later census month remain eligible when the census moves backward into their results month.

## Rewarded elimination rounds

For a cup/elimination competition, include every project that received a reward starting at the earliest rewarded round. If rewards begin in the semifinals, include all rewarded semifinalists and later-stage teams. Record the exact official place or round in `placement`; do not flatten them into a generic winner label.

## Prize-pool policy

- USD 1,000–50,000 cash-equivalent: normal screening rules.
- USD 51,000–100,000: never auto-exclude. Mark for extended review before inclusion.
- Above USD 100,000: outside the current research band unless the policy is explicitly revised.

Extended review must examine funded or established teams, bug-bounty agencies and other professional competitors, beginner-friendliness, registrations and submissions, number of tracks/bounties/prize slots, prize distribution, geographic or eligibility constraints, required ecosystem knowledge, technical and resource barriers, solo/small-team feasibility, and evidence that the effective opportunity is favorable. A large headline pool can still qualify when it is split across many accessible sponsor bounties; do not reject it from the headline alone.

## Project Git and demo fields

- `commits_before_hackathon_start` is the only Git-history conclusion. Check it only when at least one public commit is verified before the hackathon start. Otherwise leave it unchecked.
- An unchecked box means “not verified yes,” not necessarily “verified no.” Explain repository absence or inaccessible history in `evidence_notes`.
- `repo_url` is sufficient; do not store a derived Git-history URL, history status, commit count, first/last commit dates, or separate preexisting-evidence field.
- Store an available working demo in `demo_url`; otherwise leave it blank. Do not add a separate live-demo checkbox.

## Discovery order

Scan each census period in descending month order. The current Q1 pass is March, then February, then January; the completed Q2 pass was June, then May, then April. Saturation requires multiple discovery surfaces, candidate deduplication, explicit exclusion/defer reasons, and deep research of every qualifying event and rewarded project.

For X-assisted ETHGlobal discovery, use `Grok_X_ETHGlobal_Extraction_Instructions.md`. Treat Grok output as staging evidence, verify its external links and claims, and append only after normal deep research and complete rewarded-roster reconciliation.

## Dated recheck implementation — 2026-10-07

Apply dated five-field `discovery_recheck_YYYY_MM_DD.jsonl` decisions after older ledgers when rebuilding the queue. Remove promoted candidates from the generated queue while retaining historical audit rows. Preserve failed and incomplete source retrievals in an evidence index; do not equate request coverage with completed research. New additions with unresolved build evidence remain qualified with caveats. Follow the detailed structures and operative rules in `Research_Strategy.md`.


## Superteam implementation — 12 October 2026
Use the exact public archive/API and stable UUID join procedure in Research_Strategy.md §12.10. Count active announced awards, including position-99 bonuses. Keep independent track units separate from parent-event totals and repeated products separate from globally unique builds. Preserve actual source timestamps, literal URL punctuation and the distinction between cash, credits and conditional seeding. Do not infer original submission dates from winner-feed createdAt. Source coverage is not saturation; unavailable identities and private artifacts remain explicit deferrals.


### October 17 attachment and demo clarification
Treat copied file variants as evidence for one edition. Preserve separate program/phase and Human/Agent allocations. Retrieve full post details when public list APIs truncate text. An official final award resolves recipient identity even if its original submission or repository later disappears. Keep deferred complete rosters outside qualified tables until other gates pass.

Unviewed videos have not been watched. Inaccessible videos require a failed actual playback/access attempt and a dated reason. Record partial viewing with timestamp ranges. Live website observation, video metadata and transcript review do not establish video viewing. Apply this distinction in Evidence Notes and supporting reviews; do not infer video quality without direct evidence.


### 0G APAC user exception — October 17
Include all 23 official winners irrespective of the prize filter. Set the explicit user-assigned prize_review_band to $51k–$100k, preserve the advertised 150000 mixed-value pool and unknown cash amount, and document that this is an event-specific override. It does not certify a completed extended review or revise general filters. Event schema is now 49 fields, project schema 30; the review-band field maps to the same-name human-readable Notion select and matching exports.


## Brief-led publication and monetary verification — 18 October 2026

A compiled ideation brief is a discovery lead, not award authority. Reconcile actual editions and complete independently allocated units. Cash, USD-valued tokens, API credits, goods, points, interviews and fellowships are different benefits; do not infer cash or settled payment from a headline. Preserve all rewarded recipients within an admitted mixed unit. Use direct post metadata/timestamps, or explicitly labelled dated recaps/organizer-reported dates; a later website-development commit does not redate the award. Defensible approximate dates must be labelled in existing notes, not presented as observed first announcements. Sponsor rosters may be final while the parent union remains incomplete. See Research_Strategy.md §25 for exact files, observed techniques, examples and limits. No general filter change or new exception was introduced.


## 27. Akindo separate corpus policy — 19 October 2026

User instruction: “Separate rewarded projects from Akindo from the main package. Remove the additions you made to the main package. Winning submissions from Akindo will be used differently.”

Keep all Akindo wave events, rewarded submissions, related discovery candidates, deferred/excluded decisions and evidence in akindo_rewarded_projects_2026, exported as AKINDO_Rewarded_Projects_2026.zip and AKINDO_Rewarded_Projects_2026.jsonl. Do not import Akindo records into the main canonical JSONLs, Notion databases, workbook, queue, single-file export or ecosystem partitions. This supersedes the earlier main-corpus admission. Preserve stable wave/submission/product IDs, full canonical objects and source URLs. The main census is restored to 73 events /391 submissions; the separate study holds17 waves /474 award records representing327 product IDs. Future counts must be computed from current files. Separation is a study-scope decision, not an eligibility rejection. No other platform, price, solo, team or travel rule changes.

Use a separate Notion parent with Waves and Rewarded Submissions databases. Move existing pages to preserve native page IDs and URLs, map corresponding property names, and rebuild reciprocal Winners/Hackathon relations between the separate databases. Verify every canonical mapped field and relation after migration. Preserve all original non-Akindo canonical objects exactly. Main validators must reject Akindo IDs or platform values. Keep separate candidates out of the main recheck queue.

The separate package retains49 event and30 project attributes, matching CSVs, JSON Schemas, field_map.json and relationship_map.json, a three-sheet workbook, self-contained nested JSONL, award/link/source ledgers, discovery inventories and migration receipts. Its Research_Strategy.md documents the wave-specific extraction methods. No raw API/vendor responses, signed media URLs, wallet addresses or contact dumps belong in the distributable packages. Main historical discovery reports remain dated snapshots.


See Research_Strategy.md §28 for Zama roster completion, exact-link handling, slug-collision prevention, cUSDT interpretation and pending monetary-scope evidence. Existing filters unchanged.


## Standing compact export — 21 October 2026
After every completed main-census update or new JSONL export, regenerate the compact Markdown with python3 -I compact_corpus.py <dated_census.jsonl> hackathon_winners_compact_corpus_<YYYY_MM_DD>.md before reporting. Never hand-edit compact output. Apply Research_Strategy.md §32 and compact_corpus_update_prompt.md: current counts, unchanged column/heading/tag contracts, cash-only source mapping, latest-review sponsor evidence, tag maintenance, CHECK PASSED and five random source spot-checks. Deliver the compact alongside the census and report material density changes and limitations. This does not change canonical49/30fields or authorize new research.


## Colosseum package-only research — 22 October 2026
For this task, the explicit user instruction prohibits all Notion reads/writes. Deliver portable packages. Preserve separate all-public native2024–2026Colosseum results and related-track appendix; admit main only after existing2026scope/prize/completion/roster/extended-review gates. See Research_Strategy.md §33for public-data parsing, alias/timing, award allocation and version limits. Main now80/439; prior79/435and41positive flags preserved. Compact regeneration remains mandatory.


## Dated census filenames — 23 October 2026
Every census update MUST produce a new dated nested census `2026_Hackathons_Census_<YYYY_MM_DD>.jsonl` and a matching dated compact `hackathon_winners_compact_corpus_<YYYY_MM_DD>.md`. Do not reuse an earlier date for later data; earlier dated releases stay as history. See Research_Strategy §34. The Stocklana update added two units/six awards (82/445).


## Nimiq admission — 29 October 2026
Nimiq Mini Apps Competition Cycles 1–2 were admitted (two units/15 awards; 84/460). Community Council special mentions are attached to their own cycle because they reward projects in the same competition; they did not form a separately scoped competition. Cycle 3 is deferred until results are published. See Research_Strategy §35.


## Review workbook runtime — 29 October 2026
`build_review_workbook.mjs` depends on an unavailable runtime. `build_review_workbook.py` is the maintained openpyxl port: same sheets, column order, widths, date formats and array separators. It verifies its own counts, headers and the absence of formulas or error values, and `--previews` renders PNG previews for visual inspection. Regenerate the workbook after every canonical change, before packaging.


## Multi-agent work and commit attribution — 29 October 2026
Several agents work on this repository and commit directly to `main`; a wrong change is rolled back with `git revert`. Every commit carries the author agent's identifier: a `[<agent-id>] ` subject prefix and an `Agent-Id: <agent-id>` trailer, with the identifier listed in `AGENT_REGISTRY.md`. Agents note their current work in `CLAIMS.md` to avoid duplicating research. `AGENTS.md` describes the workflow; research policy remains in the strategy.


## Solana winners: testnet or mainnet — 29 October 2026
User instruction: every agent pulling data for Solana hackathons must specify whether the winners launched on testnet or mainnet.

- **Scope:** every rewarded project in an award unit whose `ecosystems` include Solana, or that is hosted by Colosseum, Superteam Earn, hackathons.solana.com or the Solana Foundation. Apply it to every new or updated Solana winner record.
- **Where:** the project's `evidence_notes` start with one line `Solana network: <value> — <evidence>`. No canonical field is added.
- **Values:** `mainnet`, `devnet`, `testnet`, `localnet_only`, `no_onchain_component` or `unknown`. Solana's public test networks are devnet and testnet; record the one actually used. If several apply, list them with their dates, for example `devnet at submission; mainnet from 2026-08-02`.
- **Evidence, strongest first:** a program ID or transaction viewed on an explorer with its cluster shown; an official submission or organizer statement; the project's own docs or README naming the cluster and address; repository configuration (for example `Anchor.toml` or an RPC URL). Configuration alone shows the configured cluster, not a deployment, so label it `configured`. Record the address or source URL and the check date.
- **Timing:** say whether the evidence describes the network at submission or later. A later mainnet launch does not mean the winner was on mainnet when judged.
- Use `unknown` when no evidence is found; never infer the network from the event name, the sponsor or the project's category. Keep `deployed_contracts` consistent: `true` needs actual deployment evidence on some cluster.


## Solana backfill, Hedera bounty and MoonPay — 29 October 2026
All 124 existing Solana winner records now carry the network line. Verify networks from public RPC reads, linked transactions, repository configuration and app-specific site references, in that order of strength; label configuration-only evidence `(configured)` and say whether the network applied at submission or later. The Hedera Scaffold-HBAR Template Bounty was admitted by explicit user instruction (one unit, five $2,000 awards). MoonPay's PayBox Hackathon is deferred until its grand-prize results are published. See Research_Strategy §38.


## Continuous census — 29 October 2026
The census covers every qualifying competition with official results announced from 1 January 2026 onward and has no closing month. Month and platform windows only organize research passes; never exclude or defer a 2026-or-later event because of its results month. Results before 2026 remain outside the main census. See Research_Strategy §3.4 and §39.


## Dossiers in every update — 29 October 2026
Every update that adds or materially changes winners also creates or refreshes their comparative deep-review dossiers and gap items, in a new dated file that keeps all earlier objects. No separate permission is needed. See Research_Strategy §40.
