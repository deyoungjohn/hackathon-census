# Stocklana (Solana Foundation), September 2026

Supplied study pack, added by the user on 6 November 2026 and moved here from `stocklana_study/`. Submissions closed 2026-09-25 20:00 UTC; main-track results were published 2026-10-22.

This is reference material, not census data. The canonical Stocklana records are in the package directory named in `release.json` (`solana-hackathons:stocklana:*` units).

| Path | What it is |
|---|---|
| `analysis/survivorship_bias_report.md` | The study's report (prepared 2026-10-23): winners vs the public and OSINT-recovered non-winners |
| `analysis/quantitative_summary.json` | Figures behind the report |
| `master_index.json`, `master_index.csv` | Index of winners, 7 public non-winners, 303 OSINT-found repositories, bounties and main-track payouts as of 2026-10-23 |
| `winners/<project>/` | Per-winner profile, submission page, video transcripts, Git forensics and `repo_snapshot.md` (repository URL and the commit studied) |
| `non_winners/public_projects/` | The 7 non-winners the platform shows publicly |
| `non_winners/readmes/` | 332 README copies from OSINT-found non-winner repositories |

Notes:

- The pack recorded each winner's repository as an embedded Git pointer with no files. These were replaced on 6 November with `repo_snapshot.md` text files that keep the URL and commit hash. No project code is stored here.
- The bounty status in `master_index.json` is a 23 October snapshot. By 6 November the platform listed winners for the Meteora DBC, PreStocks, Tessera and Pyth bounties; see the census and its 6 November recheck ledger.
