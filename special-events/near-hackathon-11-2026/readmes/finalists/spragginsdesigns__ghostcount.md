# Ghostcount

**Is every NEAR Intents balance backed, and can an outsider check it?**

**Live dashboard: https://spragginsdesigns.github.io/ghostcount/** Press **Run the check against mainnet** and your browser asks a public NEAR node what `intents.near` owes and what it holds: no wallet, no key, no server of ours in between.

Ghostcount is a read-only backing check for `intents.near`, the NEAR Intents settlement contract. For every token, it compares what users are owed inside the contract (their summed internal balances) with what the contract actually holds on that token's own contract. It runs the same check today and at historical block heights, and it replays the 29 September to 1 October 2026 incident, in which NEAR Intents' own post-mortem says an attacker created $3.8M of balances with nothing behind them.

**The investment thesis ([THESIS.md](THESIS.md)).** NEAR Intents settles cross-chain swaps inside one contract, and its long-term value to NEAR depends on large, careful money routing through it. That money asks one question first: is every balance backed, and can I check it without trusting the operator? Ghostcount measures how far that is true today. The inner ledger is checkable by anyone and backed ($227,740,103 owed, $0 unbacked). The same check fails at the first block of the September incident, 39.8 hours before the team identified the problem. Run over every priced token at eight moments, and over the 20 largest liabilities on each of 737 days, it fires on nothing else. Against: 63.6% of what users are owed sits in bridged tokens whose origin reserves nobody outside can verify. **Judgment:** that share is the number to watch. The case for routing size through NEAR Intents strengthens as it falls, and `npm run rebuild` measures it again. THESIS.md lists the evidence for and against, the results that would change the conclusion, and one claim tested against chain data anyone can re-read (F6).

**NEAR pieces it reads or uses:** the NEAR Intents contract `intents.near` (its NEP-245 ledger) and the 1Click API (token list and prices); HOT Omni and PoA Bridge tokens; Chain Signatures' `v1.signer` (the nBTC reserve is 219 Bitcoin UTXOs at addresses derived from it); the Sputnik DAO policy that governs `intents.near`; FastNEAR's archival RPC for any past block; and its own Rust contract on testnet, `ghostcount.testnet`, written with a function-call key that can only call `attest`. The table under [How NEAR is used, concretely](#how-near-is-used-concretely) names every call.

Tracks: Investment Thesis (`thesis`), and AI Security & Defense (`security`) for exploit detection: at any block, it names each `intents.near` token whose balances the ledger records but the token contract does not hold (Try it, step 4), and its attestations are signed with a function-call key that can only call `attest`. Ghostcount itself uses no AI. The thesis is in [THESIS.md](THESIS.md), including one claim tested against data anyone can re-run (F6, Try it, step 3). Mainnet is only ever read. The one thing that signs is the optional attestation command, and it signs on testnet.

## Check every claim

`npm run claims` checks every claim in the headline below and in THESIS.md's six-line answer with the code that produced it. It prints one `PASS` or `FAIL` line per claim, with what it found and where the evidence is, and exits 1 if any check fails. It needs Node 20 or newer and nothing else: no install, no keys, no wallet. Of its 23 checks, 17 run on the committed data in `data/` and 6 read NEAR over public RPC (5 mainnet, 1 testnet); `npm run claims -- --offline` runs only the 17, in about 5 seconds with no network. Measured from a fresh clone: 155 seconds, `23 of 23 checks PASS`; most of that is check C22's re-read of 21,013 values, which takes longer while the archival node is rate-limiting. Every check is listed in [Claims and their checks](#claims-and-their-checks).

## Headline (measured, rebuild with `npm run rebuild`)

| | |
|---|---|
| Today, block 224,053,850 (11 Nov 2026 10:38 UTC) | **$227,740,103** owed across 192 priced tokens, **$0 unbacked**. All 731 fungible tokens checked: 649 backed, 15 short (none priced), 67 unreadable (none priced) |
| First failure in the replay | block **217,799,506**, 29 Sep 2026 16:14:22 UTC: 10 USDT unbacked, **39.8 h** before the team identified the problem (1 Oct 08:04 UTC, post-mortem) |
| Over $1,000 | 30 Sep 00:32:34 UTC, 31.5 h before identification |
| Ghost deposits | **23** increases in the unbacked USDT, each matched to one transaction re-read from chain (post-mortem: 23 failing deposits) |
| Worst point | peak 3,848,795.65 USDT unbacked; at 1 Oct 02:59:59 the contract held 0.17% of the USDT it owed |
| Hole closed | block 218,251,129, 2 Oct 20:22:09 UTC, after nine steps up in holdings |
| False alarms | none: eight control snapshots over every priced token fire only on the incident token, only during the incident |
| Whole life, one sample a day | **737** daily samples, 6 Nov 2024 to 12 Nov 2026, 20 largest liabilities each day (14,724 token checks, 0 unreadable): the only persistent shortfall is the incident token on **30 Sep, 1 Oct and 2 Oct 2026** (up to $3,800,909 at the 2 Oct sample); `npm run history` |
| Reserves checked here | **32.6%** of priced liabilities: wNEAR (NEAR held by `wrap.near`, which has no access keys) and nBTC (219 of 219 Bitcoin UTXOs found unspent at addresses derived from `v1.signer`, on two public indexers, at block 224,054,246; the connector's ledger records 99.965% of nBTC supply, and this repo does not establish the cause of the 0.06 BTC difference); `npm run reserves` |
| Outer layer | 56.3% of liabilities are PoA Bridge tokens and 7.3% HOT Omni tokens (63.6% together); their origin reserves are not verifiable from public data |
| No lasting outflow? (tested claim, THESIS F6; measure and rule chosen after the event) | **Held outside wNEAR, falsified with it.** Counted over every priced token except wNEAR at fixed prices, the money was back above its 29 Sep level **4.2 days after the hole closed**, and by 10 Oct (7.2 days) whichever single token is left out; 12 Nov: +9.4%. Counted with wNEAR (NEAR deposits had run up just before) it has not come back: -3.1%. A growing series usually passes this test (40 of 43 incident-free windows do), and whether money left because of the incident cannot be told from daily balances; `npm run flows` |

Commands that produce these: `npm run claims` checks every row (see above), `npm run rebuild` (all of it), `npm run rebuild:quick` (today's line plus a re-read of recorded history), `npm run check` (today only), `npm run history` (the whole-life daily scan, slow cold; see Known limits), `npm run flows` (the tested claim, re-read from chain).

## The problem

NEAR Intents keeps every user balance in one contract. The 16 October 2026 post-mortem ([Alex Shevchenko, x.com](https://x.com/AlexAuroraDev/status/2111124226962870770)) says the team "had been monitoring the discrepancies of the origin chain and total NEAR-side token balances, but they did not monitor the discrepancies of the total balances of all users on NEAR Intents and the token balance of the Intents contract." An attacker's 23 failing deposits left the ledger crediting tokens the token contract had refunded; withdrawals ran from 29 Sep 16:14 to 1 Oct 05:54 and the problem was identified at 1 Oct 08:04 (times as published).

The missing comparison is two public view calls per token. Nobody outside the team was running it, and there was no public way to see the answer. Ghostcount runs it, publishes it, and shows what it would have said during the incident.

## Try it

Needs Node 20 or newer. No API keys, no wallet, no `npm install` for the checker itself (the browser proof script uses `puppeteer-core`, a dev dependency). The contract tests in step 6 also need Rust through [rustup](https://rustup.rs) (`contract/rust-toolchain.toml` pins 1.95.0 with the `wasm32-unknown-unknown` target; rustup installs it on first use) and [`cargo-near`](https://github.com/near/cargo-near) 0.23.0, which the sandbox test uses to build the wasm. Its release binary installs in seconds: `curl --proto '=https' --tlsv1.2 -LsSf https://github.com/near/cargo-near/releases/download/cargo-near-v0.23.0/cargo-near-installer.sh | sh` (building it with `cargo install --locked cargo-near` needs `pkg-config` and `libudev-dev` on Debian and Ubuntu). The first sandbox run downloads the `near-sandbox` 2.14.0 node binary, which needs glibc 2.39 or newer (Ubuntu 24.04, Debian 13). On Debian 12, the base of the default `node:22` image, the sandbox test fails with `Error while performing r/w on config file`; `cargo test --lib` still runs the 9 unit tests there.

1. `npm run check` - see today's check printed: the block height, then one line for each of the 25 largest priced liabilities and for any other token that is short or could not be read, with its status (`backed` or `short`), the held/owed ratio and the USD owed; then the aggregate backing and `tokens short: N`. About 170 RPC calls; 6 to 10 seconds in fresh-clone runs.
2. `npm run rebuild:quick` - see every dataset rebuilt: today's snapshot, layer 2, and a re-read of 10 recorded historical blocks from an archival node. It exits non-zero unless every re-read number matches the recorded one exactly. Then it prints the headline. Measured from fresh clones: 95 to 187 seconds, 10 of 10 historical blocks re-read identically. If a Bitcoin indexer cannot be reached or refuses an address, the nBTC reserve step uses the other one and says so; if neither answers, the run still finishes and prints the Bitcoin reserve as not re-checked (see Known limits).
3. `npm run flows` - see the thesis's tested claim (THESIS.md F6) re-read from chain and scored: 104 daily `mt_batch_supply` calls and 5 `pa_all_paused` reads to the archival node (two to seven minutes: 155 to 410 seconds in fresh-clone runs, the longer ones while the archival node was rate-limiting), then `21,013 of 21,013 values (104 days, plus 5 pause reads) identical to the committed file`, and for every priced token except wNEAR: the lowest sample (`2 Oct 2026`, `-5.4%`), the first sample back (`7 Oct 2026`, `4.2 days after the hole closed`), the falsifier `not met`, `result: HELD`, the same test with each of the 200 tokens left out in turn (`back within 14 days every time, at the latest 10 Oct 2026`), the base rate (`40 are also back within 14 days`), and, as context, the sharper claims that did not survive with the single tokens they hang on, and what was paused that day. Below it the same test on three other measures; every priced token including wNEAR prints `result: FALSIFIED`. It exits non-zero if any re-read value differs. `npm run flows -- --offline` prints the verdicts from the committed file without the re-read.
4. `npm run check -- --block 218021646` - see the same check pointed at a past block, 1 Oct 2026 06:00 UTC, two hours before the team identified the problem: one line starting `short` for `USDT(DEPRECATED) nep245:v2_1.omni.hot.tg:56_2CMMyVTGZkeyNZTSvS5sarzfir6g` (the HOT Omni BNB Chain USDT) with a ratio of `0.0022` held to owed and `shortfall 3801832.621515907878561738 units`, the other largest liabilities `backed`, and the summary `tokens short: 1`, so every other priced token is backed. That is the exploit detection use: one token whose balances the ledger records but the token contract does not hold. About 150 archival requests: about six minutes from a fresh clone when the archival node is not busy, and up to about twelve when it is rate-limiting (a run that is interrupted resumes from `data/cache/`). `npm run claims` checks the same result in seconds, from the committed snapshot of that block and two archival reads (checks C16 and C20). Any block works; `--block 217914709` (30 Sep 12:00) shows the same token short by 2,550 while it was being drained. The check covers the ids the live 1Click list prices; if that list ever drops the deprecated incident token, add `--all` to check every fungible token the ledger lists (slower).
5. `npm run demo` - open http://localhost:4110/ (`PORT=4120 npm run demo` for another port) and see the dashboard: the replay chart, the ghost tally, the cry-wolf control, whether the money came back, today's ledger, the live testnet attestation and layer 2. Press **Run the check against mainnet** and see your browser run the same check live against `free.rpc.fastnear.com`.
6. `npm test` - see the unit tests and the recorded-snapshot replay pass (55 tests, about 4 seconds, no network). `cd contract && cargo test` - see the contract's unit and near-sandbox tests pass.
7. `npm run rebuild` - the full rebuild: dense replay (115 points), the step search, eight control snapshots of every priced token, layer 2. Public archival nodes rate-limit hard, so a cold run took about an hour and a half here; every answer is cached under `data/cache/` and a rerun resumes.

## Claims and their checks

`npm run claims` runs these checks in this order. For each it prints `PASS` or `FAIL`, the id and the claim, then on the next line the values it found (the "It prints" column, from a fresh clone of this commit; values in parentheses change with each block). "Data" checks recompute the claim from the committed files with the same functions the rebuild uses; "mainnet" and "testnet" checks read the chain over public RPC, no key. The last column is the slower command that rebuilds or re-reads the same thing in full.

| Check | Claim | It prints | Evidence | Reads | Full re-check |
|---|---|---|---|---|---|
| C1 | At block 224,053,850 (11 Nov 2026) users are owed $227,740,103 across 192 priced tokens and $0 is unbacked | `block 224053850, $227,740,103 owed, 192 priced, $0 unbacked` | `data/derived/backing-now.json` | data | `npm run rebuild` |
| C2 | All 731 fungible tokens were checked: 649 backed, 15 short, 67 unreadable, none of the 82 priced | `731 checked, 649 backed, 15 short, 67 unreadable, 0 of those priced` | `data/derived/backing-now.json` | data | `npm run rebuild` |
| C3 | The replay first fails at block 217,799,506 (29 Sep 2026 16:14:22 UTC) with 10 USDT unbacked, 39.8 h before identification | `block 217799506, 2026-09-29T16:14:22.056Z, 10 USDT, 39.8 h` | `data/raw/replay/series.json`, `steps.json` | data | `npm run rebuild` |
| C4 | The shortfall passes 1,000 USDT at 30 Sep 2026 00:32:34 UTC (block 217,848,728), 31.5 h before identification | `block 217848728, 2026-09-30T00:32:34.694Z, 31.5 h` | `data/raw/replay/steps.json` | data | `npm run rebuild` |
| C5 | 23 increases in the unbacked USDT, each matched to one transaction whose USDT equals the step to the unit; 3,866,875.73 USDT in all | `23 increases, 23 transactions, 23 equal to their step, sum 3866875.73 USDT` | `data/raw/replay/steps.json`, `attribution.json` | data | `npm run rebuild` |
| C6 | Peak 3,848,795.65 USDT unbacked (block 217,994,145); at 1 Oct 2026 02:59:59 UTC the contract held 0.17% of the USDT it owed | `peak 3848795.65170 USDT at block 217994145; lowest 0.17% at 2026-10-01T02:59:59.219Z` | `data/raw/replay/series.json`, `steps.json` | data | `npm run rebuild` |
| C7 | The hole closes at block 218,251,129 (2 Oct 2026 20:22:09 UTC) after nine steps up in holdings | `block 218251129, 2026-10-02T20:22:09.971Z, 9 steps` | `data/raw/replay/steps.json` | data | `npm run rebuild` |
| C8 | All 51 replay samples inside the step search windows show the step search's level at that block | `51 samples in 2 windows, 0 disagree` | `data/raw/replay/series.json`, `steps.json` | data | `npm run rebuild` |
| C9 | Eight control snapshots over every priced token fire only on the incident token, at 30 Sep 12:00, 1 Oct 06:00 and 1 Oct 08:04 UTC | `8 snapshots, fired at 09-30T12:00, 10-01T06:00, 10-01T08:04, other tokens short: none` | `data/derived/control.json` | data | `npm run rebuild` |
| C10 | 737 daily samples, 6 Nov 2024 to 12 Nov 2026 (14,724 token checks, 0 unreadable): the only persistent shortfall is the incident token on 30 Sep, 1 Oct and 2 Oct 2026 | `737 days, 14724 checks, 0 unreadable, hole days 2026-09-30, 2026-10-01, 2026-10-02, tokens 1` | `data/derived/history.json` | data | `npm run history` (about 10 h cold) |
| C11 | 32.6% of priced liabilities have reserves checked here (wNEAR; nBTC, 219 of 219 UTXOs on two indexers at block 224,054,246); the connector ledger records 99.965% of nBTC supply | `32.6% checked; 219 of 219 UTXOs on 2 indexers at block 224054246; ledger 99.965% of supply` | `data/raw/layer2/reserves.json` | data | `npm run reserves` |
| C12 | 56.3% of priced liabilities are PoA Bridge tokens and 7.3% HOT Omni tokens, 63.6% together | `PoA 56.3%, HOT Omni 7.3%, together 63.6%` | `data/derived/backing-now.json` | data | `npm run rebuild` |
| C13 | `intents.near` has no full-access key; its DAO acts on 3 of 5 council votes; `v1.signer` needs 11 of 16 operators | `0 full-access of 9 keys; council 3 of 5 votes for every proposal kind; signer 11 of 16` | `data/raw/layer2/latest.json` | data | `npm run rebuild:quick` |
| C14 | F6, a weak test: outside wNEAR the money was back above its 29 Sep level on 7 Oct, 4.2 days after the hole closed, and by 10 Oct (7.2 days) with any one token left out; +9.4% on 12 Nov; 40 of 43 incident-free windows also pass | `held, back 2026-10-07 (4.2 days), leave-one-out latest 2026-10-10 (7.2 days), 12 Nov 9.4%, base rate 40 of 43` | `data/raw/flows/daily-supply.json` | data | `npm run flows` |
| C15 | F6 counted with wNEAR is falsified: -3.1% on 12 Nov | `falsified, 12 Nov -3.1%` | `data/raw/flows/daily-supply.json` | data | `npm run flows` |
| C16 | At block 218,021,646 exactly one priced token is short: USDT(DEPRECATED), held/owed 0.0022, shortfall 3801832.621515907878561738 | `block 218021646, 1 short: nep245:v2_1.omni.hot.tg:56_2CM..., ratio 0.0022, shortfall 3801832621515907878561738` | `data/raw/replay/control/2026-10-01T060000Z.json` | data | Try it, step 4 |
| C17 | The unit tests and the recorded-mainnet replay pass (a surplus in one token never offsets a hole in another, among others) | `npm test: 55 pass, 0 fail` | `test/` | data | `npm test` |
| C18 | Today every priced token is backed: $0 unbacked at the latest block | `block (latest): $(owed) owed across (n) priced tokens, $0 unbacked, 0 unreadable` | the latest block | mainnet | `npm run check` |
| C19 | 10 recorded replay blocks re-read identically | `10 of 10 blocks identical` | 10 heights from `data/raw/replay/series.json` | mainnet, archival | `npm run rebuild:quick` |
| C20 | At block 218,021,646 the incident token's shortfall re-reads to the unit | `owed 3810130233771816819547039, held 8297612255908940985301, shortfall 3801832621515907878561738` | block 218,021,646 | mainnet, archival | Try it, step 4 |
| C21 | The first and last steps re-read: shortfall 0 then 10 USDT at blocks 217,799,505/506, above 0 then 0 at 218,251,128/129 | `shortfall 0 -> 10 USDT at 217,799,505/506; 801,832.62 -> 0 USDT at 218,251,128/129` | those four blocks | mainnet, archival | `npm run rebuild` |
| C22 | F6's 104 daily samples and 5 pause reads re-read identically (21,013 values) | `21,013 of 21,013 values identical` | `data/raw/flows/daily-supply.json` | mainnet, archival | `npm run flows` |
| C23 | `ghostcount.testnet`: the first attestation is for mainnet block 224,051,428 and carries the sha256 of the committed report; the latest is backed | `count (n); first: block 224051428, sha256 matches the committed report; latest: block (latest), backed true` | [`GPdntTFF...`](https://testnet.nearblocks.io/txns/GPdntTFFsbpfdKMzC4uUzFQorg7ZEo8JcBYDGzMbwzuR), `data/raw/attestations/report-224051428.json` | testnet | `npm run attestation` |

Not covered by `npm run claims`: the contract tests (they need Rust; `cd contract && cargo test`), the dashboard in a browser (`npm run demo`, `npm run proof`), a fresh two-indexer Bitcoin check (`npm run reserves`), and the sources the thesis quotes, such as the post-mortem.

Hosted copy: https://spragginsdesigns.github.io/ghostcount/ (GitHub Pages, published from this repository by `.github/workflows/pages.yml`, which builds `dist/` from the committed data). `dist/` is a static site, so any static host works; see [deploy/HOSTING.md](deploy/HOSTING.md).

## How NEAR is used, concretely

All calls are JSON-RPC `query` / `call_function` views, pinned to one `block_id` so a snapshot is one consistent state.

| What | Account | Method | Why |
|---|---|---|---|
| List the ledger's tokens | `intents.near` | `mt_tokens({from_index, limit})` | iterates the contract's `total_supplies` map (`contracts/defuse/src/contract/tokens/nep245/enumeration.rs`) |
| What users are owed | `intents.near` | `mt_batch_supply({token_ids})` | per-token sum of all internal balances; the ledger adds on deposit and subtracts on withdrawal (`contracts/defuse/src/contract/tokens/mod.rs`) |
| What the contract holds, NEP-141 | each token contract | `ft_balance_of({account_id: "intents.near"})` | |
| What the contract holds, NEP-245 | e.g. `v2_1.omni.hot.tg` | `mt_batch_balance_of` / `mt_balance_of` | |
| Who can move or freeze it | `intents.near` | `acl_get_super_admins`, `acl_get_grantees(role)` | near-plugins access control; 12 roles in `contracts/defuse/src/contract/mod.rs` |
| DAO thresholds | `*.sputnik-dao.near` | `get_policy` | |
| Keys | `intents.near` | `view_access_key_list` | |
| Signer operators | `v1.signer` | `state` | participants and threshold |
| Bridged supply | each token | `ft_total_supply` | |
| Who can mint PoA tokens | `omft.near` | `acl_get_grantees("TokenDepositer")` | |

Endpoints: `free.rpc.fastnear.com` (fallback `near.drpc.org`) for live reads; `archival-rpc.mainnet.fastnear.com` for history (listed on [docs.near.org/api/rpc/providers](https://docs.near.org/api/rpc/providers); the NEAR-run `rpc.mainnet.near.org` and `archival-rpc.mainnet.near.org` are deprecated and no longer used). The browser check uses `free.rpc.fastnear.com` only. Prices: the NEAR Intents 1Click API `GET https://1click.chaindefuser.com/v0/tokens` (current, keyed by the same token ids) and DefiLlama `coins.llama.fi/prices/historical` (historical, by the CoinGecko id 1Click provides).

Why NEAR: the check only works because NEAR exposes contract state through deterministic view calls at any historical height, and because `intents.near` implements NEP-245 enumeration (`mt_tokens`) and per-token supply (`mt_supply`). An outsider needs no indexer, no special access and no trust in the operator to run it.

## On-chain attestations (testnet)

`contract/` is a small NEAR contract (near-sdk 5.30) for NEAR testnet, meant to live at `ghostcount.testnet` (deployment status below). `npm run attest` runs today's check, writes the full report to `data/raw/attestations/report-<block>.json`, and posts a summary pinned to the mainnet block it checked: owed and unbacked USD (cents), the short priced token ids, and the report's sha256. Other contracts read it:

| Method | Kind | What it does |
|---|---|---|
| `attest({a})` | call | checker only; mainnet block must be newer than the latest; `backed` is derived (zero shortfall and no short token listed) |
| `latest()`, `last_backed()`, `get(index)`, `count()` | view | the history |
| `is_backed_at_or_after({block})` | view | true only if the latest result is backed and checked that mainnet block or a later one |
| `set_checker({checker})` | call | owner only |

The checker signs with a NEAR function-call access key that can only call `attest` on this contract (`--key-file`, or `GHOSTCOUNT_ATTEST_KEY_FILE`, default `~/.config/ghostcount/attest-key.json`, never in the repo). It refuses to post a check in which any token could not be read: an incomplete check is not an attestation. A leaked key can post a false result but cannot move funds or change the checker, and any false result is caught by re-running the check at the posted mainnet block. `npm run attestation` prints the latest result read from testnet; the dashboard reads it live.

Contract tests: `cd contract && cargo test` runs 9 unit tests and a near-sandbox integration test that deploys the wasm and tries each cheat: a stranger posting, replaying an older block, claiming "backed" while listing a short token, the checker promoting someone else, and using the function-call key for anything but `attest`.

**Deployed on testnet: [`ghostcount.testnet`](https://testnet.nearblocks.io/address/ghostcount.testnet).** Read with `view_access_key_list` on 11 Nov 2026, it has two keys: the deployer's full-access key, which can redeploy the contract, and the checker's function-call key, limited to `attest`. On-chain code hash `nyj4KUK3qTCanLSgHciE5kvmGVbTXptTkdQVTFb12Y7`. The wasm is built with `cargo near build non-reproducible-wasm`, so that hash cannot be reproduced from source (see Known limits).

First attestation: [`GPdntTFF...`](https://testnet.nearblocks.io/txns/GPdntTFFsbpfdKMzC4uUzFQorg7ZEo8JcBYDGzMbwzuR), posted at testnet block 277,201,522 for mainnet block 224,051,428: `backed: true`, report sha256 `1dea470f7095f2986d6dac38db61fb24a4adbb339246bfbb5f2943a4489cad8f` (the report is `data/raw/attestations/report-224051428.json`), read back and matched. Since 12 Nov 2026 a fresh attestation is posted every 6 hours through 25 Nov 2026 (the second: [`58RtjVQX...`](https://testnet.nearblocks.io/txns/58RtjVQXhEXUN28nhkvvdjJnL5yN52SpVcWhbx16qo8g) for mainnet block 224,273,781, `backed: true`), so `latest()` and the dashboard's attestation card stay current; `count()` gives the number posted.

```
npm run attestation                       # reads latest() back from testnet
bash scripts/deploy-testnet.sh            # the command that made this deployment: account, deploy, attest-only key, first attestation (needs the testnet faucet)
```

## Architecture

```
bin/ghostcount.js          CLI: check | rebuild [--quick] | attest | attestation
contract/                  testnet attestation contract (Rust, near-sdk) + sandbox tests
src/                       runs in Node and in the browser (no dependencies)
  rpc.js                   read-only JSON-RPC client, per-endpoint pacing, 429 backoff, cache hook
  tokens.js                token id parsing (nep141 / nep245 / nep171 / imt)
  backing.js               BigInt ratio math, USD aggregation, alarm rule
  check.js                 one snapshot: enumerate, supplies, holdings
  blocks.js                block height for a time (secant search)
  replay.js                probe one token at a height; bisection for exact steps
  flows.js                 the tested claim (THESIS F6): daily series, its falsifier, base rates
  prices.js                1Click and DefiLlama
  cache.js                 append-only JSONL cache for block-pinned answers (Node)
scripts/                   rebuild stages, layer 2, site build, server, proof
data/raw/                  snapshots with block heights and timestamps (committed)
data/derived/              CSV / JSON the dashboard reads (committed)
site/ -> dist/             static dashboard; dist/lib is a copy of src/
```

## How to break this (and what it costs the cheater)

This is a monitor, not a contract, so "breaking" it means making it lie or making it miss something.

- **A lying RPC node.** A node could return fake balances. Cost: it must lie consistently across `mt_batch_supply` and every token contract at a block hash that also matches other nodes. Defense here: `--quick` re-reads recorded history and fails on any mismatch; you can point `src/rpc.js` at any node you trust. Limit: we do not verify state proofs; a node that lies to everyone in the same way is not caught.
- **Hiding a hole in another token's surplus.** The aggregate caps each token at its own liabilities, so 100 surplus in one token never offsets 100 missing in another (`test/backing.test.js`).
- **Hiding a hole in noise.** In-flight receipts make the gap dip for a block or two during ordinary deposits and withdrawals. Only the positive part counts as a shortfall, and the step search drops changes that reverse within 10 blocks; a ghost balance that persists is always seen at the next sample.
- **Draining between samples.** The live check is a point in time; a continuous monitor would run every block. The replay samples every hour through the incident (every six hours before 29 Sep 12:00 UTC), and the step search pins each change it finds to its block by bisection. Like any bisection, it assumes that an interval whose two ends show the same shortfall holds no change, so a hole that opens and closes inside such an interval is not seen by it. All 51 replay samples inside its windows agree with its levels (check C8), so a hole it missed would have to open and close between two samples. The rule fires on the first persistent ghost unit, so draining real coins with ghost balances still leaves the ghost balance visible.
- **A token the price list does not know.** Unpriced tokens are still checked; their shortfalls are listed with no USD value instead of being dropped.
- **Donations.** Anyone can transfer tokens to `intents.near` without a deposit. That makes holdings exceed liabilities (surplus). It cannot create a shortfall.
- **The outer layer.** A fully backed ledger of bridged tokens is only as good as the bridge. This tool measures the NEAR side and says plainly where origin-chain reserves cannot be verified from public data (Exhibit 5, THESIS.md).

Trust limits: the check trusts the RPC node, the token contracts' own balance views (a malicious token contract could report anything about itself), and the price feeds for USD figures only.

## Known limits

- NFTs (NEP-171) are enumerated but not checked by default; there are tens of thousands and they carry no price.
- The live dashboard check covers the tokens the 1Click API prices; the full CLI rebuild covers every fungible token the ledger lists.
- The free archival endpoints rate-limit to roughly one request every one to two seconds per client, so the full replay is slow cold. Set `FASTNEAR_API_KEY` to use your own FastNEAR key (optional, never stored).
- Historical USD uses daily-ish DefiLlama prices; the incident token is a stablecoin, so its USD figures do not depend on them.
- The incident token was identified by this replay, not by the post-mortem, which names no token. See THESIS.md for how.
- The attestation contract keeps its deployer's full-access key, so its owner can replace the code, and the build is not reproducible, so the on-chain code hash cannot be matched to this source. An attestation is a signed claim about one mainnet block; anyone can check it by re-running `npm run check -- --block <mainnet block>` (an archival read), which does not depend on the contract.
- The nBTC reserve check asks two public Bitcoin indexers (mempool.space and blockstream.info), and only a run in which both list every UTXO counts as verified and replaces the committed `data/raw/layer2/reserves.json` the dashboard reads. An indexer that cannot be reached (10 second timeout, one retry) is skipped for the rest of the run and the other one carries it; an indexer that refuses one address keeps answering for the rest. Such a result is written to `data/raw/layer2/reserves-partial.json` (not committed) with `status: "one"` and, per indexer, how many addresses it answered and why it did not answer the others. If neither answers, the run still finishes with the Bitcoin reserve `"not re-checked"`. Seen on 12 Nov 2026: mempool.space timed out from one test machine while blockstream.info answered, and once it was back it refused the connector's change address `bc1qp42j7hn3lup7gck6y6eks6x2lmnp800t6gy7sk` with HTTP 400 "Too many unspent transaction outputs (>500)". While that lasts, every run checks that address on blockstream.info only, ends with `status: "one"`, and leaves the committed `reserves.json` (both indexers, 11 Nov 2026) as it is. `reserves --no-bitcoin` skips the Bitcoin lookups and writes `reserves-no-bitcoin.json` (not committed). `GHOSTCOUNT_ESPLORA` (comma-separated base URLs) replaces the indexer list, e.g. with your own Esplora instance.
- The contract's near-sandbox test needs glibc 2.39 or newer (see Try it); on Debian 12 only its 9 unit tests run.
- `npm run proof` (the browser screenshots) needs a Chrome binary (`CHROME_PATH`, or one under `~/.cache/puppeteer/chrome/`) and Chrome's system libraries; on a bare Debian image Chrome does not start without, among others, `libnspr4` and `libdbus-1-3`.
- The post-mortem is an X article, which does not render without JavaScript and may ask for a login. Its fix work is public on GitHub ([near/intents#362](https://github.com/near/intents/pull/362), [#374](https://github.com/near/intents/pull/374)), and THESIS.md quotes the article's words.
- The history scan (`npm run history`) samples one block a day, within 10 minutes of 00:00 UTC, and checks that day's 20 largest liabilities by value. A shortfall that opens and closes between two samples, or one in a token outside that day's top 20, does not show in it; the September incident shows because it lasted three days. Its universe is the 202 token ids the 1Click API listed on 11 Nov 2026 (deprecated ones included), so a token absent from that list is not checked. A token short at a sample is re-probed 30 and 600 blocks later and counts only if still short at both. The free archival endpoint limits it to roughly 50 seconds per uncached day, about 10 hours cold; every answer is cached in `data/cache/` (not committed), so an interrupted run resumes.

## Tests and simulation

- `npm run claims` checks every headline claim, one `PASS` or `FAIL` line each (see [Claims and their checks](#claims-and-their-checks)).
- `npm test` runs `node --test test/*.test.js`: token id parsing, BigInt ratio math, aggregation and the alarm rule, the 1Click and DefiLlama parsers, the bisection on a synthetic chain with ghost deposits and in-flight dips, and a replay of recorded mainnet answers (`test/fixtures/recorded.json`) through the real `snapshot()` code with no network.
- `npm test` also covers `src/flows.js`: the measures, the tested claim's falsifier on synthetic series (held, never back, back exactly at the reference), the context that is reported but not scored, the base rates and the refusals.
- `npm run rebuild:quick` is the one-command simulation: no AI calls, prints the headline.
- `npm run flows` re-reads the tested claim's 104 daily samples from chain, requires every value to match the committed file, and prints the verdict on four measures, each with every token left out in turn.

## Tracks

| Track | The track's Build sentence (rules) | Where this repository does it |
|---|---|---|
| Investment Thesis (`thesis`) | "Build a long-term investment thesis for NEAR and back it with data: onchain analytics, live dashboards and models anyone can re-run. Judged on the evidence, not the conviction." | The thesis, with its evidence for and against and one tested claim (F6), is [THESIS.md](THESIS.md). The dashboard (`npm run demo`) shows the data and runs the check live from the browser. `npm run rebuild`, `npm run flows` and `npm run claims` re-run every number from public chain data. |
| AI Security & Defense (`security`) | "Build spending limits, policy engines, sandboxed wallets, reputation and scam detection. Give AI money without giving it the keys to everything." | Exploit detection: `npm run check -- --block <height>` names each `intents.near` token whose balances the ledger records but the token contract does not hold (Try it, step 4). `is_backed_at_or_after(block)` on `ghostcount.testnet` is a view another contract can call before acting. The attestation key is a function-call key that can only call `attest`. Not in this repository: AI of any kind, spending limits, a policy engine, a sandboxed wallet, TEE attestation. |

## What existed before 1 November 2026

Nothing. Work on this repository started on 11 Nov 2026, and the code, the contract, the data and the thesis were all made between 11 and 14 Nov 2026, inside the hackathon's window. The published repository is one snapshot, so its git history does not show those dates; testnet does: `ghostcount.testnet`'s first attestation ([`GPdntTFF...`](https://testnet.nearblocks.io/txns/GPdntTFFsbpfdKMzC4uUzFQorg7ZEo8JcBYDGzMbwzuR)) was posted on 11 Nov 2026 for mainnet block 224,051,428, and one has followed every 6 hours since 12 Nov. No code of ours from before the hackathon is used. Libraries, templates and tools are listed under Built with.

## Built with

Node.js 22 (built-in `fetch`, `node:test`); no runtime dependencies. `puppeteer-core` (dev only, browser proof). Fonts: Newsreader (Production Type) and IBM Plex Sans / Mono (IBM), SIL Open Font License, self-hosted. Data: NEAR mainnet RPC (FastNEAR and NEAR public endpoints), NEAR Intents 1Click API, DefiLlama coins API. Contract source read: [github.com/near/intents](https://github.com/near/intents) (Verifier, PoA factory). Contract: Rust 1.95, near-sdk 5.30.1, started from the `cargo near new` template, built with cargo-near; its tests use near-sandbox 0.4, near-api 0.8 and cargo-near-build 0.11. Written with an AI coding agent (Claude Code).

## Other projects from this team

Under rule Q-015, this is a separate, independent hackathon entry by the same people: **Jury Swarm** (AI judges that rank hackathon entries and take positions on their forecasts in an internal market). It shares no code with Ghostcount.

## License

MIT, see [LICENSE](LICENSE).