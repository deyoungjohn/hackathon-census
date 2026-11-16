# Git Forensics — Cresco

Generated 2026-10-23 from a full (non-shallow) clone. Hackathon window used: **2026-09-11 13:30 UTC → 2026-09-25 20:00 UTC** (platform fields).

## Repository

| Field | Value |
|---|---|
| Repo | https://github.com/Faadil1/cresco |
| GitHub created_at | 2026-09-23T15:12:56Z |
| GitHub pushed_at | 2026-10-22T12:32:40Z |
| Stars / forks at capture | 1 / 1 |
| Default branch | main |
| Clone size | see `repo/` |
| Languages (GitHub bytes) | JavaScript 671 KB, TypeScript 575 KB, Rust 86 KB, Python 10 KB, CSS 7 KB |

## Commit timeline

| Metric | Value |
|---|---:|
| Total commits (all branches) | 1078 |
| First commit | 2026-09-23T08:15:10-07:00 |
| Last commit (all branches) | 2026-10-22T08:32:40-04:00 |
| Commits before 2026-09-11 13:30Z | 0 |
| Commits during hackathon | 778 |
| Commits after 2026-09-25 20:00Z | 300 |
| Branches | 69 |
| Peak commit day | 2026-09-23 (329 commits) |
| Lines added / deleted | 860,709 / 772,694 |
| File changes | 13,757 |

## Contributors

| Author | Commits |
|---|---:|
| `Faadil1` | 1035 |
| `Claude` | 40 |
| `Faadil Boussari` | 1 |
| `github-actions[bot]` | 1 |
| `Ukachi Benita` | 1 |

## Structural signals

- Pre-hackathon files present at the last pre-start commit: **0**
- First commit subject: `chore: initialize KEYS candidate B`
- On-chain program: **yes** (Anchor)
- AI co-authorship trailers: present

## On-chain artifacts

- Anchor program for the September family build: `ABjE6V5q9VbD3CAHDXxvztY5kXQmDXHRcEP1kZ4KSSfk` (Devnet).
- World's Fair program (post-hackathon continuation): `7pgPuPZSUUtFcvFtVGmS3piCE1bHY35kjb14vct9v45Z` (Devnet).
- Showcase Devnet transaction: `5QH3cn1ReQTaK4bvSc2wiwmXhzi8jFKJkKzoLWNndJTbgNS1cSDTKMf8sU8B7FXazu5nHhc1ubAP7ZpYBe9otFE3` (instruction `ExecuteSwapOnceWithPyth`).
- 16 unique Devnet explorer transaction links in README/evidence/docs.

## Claim vs. code

Platform says Solana enforces authority "where demo capital actually moves." True: demo SPL token, Devnet only. README explicitly disclaims mainnet, custody, brokerage and real securities. Now branded as a Colosseum World's Fair (Oct 2026) project — the Stocklana submission was an earlier September build.

**Integrations found in repo:** Pyth (capital-path verification), Orca (swap path in demo), Token-2022/SPL demo token, Tessera/PreStocks (listed tracks), MCP integration for agents.

## Forensic note

Highest commit volume (1,078 / 69 branches), but 300 post-deadline commits and the README now targets a later hackathon; code and claims were materially extended after submission.

## Raw log

`git_log_stat.txt` in this folder contains `git log --stat --all --full-history`.

## On-chain verification (RPC, 2026-10-23)

| Check | Result |
|---|---|
| Program `ABjE6V5q9VbD3CAHDXxvztY5kXQmDXHRcEP1kZ4KSSfk` on Devnet | **Exists**, executable, owner BPFLoader |
| Program `7pgPuPZSUUtFcvFtVGmS3piCE1bHY35kjb14vct9v45Z` on Devnet | **Exists**, executable, owner BPFLoader |
| Showcase transaction `5QH3cn1R…otFE3` | **Confirmed**, slot 510373601, 2026-10-12 19:46:02 UTC, success; instruction `ExecuteSwapOnceWithPyth`; invokes Pyth `pytd2…` and Orca `whirL…` |
| Program signature history | Sep 25 19:01 UTC (before deadline), Oct 3 14:09 UTC and later |
| Mainnet program | **None** — README explicitly disclaims mainnet execution |

The Devnet program and the Pyth/Orca swap are real. But the verified showcase transaction is from **October 12**, 17 days after the Stocklana deadline, and is part of the later World's Fair build. The Stocklana submission was Devnet-only.
