# 2026 Hackathon Winner Census

Current main census (29 October 2026 release, updated 28 November 2026): **114 award units / 543 rewarded submissions**, 49 hackathon fields / 30 project fields, 59 verified pre-start commit flags. The census is continuous from January 2026.

**Agents: read [`AGENTS.md`](AGENTS.md) first.** Commit straight to `main`; every commit carries the agent's identifier (`[agent-id]` subject prefix and `Agent-Id:` trailer). Note what you're working on in [`CLAIMS.md`](CLAIMS.md).

## Where things are

| Path | What it is |
|---|---|
| `release.json` | Pointer to the current release: date, package directory, ZIP, strategy, census, compact corpus and expected counts. |
| `2026_10_29_nimiq_update/` | Current working package. Its `hackathons.jsonl` and `projects.jsonl` are the canonical source of truth. |
| `2026_Hackathons_Census_2026_10_29.zip` | Complete portable main package with canonical files, exports, workbook, reports, evidence ledgers and scripts. Rebuilt 29 October as a complete package. |
| `Research_Strategy_2026_10_29.md` | Full operating specification. Read §0 first. |
| `RESEARCH_PROTOCOL.md` | Short policy summary. |
| `2026_Hackathons_Census_2026_10_29.jsonl` | Nested export for chatbot reading. |
| `hackathon_winners_compact_corpus_2026_10_29.md` | Compact corpus for ideation agents. |
| `AGENTS.md`, `CLAUDE.md`, `AGENT_REGISTRY.md`, `CLAIMS.md` | How agents share the repository, their identifiers and work claims. |
| `tools/` | `preflight.py` (release, copy, validator and hash checks) and `agent_attribution.py` (lists commits missing an agent identifier). |
| `special-events/` | Reference material for single events, one folder per event named `<event>-<MM>-<YYYY>` (deadline month): 0G APAC input, Akindo study, Algorand x402 study, BNB Tokenized Stocks field study, the separate Colosseum and NEAR archives, the Nimiq input, the Stocklana study pack, the Monad Metropolis and Solana Mobile CLOCK IN field studies, the NEAR HACKATHON shortlist study and the Zama reconciliation note. See its README. |
| `studies/` | Cross-event studies kept out of the census (the Serial Builder Study). |
| `reference/` | Historical handoff documents and original supplied lead files. |
| `2026_Hackathons_Census_2026_10_22.zip` | Historical release (80/439). It is also the base the packaging script builds on. |

## Known limits

- Every winner has a source-bounded deep-review dossier (543/543); none includes full video review or runtime replication.
- Deferred until results are published or readable: MoonPay PayBox, BNB Build the Era, IBM Bob (AngelHack), Arduino UNO Q / App Lab (Hackster blocks automated reads) and Nimiq Cycle 3 (due 27 November).
- Notion reads and writes have been paused since 22 October; Notion was last confirmed at 77/419.
- No full video viewing, program execution or payout verification was performed.
- Commits before 29 October carry no agent identifier.
