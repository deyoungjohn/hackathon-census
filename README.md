# 2026 Hackathon Winner Census

Current main census (29 October 2026): **84 award units / 460 rewarded submissions**, 49 hackathon fields / 30 project fields, 45 verified pre-start commit flags.

**Agents: read [`AGENTS.md`](AGENTS.md) before changing anything.** Every commit must carry a registered agent identifier, and work is claimed in [`CLAIMS.md`](CLAIMS.md) first.

## Where things are

| Path | What it is |
|---|---|
| `release.json` | Pointer to the current release: date, package directory, ZIP, strategy, census, compact corpus and expected counts. |
| `2026_10_29_nimiq_update/` | Current working package. Its `hackathons.jsonl` and `projects.jsonl` are the canonical source of truth. |
| `2026_Hackathons_Census_2026_10_29.zip` | Complete portable main package (210 members) with canonical files, exports, workbook, reports, evidence ledgers and scripts. Rebuilt 29 October as a complete package. |
| `Research_Strategy_2026_10_29.md` | Full operating specification. Read §0 first. |
| `RESEARCH_PROTOCOL.md` | Short policy summary. |
| `2026_Hackathons_Census_2026_10_29.jsonl` | Nested export for chatbot reading. |
| `hackathon_winners_compact_corpus_2026_10_29.md` | Compact corpus for ideation agents. |
| `AGENTS.md`, `CLAUDE.md`, `AGENT_REGISTRY.md`, `CLAIMS.md` | Multi-agent rules, identities and work claims. |
| `tools/` | `preflight.py` (repository checks) and `agent_attribution.py` (commit identifier rules). |
| `.githooks/commit-msg` | Rejects commits without a registered agent identifier. Enable with `git config core.hooksPath .githooks`. |
| `NEAR_Hackathons_Census_2025_2026/` | Separate NEAR software archive (3 allocations / 41 submissions). Not part of the main census. |
| `Colosseum_All_Published_Results_2026_10_22.zip`, `Colosseum_Results_Corpus_2026_10_22.jsonl` | Separate Colosseum archive (7 native units / 185 records). |
| `2026_Hackathons_Census_2026_10_22.zip`, `2026_10_23_stocklana_update/` | Historical releases (80/439 and 82/445). |

## Known limits

- The 21 Stocklana and Nimiq records have no deep-review dossier yet.
- Notion reads and writes have been paused since 22 October; Notion was last confirmed at 77/419.
- No full video viewing, program execution or payout verification was performed.
- Commits before 29 October carry no agent identifier.
