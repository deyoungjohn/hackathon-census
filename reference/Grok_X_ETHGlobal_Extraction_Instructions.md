# Grok/X Extraction Instructions: ETHGlobal 2026 Hackathon Census

## 1. Purpose

Use these instructions in Grok to discover and extract structured evidence from X about every ETHGlobal hackathon held from **2026-01-01 through 2026-09-22**, inclusive. The result will be handed to another research agent, which will open the external links, verify the facts, complete deep research, and append qualifying hackathons and rewarded projects to an existing canonical dataset.

This is an evidence-acquisition task, not a free-form summary. Completeness, source traceability, and valid JSONL are mandatory.

## 2. Research objective

Find every ETHGlobal event in the date window that may qualify for a winning-project study, including online, hybrid, and fully in-person events. Reconstruct relevant announcement threads, results posts, winner posts, prize posts, linked articles, event pages, showcase pages, project pages, repositories, and demos.

The research is focused on officially rewarded projects. A finalist without an award is not a winner unless the event used a rewarded elimination format. In that case, include every project rewarded from the earliest rewarded round onward and preserve the official place or round.

## 3. Current qualification policy

Apply these rules when labelling candidates. Do not silently omit an event merely because it fails or may fail a rule.

1. The event must be a software project-building hackathon in Web3, blockchain, AI, or AI × Web3. Trading-performance tournaments, prediction contests, grants, accelerators, and noncompetitive learning events are not comparable.
2. **In-person participation is allowed.** Online, hybrid, and physical events receive the same substantive review. Event format is never, by itself, an exclusion reason.
3. The event must have concluded, judging must have concluded, and rewarded projects must have been announced clearly enough to identify them individually. Otherwise label it `deferred`.
4. Cash-equivalent prize policy:
   - USD 1,000–50,000: normal review;
   - USD 51,000–100,000: extended competitiveness review;
   - below USD 1,000 or above USD 100,000: normally outside the current band.
5. For USD 51,000–100,000 events, collect registrations, submissions, tracks, bounty counts, reward slots, largest prize, prize distribution, funded or established team participation, agency participation, student accessibility, beginner accessibility, ecosystem knowledge, technical barrier, infrastructure needs, solo feasibility, and small-team feasibility. A large headline pool can still qualify when many accessible sponsor bounties make the effective competition favorable.
6. Presume solo participation is allowed when the published rules are silent. Exclude on team-size grounds only when the rules explicitly prohibit solo participation or require at least two team members.
7. Prior or existing work is not an automatic exclusion. Record whether existing projects were allowed and later inspect repository history for commits before the hackathon start.
8. Every rewarded project must be captured. Do not substitute a finalist list, showcase shortlist, demo-day lineup, or top-project article for the complete rewarded roster.
9. Presence or absence of funded teams, agencies, or professionals is a competitiveness signal, especially for the extended-review band. It is not a standalone automatic inclusion or exclusion rule.

## 4. Required X coverage

Start with the official ETHGlobal X account, normally `@ETHGlobal`. Search the entire date window and do not rely only on the account's current timeline or pinned post.

Run at least these discovery passes:

1. Event discovery: posts containing or linking to 2026 event names, event announcements, schedules, registrations, application openings, kickoff posts, submission deadlines, and event recaps.
2. Results discovery: `winner`, `winners`, `finalist`, `finalists`, `prize`, `prizes`, `awarded`, `award`, `showcase`, `finale`, `demo day`, `closing ceremony`, and equivalent wording.
3. Event-specific discovery: for every event found, search the official account using its exact name, common abbreviation, city, event slug, and official hashtag.
4. Thread reconstruction: open each relevant post, reconstruct the full thread in chronological order, and capture every outbound link from every post in the thread.
5. Article reconstruction: open X Articles linked from the account and extract their metadata, concise factual summary, outbound links, named projects, award categories, dates, and numbers.
6. Quote/repost discovery: record relevant original posts quoted or reposted by ETHGlobal, while preserving both the ETHGlobal post URL and the original post URL and author.
7. Winner reconciliation: search for organizer-level winners and sponsor-prize winners. Search every prize partner or track named in the event evidence. Do not stop after finding the overall finalists.
8. Coverage confirmation: repeat targeted searches until two consecutive passes produce no new event, results thread, or rewarded project.

When X search is incomplete or rate-limited, state the exact limitation. Never claim exhaustive coverage unless the searches above were completed.

## 5. Evidence handling

- Preserve exact X post URLs, post IDs, author handles, publication timestamps, conversation/thread IDs when available, reply relationships, and visible engagement metadata.
- Use UTC ISO 8601 timestamps such as `2026-04-09T16:30:00Z`.
- Preserve every outbound URL exactly as resolved. If X wraps a URL, provide the final destination when available and keep the X post URL as evidence.
- Summarize posts in your own words. Do not reproduce entire posts or articles. `quoted_excerpt` must contain at most 25 words from a post and may be `null` when unnecessary.
- Do not infer dates, prize amounts, project names, placements, or team identities from vague wording. Use `null` and add an unresolved-evidence record.
- Separate an advertised headline pool from cash/token rewards actually allocated to the relevant judged competition.
- If the same project won multiple prizes, create one project lead with all awards listed. Do not duplicate the project.
- If several event names refer to the same event, retain one `event_key`, list the aliases, and explain the deduplication.
- A source may support multiple fields, but every nontrivial claim must identify at least one supporting source URL.

## 6. Output format

Return only:

1. one short batch header outside the code block, in the form `Batch X of Y — N JSONL records`; and
2. one fenced `jsonl` block containing exactly one valid JSON object per line.

Do not use Markdown tables. Do not add comments inside JSON. Do not wrap one JSON object across multiple lines. Use double quotes and valid JSON values. Use `null` for unknown scalar values and `[]` for a verified empty list. Never use `"N/A"`, `"unknown"`, `"not found"`, `"TBD"`, or `"#"` as substitutes for `null`.

If the result is too long, split it into numbered batches. Repeat the same `run_id` in every batch. End each nonfinal batch with a `batch_checkpoint` record. The next batch must continue without repeating prior records.

## 7. Record types

### 7.1 `run_manifest`

The first line of the first batch must be:

```json
{"record_type":"run_manifest","schema_version":"1.0","run_id":"ethglobal-x-2026-YYYYMMDD-HHMM","research_target":"ETHGlobal 2026 hackathons","official_account":"ETHGlobal","window_start":"2026-01-01","window_end":"2026-09-22","retrieved_at":"YYYY-MM-DDTHH:MM:SSZ","batches_expected":null,"search_queries":[],"coverage_notes":"","limitations":[]}
```

`search_queries` must list the actual query strings or search formulations used. `limitations` must be factual and specific.

### 7.2 `event_candidate`

Create one record per unique event:

```json
{"record_type":"event_candidate","schema_version":"1.0","run_id":"","event_key":"ethglobal:<stable-lowercase-slug>:2026","name":"","aliases":[],"organizer":"ETHGlobal","platform":"ETHGlobal","participation_mode":"online|hybrid|in_person|unclear","venue_or_location":null,"start_date":null,"submission_deadline":null,"results_date":null,"status":"completed|judging|ongoing|upcoming|unclear","prize_pool_usd":null,"cash_prize_pool_usd":null,"largest_individual_prize_usd":null,"prize_type":null,"registrations":null,"submissions":null,"track_count":null,"tracks":[],"reward_slot_count":null,"judging_criteria":null,"domains":[],"ecosystems":[],"sponsor_technologies":[],"geographic_restrictions":null,"student_friendly":null,"existing_project_allowed":null,"original_build_required":null,"open_source_required":null,"solo_allowed":null,"max_team_size":null,"required_ecosystem_knowledge":null,"complete_rewarded_roster_found":false,"rewarded_project_count":null,"funded_or_established_team_signals":[],"agency_or_professional_team_signals":[],"candidate_decision":"likely_qualified|deferred|excluded_prize_band|excluded_solo_prohibited|excluded_scope|needs_review","decision_reason":"","x_post_urls":[],"external_urls":[],"source_urls":[],"field_evidence":{},"missing_information":[],"research_notes":""}
```

Rules for `field_evidence`:

- It is an object whose keys are field names and whose values are arrays of supporting URLs.
- Example: `"field_evidence":{"results_date":["https://x.com/..."],"prize_pool_usd":["https://ethglobal.com/..."]}`.
- Do not add a field to `field_evidence` unless the URL directly supports that field.

`participation_mode` is evidence for analysis only. It must not control `candidate_decision`.

### 7.3 `x_post`

Create one record for every relevant X post or X Article:

```json
{"record_type":"x_post","schema_version":"1.0","run_id":"","event_key":"","post_id":"","post_url":"","author_handle":"","author_display_name":null,"published_at":"","conversation_id":null,"reply_to_post_id":null,"thread_position":null,"content_type":"post|thread_root|thread_reply|quote_post|repost|x_article","post_summary":"","quoted_excerpt":null,"named_events":[],"named_projects":[],"named_people_or_teams":[],"award_or_prize_claims":[],"numeric_claims":[],"media_descriptions":[],"outbound_urls":[],"quoted_or_reposted_source_url":null,"engagement":{"likes":null,"reposts":null,"replies":null,"views":null},"retrieved_at":""}
```

For image-only winner announcements, describe only what is clearly legible. Add uncertain names to an `unresolved_evidence` record rather than guessing.

### 7.4 `winner_candidate`

Create one record for every unique rewarded project discovered:

```json
{"record_type":"winner_candidate","schema_version":"1.0","run_id":"","event_key":"","provisional_project_key":"ethglobal:<event-slug>:<project-slug>","project":"","placement":null,"awards":[],"track":null,"prize_amount_usd":null,"team_or_builder_names":[],"submission_url":null,"repo_url":null,"demo_url":null,"team_size":null,"solo":null,"problem":null,"solution":null,"differentiators":null,"tech_stack":[],"deployed_contracts":null,"ai_role":null,"web3_role":null,"sponsor_technology_use":null,"funded_or_established_team_evidence":[],"agency_or_professional_team_evidence":[],"x_post_urls":[],"external_urls":[],"source_urls":[],"field_evidence":{},"identity_confidence":"high|medium|low","missing_information":[],"research_notes":""}
```

This is a lead record, not the final canonical project record. Do not invent Git-history conclusions. The receiving agent will inspect repositories and set `commits_before_hackathon_start` only when a public pre-event commit is verified.

### 7.5 `unresolved_evidence`

Use this record whenever evidence is incomplete, contradictory, image-only, inaccessible, or ambiguous:

```json
{"record_type":"unresolved_evidence","schema_version":"1.0","run_id":"","event_key":"","subject_type":"event|project|post|prize|winner_roster","subject_name":"","issue":"","why_it_matters":"","attempted_queries":[],"source_urls":[],"recommended_followup":""}
```

### 7.6 `coverage_result`

The final batch must contain one coverage record per event and one final overall record:

```json
{"record_type":"coverage_result","schema_version":"1.0","run_id":"","scope":"event|overall","event_key":null,"events_found":null,"relevant_posts_found":null,"winner_candidates_found":null,"complete_rewarded_roster_found":false,"two_no-new-result_passes_completed":false,"unresolved_count":null,"coverage_assessment":"complete|substantial_with_gaps|partial","notes":""}
```

## 8. Decision discipline

- `likely_qualified` means the X evidence strongly suggests the event passes all rules and the complete rewarded roster has been found. It is not final canonical approval.
- `deferred` means completion, results, roster, or another required fact is missing.
- `excluded_prize_band` requires defensible prize evidence.
- `excluded_solo_prohibited` requires explicit published evidence that solo entry was prohibited.
- `excluded_scope` is reserved for a noncomparable competition type, not for in-person format.
- `needs_review` is required when evidence conflicts or the USD 51,000–100,000 extended review is incomplete.

## 9. Pre-delivery validation

Before returning the JSONL, verify all of the following:

1. Every line parses as standalone JSON.
2. Every record has the same `run_id` and `schema_version`.
3. Every event referenced by a post, winner, unresolved item, or coverage item has an `event_candidate` record.
4. Every relevant post has an exact URL and publication timestamp when visible.
5. Every outbound link is attached to the post where it appeared and also promoted to the related event or winner record.
6. No event was excluded because it was in person.
7. No finalist was labelled a winner without reward evidence.
8. Duplicate winners with multiple prizes were merged and all awards retained.
9. Missing information is represented by `null` or a specific unresolved record, never by invention.
10. The overall coverage record states whether two no-new-result passes were completed.

## 10. Exact prompt to give Grok

Copy everything below this line into Grok together with these instructions if Grok requires a direct task prompt:

> Execute the ETHGlobal 2026 X evidence extraction exactly as specified in the attached instructions. Cover 2026-01-01 through 2026-09-22. Search the full official ETHGlobal account history in the window, reconstruct relevant threads and X Articles, follow every event and winner lead, enumerate every unique rewarded project, and return only the required JSONL batches. In-person, hybrid, and online events are all eligible for research; do not exclude an event because of format. Do not claim exhaustive coverage until two consecutive targeted passes produce no new event, results thread, or rewarded project. Do not invent missing values.

## 11. Handoff to the receiving agent

Paste Grok's batches into the same chat in their original order. Do not manually edit the JSONL. The receiving agent will:

1. parse and validate every JSONL record;
2. deduplicate events and projects against existing stable IDs;
3. open and verify the external links;
4. complete missing event attributes and the extended review where applicable;
5. reconcile the complete rewarded roster;
6. inspect public repository history for pre-event commits;
7. create final canonical hackathon and project records;
8. regenerate CSV, schemas, report, audit, workbook, package, and Notion relations.
