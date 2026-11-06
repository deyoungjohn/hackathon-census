# Git Forensics — Xorr Finance

Generated 2026-10-23 from a full (non-shallow) clone. Hackathon window used: **2026-09-11 13:30 UTC → 2026-09-25 20:00 UTC** (platform fields).

## Repository

| Field | Value |
|---|---|
| Repo | https://github.com/nickthelegend/xorr-solana |
| GitHub created_at | 2026-09-17T08:00:16Z |
| GitHub pushed_at | 2026-10-01T18:06:29Z |
| Stars / forks at capture | 0 / 0 |
| Default branch | main |
| Clone size | see `repo/` |
| Languages (GitHub bytes) | TypeScript 6813 KB, Solidity 4511 KB, JavaScript 2142 KB, HTML 143 KB, Python 44 KB, PLpgSQL 19 KB, Shell 11 KB, JSON5 4 KB, Handlebars 3 KB, Dockerfile 3 KB, CSS 3 KB, Makefile 2 KB, Ruby 0 KB |

## Commit timeline

| Metric | Value |
|---|---:|
| Total commits (all branches) | 870 |
| First commit | 2026-09-06T00:38:20+05:30 |
| Last commit (all branches) | 2026-10-01T23:36:17+05:30 |
| Commits before 2026-09-11 13:30Z | 277 |
| Commits during hackathon | 571 |
| Commits after 2026-09-25 20:00Z | 22 |
| Branches | 135 |
| Peak commit day | 2026-09-17 (163 commits) |
| Lines added / deleted | 902,021 / 40,974 |
| File changes | 6,487 |

## Contributors

| Author | Commits |
|---|---:|
| `nickthelegend` | 767 |
| `Nivesh Gajengi` | 96 |
| `xorr` | 7 |

## Structural signals

- Pre-hackathon files present at the last pre-start commit: **2009**
- First commit subject: `xorr-eth: EVM core for ETH Online (Privy, 1inch, The Graph)`
- On-chain program: **no custom program**
- AI co-authorship trailers: high (all or nearly all commits)

## On-chain artifacts

- No custom Solana program. Uses SPL `ApproveChecked` delegate permissions and Token-2022 issuer controls.
- Mainnet delegate key: `ACikuhfPnynwUs9yYzGmNybAdRK2AtfMLLovWzdkcSEL`.
- Mainnet payer: `6usPSsycKfrcmEc8zxmRmjVvUCGu2Ygf89RHk7peauhc`; venue vault: `CZ1JQUm7CbTrvUimxzpZZAPRbe65d5SV2R91yjAa82i9`.
- Mainnet transaction examples (from `docs/MAINNET-LOG.md` history): `2vSM5dsQJzmPmTPcxHgiAvNpkQVis7JPxVvdwTmq6M3mcMMrry2PNUxaexEPHB3YByZNaJjtH7Cj3m5QefNaYAyE`, `4ct3teXX5nfMK3tV2UfaQVVA3BgrETPFq8Tuv1LPN9mbZNHqh1Ld4u5FvFpPkCN9wwVUQQRfn4iZXQiU6rnueeuX`, `2bhMmCDsXV9R8ZMfkjAjeWEosWPwS1HRD9UduKpgSgHr2zPCKwyefwkXUzb2EMdtmw5awGS4WdaUMttFByCh7wYK`.
- Current `main` HEAD (2026-09-25 18:24 +05:30) has only a 17-line stub of `docs/MAINNET-LOG.md`; the full log and signatures exist on later commits/branches not merged into `main`.

## Claim vs. code

Platform says "Live on mainnet: xStocks and pre-IPO tokens through Jupiter, guarded by Pyth." The README supports mainnet operation with signatures. However, the full transaction log is not on `main`, and 277 commits/2,009 files predate the hackathon, imported from an earlier EVM project.

**Integrations found in repo:** Privy embedded wallets, Jupiter v6, Backed xStocks, Tessera T-Tokens, Meteora DLMM, Pyth Equity.US feeds, Helius, Postgres/Hono executor, Expo (web/iOS/Android).

## Forensic note

Largest forensic red flag: GitHub repo created 2026-09-17, but first commit is 2026-09-06 and first commit subject is "xorr-eth: EVM core for ETH Online". 4.6 MB of Solidity remains in the repo. The Solana product is a pivot of a pre-existing multi-chain codebase, not a 2-week from-scratch build.

## Raw log

`git_log_stat.txt` in this folder contains `git log --stat --all --full-history`.

## On-chain verification (RPC, 2026-10-23)

| Check | Result |
|---|---|
| Custom Solana program | **None** (SPL `ApproveChecked` delegate model) |
| Payer `6usPSsycKfrcmEc8zxmRmjVvUCGu2Ygf89RHk7peauhc` | **Exists** on mainnet; active |
| Latest observed payer transaction | `3WnkN92jpPGQEo64tCec9pHkyGXtcEtqoe4KQZzAoNBqEYjmXyi5hpC3vb9eUNfewe41ren9UGPHoDs3r8qQcmWW`, slot 450507604, 2026-09-26 00:00:11 UTC, **success**; SPL Token instruction involving delegate `ACikuhfPnynwUs9yYzGmNybAdRK2AtfMLLovWzdkcSEL`, source/destination token accounts and USDC mint |
| Delegate token account `ACikuhf…kcSEL` | **Not found** now (closed/revoked after use) |
| Cited mainnet proof transactions (`2vSM…`, `4ct3…`, `2bhM…`) | **Not retrievable** from public mainnet RPC on 2026-10-23 (history pruning) |
| `docs/MAINNET-LOG.md` on `main` | 17-line stub; full log only on unmerged branches |

The mainnet delegate flow has real evidence: a successful Sep 26 SPL Token transaction after the deadline, with the delegate account appearing as a signer/authority. The specific transactions cited in the docs cannot be re-fetched through the public RPC, and the full proof log was never merged to `main`.
