# Git Forensics — Afterhours

Generated 2026-10-23 from a full (non-shallow) clone. Hackathon window used: **2026-09-11 13:30 UTC → 2026-09-25 20:00 UTC** (platform fields).

## Repository

| Field | Value |
|---|---|
| Repo | https://github.com/wanesurf/afterhours-agentic-dao |
| GitHub created_at | 2026-09-25T19:07:55Z |
| GitHub pushed_at | 2026-09-27T15:28:34Z |
| Stars / forks at capture | 0 / 0 |
| Default branch | main |
| Clone size | see `repo/` |
| Languages (GitHub bytes) | JavaScript 455 KB, TypeScript 123 KB, CSS 77 KB, HTML 61 KB, Solidity 41 KB, Dockerfile 1 KB |

## Commit timeline

| Metric | Value |
|---|---:|
| Total commits (all branches) | 10 |
| First commit | 2026-09-25T15:10:19-04:00 |
| Last commit (all branches) | 2026-09-27T11:28:24-04:00 |
| Commits before 2026-09-11 13:30Z | 0 |
| Commits during hackathon | 8 |
| Commits after 2026-09-25 20:00Z | 2 |
| Branches | 3 |
| Peak commit day | 2026-09-25 (8 commits) |
| Lines added / deleted | 22,559 / 322 |
| File changes | 237 |

## Contributors

| Author | Commits |
|---|---:|
| `wanesurf` | 8 |
| `Helwan Mandé` | 2 |

## Structural signals

- Pre-hackathon files present at the last pre-start commit: **0**
- First commit subject: `Build governed desk demo with Realms reads and policy rehearsal`
- On-chain program: **no custom program**
- AI co-authorship trailers: none detected

## On-chain artifacts

- No deployed custom program (`programs` is optional/empty; README says "optional Solana programs when an onchain primitive is required").
- Realms DAO: `HLbzfAQP4b5oFBh8CeQ6DQSX1zr8kjjejxuywU2yYeCK`.
- Token mint `$AFTERHOURS`: `A9FBHUz352WGYC3GUpPdQe1bKUCLojvLMsa5uxatuYwn`.
- Execution is via Clawpump-powered agent + Meteora venues; Pyth used for market evidence.

## Claim vs. code

Platform says holders set the mandate and the agent puts treasury to work. The app's own agent prompt says: "The trading execution connections are still being built" and forbids claiming completed trades. So the DAO/governance and read-only agent are real; autonomous treasury execution is partly planned.

**Integrations found in repo:** Realms (SPL Governance), Pyth (AAPL/AAPLX/AAPLON basis), Meteora, Clawpump, x402 market data (legacy desk), Telegram/X.

## Forensic note

Only bounty winner confirmed by the platform (Stocknized Agent on Clawpump, $5,000). Repo is 2 days old, 10 commits, includes a `legacy/` folder from the earlier Robinhood desk and Solidity contracts.

## Raw log

`git_log_stat.txt` in this folder contains `git log --stat --all --full-history`.

## On-chain verification (RPC, 2026-10-23)

| Check | Result |
|---|---|
| Realms realm `HLbzfAQP4b5oFBh8CeQ6DQSX1zr8kjjejxuywU2yYeCK` | **Exists** on mainnet, owner `GovER5Lthms3bLBqWub97yVrMmEogzX7xNjdXpPPCVZw` (SPL Governance), 284 bytes |
| `$AFTERHOURS` mint `A9FBHUz352WGYC3GUpPdQe1bKUCLojvLMsa5uxatuYwn` | **Exists** on mainnet, Token-2022, decimals 6, supply **785,999.999007**, mint authority `null`, metadata `AFTERHOURS` |
| Custom program | **None**; repo says programs are optional |
| Submitted demo `https://afterhouragent.xyz/markets` | **HTTP 404**; root `https://afterhouragent.xyz/` is HTTP 200 |
| Autonomous execution | Agent prompt in repo: "The trading execution connections are still being built" |

The DAO and token are real on mainnet. The submitted `/markets` URL is dead, and the repo itself says autonomous trading execution is still being built. The $5,000 Clawpump bounty appears to reward the agentic-DAO framing and demo, not a working execution loop.
