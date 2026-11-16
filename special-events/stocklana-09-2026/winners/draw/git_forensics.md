# Git Forensics — Draw

Generated 2026-10-23 from a full (non-shallow) clone. Hackathon window used: **2026-09-11 13:30 UTC → 2026-09-25 20:00 UTC** (platform fields).

## Repository

| Field | Value |
|---|---|
| Repo | https://github.com/Nnadijoshuac/draw |
| GitHub created_at | 2026-09-14T00:52:38Z |
| GitHub pushed_at | 2026-09-21T18:34:48Z |
| Stars / forks at capture | 0 / 0 |
| Default branch | main |
| Clone size | see `repo/` |
| Languages (GitHub bytes) | TypeScript 281 KB, CSS 5 KB, Shell 2 KB, JavaScript 1 KB |

## Commit timeline

| Metric | Value |
|---|---:|
| Total commits (all branches) | 72 |
| First commit | 2026-09-14T01:55:11+01:00 |
| Last commit (all branches) | 2026-09-21T19:34:43+01:00 |
| Commits before 2026-09-11 13:30Z | 0 |
| Commits during hackathon | 72 |
| Commits after 2026-09-25 20:00Z | 0 |
| Branches | 3 |
| Peak commit day | 2026-09-14 (35 commits) |
| Lines added / deleted | 27,756 / 3,699 |
| File changes | 334 |

## Contributors

| Author | Commits |
|---|---:|
| `Nnadi` | 72 |

## Structural signals

- Pre-hackathon files present at the last pre-start commit: **0**
- First commit subject: `first commit`
- On-chain program: **no custom program**
- AI co-authorship trailers: none detected

## On-chain artifacts

- No custom Solana program. No `programs/` or `Anchor.toml`.
- Integrates Kamino Lend: `KLend2g3cP87fffoy8q1mQqGKjrxjC8boSyAYavgmjD`; xStocks market `5wJeMrUYECGq41fxRESKALVcHnNX26TAWy4W98yULsua`.
- All measurements are against a Surfpool mainnet fork; README states "Everything here runs against a mainnet fork, not mainnet."

## Claim vs. code

Platform pitch is "spend your tokenized shares without selling them." The live site is only a landing page; the app runs locally against a mainnet fork. No mainnet/devnet deployment.

**Integrations found in repo:** Kamino Lend, xStocks (Token-2022), Pyth, Privy, Helius, Next.js 16.

## Forensic note

Second place with no on-chain program and no deployed app; strength is the single-transaction flow (17 instructions / 1,036 bytes) and unusually honest "what works today" section.

## Raw log

`git_log_stat.txt` in this folder contains `git log --stat --all --full-history`.

## On-chain verification (RPC, 2026-10-23)

| Check | Result |
|---|---|
| Custom Solana program | **None** (no `programs/`, no `Anchor.toml`) |
| Cluster | **Mainnet fork only**; README: "Everything here runs against a mainnet fork, not mainnet." |
| Kamino program referenced | `KLend2g3cP87fffoy8q1mQqGKjrxjC8boSyAYavgmjD` (mainnet) |
| xStocks Kamino market | `5wJeMrUYECGq41fxRESKALVcHnNX26TAWy4W98yULsua` |
| Deployed app | Landing page only; no app deployment |

Second place went to a **fork-only prototype with no custom program and no deployed product**. The technical merit is the single-transaction flow (17 instructions / 1,036 bytes); the on-chain evidence is a local fork, not a public cluster.
