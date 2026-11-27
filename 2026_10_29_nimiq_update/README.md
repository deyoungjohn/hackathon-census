# 2026 Hackathons Census — main package, 29 October 2026 release, updated 27 November 2026

Current main census: **143 award units / 737 rewarded submissions**, 49 hackathon fields / 30 project fields, 59 verified pre-start commit flags. Continuous from January 2026; latest results included are from 27 November 2026 (see Research_Strategy §0 and §45).

Start here:

1. `Research_Strategy_2026_10_29.md` — the complete operating specification. Read §0 first.
2. `RESEARCH_PROTOCOL.md` — the short policy summary.
3. `hackathons.jsonl` and `projects.jsonl` — the canonical source of truth. Edit these, never the derived files.
4. `2026_Hackathons_Census_2026_10_29.jsonl` — derived nested export for chatbot reading (one guide line plus one line per award unit).
5. `hackathon_winners_compact_corpus_2026_10_29.md` — derived compact corpus for ideation.
6. `2026_census_review.xlsx` — derived three-sheet review workbook, regenerated 27 November at 143/737.

Derived files (CSV, schemas, field map, nested census, compact corpus, recheck queue, workbook, this ZIP) are regenerated from the canonical pair. The routine order is in Research_Strategy §29.2.

Known limits of this release:

- Deep-review dossiers and gap items cover all 737 records (`main_deep_review_dossiers_2026_11_27.jsonl`, `main_deep_review_gaps_2026_11_27.jsonl`, repository evidence in `main_deep_review_repository_evidence_2026_11_27.json`); they are source-bounded, with no full video review or runtime replication. Older dated dossier files are history; the 2026_11_27 files are current.
- Solana winner records start `evidence_notes` with a `Solana network:` line (strategy §37–38).
- No Notion reads or writes occurred since 22 October (paused by the user); Notion was last confirmed at 77/419 and is not current.
- The 194 Superteam side-track records added on 27 November are thin: no launch-network check, and some names come from page or video titles (each record says which).
- No full video viewing, program execution or payout verification was performed.
- Dated reports and receipts (for example `Gap_Review_2026_10_20.md`) are historical snapshots; their counts were correct on their own dates only.
