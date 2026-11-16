# Git Forensics — Roster Finance

Generated 2026-10-23 from a full (non-shallow) clone. Hackathon window used: **2026-09-11 13:30 UTC → 2026-09-25 20:00 UTC** (platform fields).

## Repository

| Field | Value |
|---|---|
| Repo | https://github.com/Adityaakr/roster-stock-options |
| GitHub created_at | 2026-09-17T15:14:23Z |
| GitHub pushed_at | 2026-09-28T18:40:28Z |
| Stars / forks at capture | 2 / 1 |
| Default branch | main |
| Clone size | see `repo/` |
| Languages (GitHub bytes) | TypeScript 1048 KB, Rust 295 KB, CSS 108 KB, JavaScript 11 KB, Shell 5 KB |

## Commit timeline

| Metric | Value |
|---|---:|
| Total commits (all branches) | 140 |
| First commit | 2026-09-17T18:08:19+05:30 |
| Last commit (all branches) | 2026-09-29T00:10:25+05:30 |
| Commits before 2026-09-11 13:30Z | 0 |
| Commits during hackathon | 121 |
| Commits after 2026-09-25 20:00Z | 19 |
| Branches | 3 |
| Peak commit day | 2026-09-20 (40 commits) |
| Lines added / deleted | 71,357 / 6,399 |
| File changes | 1,054 |

## Contributors

| Author | Commits |
|---|---:|
| `Adityaakr` | 139 |
| `Akumar` | 1 |

## Structural signals

- Pre-hackathon files present at the last pre-start commit: **0**
- First commit subject: `Design port: landing page and product screens on the Lookthrough system, fixture cluster`
- On-chain program: **yes** (Anchor)
- AI co-authorship trailers: high (all or nearly all commits)

## On-chain artifacts

- Anchor program `FJUdsdmxAp3zAwZBg3ai34xzeCBDobnH1XDarvVa7uFV` (declared in `programs/roster_finance/src/lib.rs`).
- Registry `fixtures/registry/registry.devnet.json` is explicitly `"cluster": "devnet"` with 14 entries, 8 PreStocks pre-IPO. Each entry has two devnet escrow-proof signatures (quote + withdraw).
- Example devnet escrow proof: `4tDDKARQgFVE7a5JEKd4t832uru7C8gv636at1QgSTFozePftW5wPNLF2tFQi97YRZMhzFXemPLN3bnq1tveThF4` (NVDAx quote).
- `.env.example` sets `NEXT_PUBLIC_CLUSTER=fork` and RPC `http://127.0.0.1:8899`.
- `docs/SEEDING.md`: "Nothing in this file has been executed." Mainnet is a documented next step, not a live deployment.

## Claim vs. code

README states "14 markets" and the platform says "14 markets live on Solana." The repo shows 14 devnet/fork markets; no mainnet program deployment is present. README itself says mainnet is a "documented stop-and-ask step."

**Integrations found in repo:** PreStocks API, Pyth (Hermes/Benchmarks), xStocks/Token-2022, Tessera, Jupiter (planned Protected Buy), Kamino (one mention), Helius, Privy.

## Forensic note

The program ID keypair was committed to repository history (acknowledged in docs/SEEDING.md), which is why mainnet requires a fresh program ID.

## Raw log

`git_log_stat.txt` in this folder contains `git log --stat --all --full-history`.

## On-chain verification (RPC, 2026-10-23)

| Check | Result |
|---|---|
| Program `FJUdsdmxAp3zAwZBg3ai34xzeCBDobnH1XDarvVa7uFV` on Devnet | **Exists**, executable, owner `BPFLoaderUpgradeab1e11111111111111111111111` |
| Latest observed program transaction | `2ufKWEU75Ro5BmhcWPU35dkQin5k4WtbbRiggNVjC6rZDjhR3ZvbEJTsT8ABZc2Dz68w3oWke4iwtrhbFJnXiXhH`, slot 514311739, 2026-10-23 16:48:35 UTC, **success**, instruction `Quote` |
| Registry escrow transaction (e.g. `4tDDKARQ…veThF4`) | **Not retrievable** from public Devnet RPC on 2026-10-23 (null result; likely pruned) |
| Mainnet program | **None** |

The program is real and currently callable on Devnet. The specific escrow transactions embedded in `registry.devnet.json` could not be re-confirmed because the public Devnet RPC no longer serves those old signatures. The platform's "14 markets live on Solana" is therefore **Devnet live**, not mainnet; the README itself says "Next: mainnet seeding."
