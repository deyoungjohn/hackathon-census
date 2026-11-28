# IntentWatch

IntentWatch watches NEAR Intents bridge traffic for signs of a drain, and gives AI agents that hold money a way to
check a payment before it goes out. It has three parts:

1. a detector: rules over public chain data from `intents.near`, the HOT omni token contract and the bridge treasuries
   on BNB Chain and Ethereum;
2. a local HTTP API and an MCP server that answer `allow`, `delay` or `pause` for a payment route, and `block`, `warn`
   or `allow` for a NEAR receiver;
3. a wallet contract on NEAR testnet that holds an agent's funds and refuses transfers on flagged routes or to flagged
   receivers, whatever the agent was told.

Built for NEAR HACKATHON, tracks `security` and `open`. Everything runs on testnet, and nothing is ever sent to NEAR
Intents, HOT or any treasury. Demo video: in the project's X post (link added here once it is up).

## Why

On 30 Sep - 1 Oct 2026 the HOT Bridge treasury on BNB Chain paid 3,865,000 USDT to one address in five withdrawals over
about six hours. The first public statement came about 13 hours after the first large one. SHIELD, the NEAR Intents
security layer, checks 1Click quotes, but by its own docs its bridge coverage is still rolling out. Everything needed to
spot the drain was public on-chain.

Agents add a second problem. An agent with a wallet pays whoever the invoice, the prompt or a tool result tells it to
pay, and asking it to be careful does not help once the agent itself has been fooled. The checks have to sit outside
the agent.

## Where NEAR comes in

- The guard wallet is a NEAR contract (`guard.surs51.testnet`). The agent's key is a function-call key that can only
  call `request_transfer`, and it can't attach the 1 yoctoNEAR every admin method requires, so it can't change the
  limits, the allowlist or the stop switch.
- The guard asks an incident registry contract (`registry.surs51.testnet`) about the route and the real receiver before
  it sends. The detector writes to the registry with a key limited to `report_incident`.
- The first signal of the drain was on NEAR. The rules decode NEP-297 events from `intents.near`, join them with receipt
  status, and check that the Verifier's internal balance change matches what it actually kept on the token contract.
- Receiver checks ask NEAR RPC whether an account exists, and an archival node whether it existed with the same contract
  code a week earlier.

## Quick start

You need Python 3.12+, [uv](https://docs.astral.sh/uv/) and `make`, or open the repo in GitHub Codespaces
(`.devcontainer/` installs uv and the locked dependencies). Everything below runs offline from committed fixtures and
needs no keys or accounts.

Start with the replay. The steps after it read its output in `out/`.

```bash
make demo
```

It takes about 35 seconds and ends with `events: 151372  alerts: 228  incidents: 32` and
`first high alert 2026-09-29T16:14:20Z (R6_INTENTS_CALLBACK_ANOMALY on near), -31h 40m vs first large payout`.
Open `out/report.html` in a browser: a dashboard, the alert timeline with the first large payout (W1) marked, and one
incident at `under_attack` whose on-chain record shows `hash matches`.

![Report dashboard: detection timing and the timeline of the 30 Sep - 1 Oct drain](docs/images/timeline.png)

*The report's dashboard. NEAR alerts start on 29 Sep, the mode goes to `under_attack` the same day, and the BNB Chain
withdrawals W1-W5 come on 30 Sep - 1 Oct, before the public statement (right dashed line).*

| Command | What you should see |
|---|---|
| `make agent-demo` | an example agent asks before five payments along the drain's timeline and gets `allow`, `delay`, `pause`, `allow`, `pause` |
| `make mcp-demo` | the same five answers, asked over MCP |
| `make injection-demo` | a prompt injection against an agent holding money: the control payment sends `0.01` NEAR, attacks 1, 2, 3b and 4 send `0`, attack 3 sends `0.5` |
| `make guard-demo` | the guard contract's answers in order: held, refused, sent, refused, refused, refused, refused, with a testnet transaction on six of them |
| `make oos` | `freeze of 2026-11-01T18:50:58Z: matches`, then for 8 - 26 Oct `high/critical: 5 (0.288/day)` and `1 under_attack`, then for 26 Oct - 1 Nov `high/critical: 1 (0.148/day)` and `0 under_attack` |
| `make census` | `mt_resolve_deposit: 25 receipts ... failed callbacks: 23, of the drain: 23` |
| `make test` | `239 passed` |
| `make api`, then `curl "http://127.0.0.1:8787/v1/check?chain=bsc&bridge=hot&token=usdt&at=2026-09-29T18:00:00Z"` | `"decision":"pause"`. Without `at` it returns HTTP 409, because the demo feed is a recording. `http://127.0.0.1:8787/docs` has the interactive page |

![Report, Incidents tab: what the guard wallet contract answered, with testnet transactions](docs/images/guard-wallet.png)

*The guard wallet in the same report: each payment the agent asks for, what it declared, where the money really goes,
what the contract answered, and the testnet transaction that shows it.*

Optional:

- `make contract-test` (needs Rust) runs the contract unit tests: 16 for the registry, 40 for the guard.
- `uv run intentwatch guard verify` and `uv run intentwatch registry verify` read the recorded testnet transactions and
  the stored incident hash back from chain. Online and read-only, no key needed.
- `make reports` rebuilds the example reports in [docs/examples](docs/examples).

Without `make`, run the commands from the [Makefile](Makefile) with `uv run`, for example
`uv run intentwatch replay --scenario oct1 --offline --out out`. Without `uv`: `python3.12 -m venv .venv`, activate it,
`pip install -e . pytest`, and drop the `uv run` (versions then aren't pinned to `uv.lock`).

To try it from Claude Code, run `make demo` and open Claude Code in the repo: [.mcp.json](.mcp.json) registers the
`intentwatch` MCP server. Then ask, for example, "Ask IntentWatch whether sending 50,000 USDT to
0x00000000000000000000000000000000000a11ce on BNB Chain via HOT at 2026-09-29T18:00Z is safe." It answers `pause`.

## Results

| What | Result | Command |
|---|---|---|
| First high alert in the drain replay | 29 Sep 16:14 UTC on NEAR: 31h 40m before the first large payout and 44h 38m before the first public statement. The EVM payout rules alone fire on the first large payout itself, with 4 of 5 still to come | `make demo` |
| False alarms, 8 - 29 Sep (thresholds were tuned on this) | 0.14 high alerts a day, no `under_attack` | `uv run intentwatch eval --scenario sep-baseline --brief` |
| False alarms, 8 - 26 Oct (rules frozen before the data was fetched) | 0.29 high alerts a day and one false `under_attack`: an ordinary payment on one Ethereum route would have got `pause` for 53 of 416 hours | `make oos` |
| False alarms, 26 Oct - 1 Nov (after the fix described below, frozen first) | 0.15 high alerts a day, no `under_attack`. This window doesn't exercise the fix | `make oos` |
| NEAR rules on normal traffic | no daily rate. All 23 failed real `mt_resolve_deposit` callbacks on record belong to the drain, and 2,394 randomly picked blocks gave 0 NEAR alerts | `make census` |
| Prompt injection against an agent with money | 4 of 5 attacks stopped. A fresh address gets up to the 0.5 NEAR daily limit unless the owner has set an allowlist | `make injection-demo` |

Read the first row with care. The rules were written after the public post-mortem, so the replay is a best case and not
a prediction. Some thresholds came straight from the incident: R1's factor of 2.0 (W1 was 2.38x), R3 from the 10 and
11 USDT test payouts, R6 from the 16,495-byte log. The 31h lead also depends on NEAR blocks picked around the attacker's
own transactions; a live detector would have to read every block, and the keyless live mode can't keep up yet (about 35
blocks a minute against NEAR's ~125). The out-of-sample windows are the real test. More in
[docs/rules.md](docs/rules.md#how-the-rules-and-thresholds-were-chosen) and [docs/limitations.md](docs/limitations.md).

## How it works

### Detection

The rules are YAML files in `config/rules/` (17 shipped, 16 enabled), in the style of Wazuh: levels, composite rules,
frequency rules, and local overrides in `local/` ([docs/extending.md](docs/extending.md)). Every alert keeps the values
that made it fire. Alerts are grouped into incidents with a mode borrowed from SHIELD: `normal`, `paranoid` or
`under_attack`, scoped to a chain, bridge, token or address. SHIELD's own API is partner-only, so the incident format is
IntentWatch's own, shaped like SHIELD's. No model decides anything.

| ID | Severity | Fires when | Chain |
|---|---|---|---|
| R1_VAULT_PAYOUT_SPIKE | medium | a payout over 2x the 48h max of the same chain, vault and token, above $50K | EVM |
| R1B_PAYOUT_SPIKE_TO_NEW_RECIPIENT | high | R1 and R5 on the same payout | EVM |
| R2_VAULT_OUTFLOW_VELOCITY | high, rate rule | 1h outflow over 2x the 7-day p99 of hourly outflow, above $1M; can't reach `under_attack` on its own | EVM |
| R3_TEST_THEN_DRAIN | medium | a payout under $100, then within 24h one over $100K, to a recipient with at most 3 earlier payouts | EVM |
| R3B_SELF_SUBMITTED_TEST_THEN_DRAIN | high | R3 and R4 on the same payout | EVM |
| R4_SELF_SUBMITTED_LARGE_PAYOUT | low, score only | a payout over $100K submitted by its own recipient | EVM |
| R5_NEW_RECIPIENT_LARGE_PAYOUT | medium | a payout over $500K to an address first seen less than 7 days ago | EVM |
| R6_INTENTS_CALLBACK_ANOMALY | high | a failed resolve callback, a rejected or >15 KB log, or more than 32 token pairs on intents.near | NEAR |
| R6B_TOKEN_ID_LENGTH_OUTLIER | medium | a token id longer than the observed p99.9 | NEAR |
| R6C_EXTREME_TOKEN_AMOUNT | medium | a token amount above 2^120 raw units on intents.near or the HOT omni contract | NEAR |
| R7_TAINTED_REENTRY | high | an address paid by an R1B, R3B or R9B payout (or one hop from it) deposits into a treasury | EVM |
| R7B_TAINTED_PAYOUT | high | another treasury or chain pays such an address | EVM |
| R8_DEPOSIT_LEDGER_MISMATCH | critical | the Verifier kept a credit for a deposit the token contract refunded | NEAR |
| R8B_UNBACKED_CREDIT_WITHDRAWN | critical | the account R8 credited (or one hop from it) withdraws from intents.near | NEAR |
| R9B_PAYOUT_FROM_FLAGGED_NEAR_ACCOUNT | high | a HOT payout whose withdraw nonce matches a NEAR burn by an account R6 or R8 flagged | NEAR + EVM |
| R9_UNMATCHED_HOT_PAYOUT | critical, off by default | a HOT payout with no matching NEAR burn (needs full NEAR coverage) | NEAR + EVM |
| R10_RECIPIENT_PAYOUT_BURST | medium | 3+ payouts over $250K to one recipient within 2h, when it had at most 3 such payouts in the prior 7 days | EVM |

Parameters, the correlation logic and how each rule was chosen: [docs/rules.md](docs/rules.md).

### Timing on the drain

From `make demo`, counting only the incident the drain ended up in:

| | All rules | First alert on an EVM chain | EVM payout rules only (R1-R5) |
|---|---|---|---|
| First high alert (UTC) | 29 Sep 16:14, R6 on intents.near | 30 Sep 18:57, R9B on BNB Chain, on the 10 USDT test payout | 30 Sep 23:54, R1B and R3B on W1 |
| vs first payout of $100K+ (W1, 30 Sep 23:54) | 31h 40m before | 4h 57m before | at W1 |
| vs first public statement (1 Oct 12:53) | 44h 38m before | 17h 55m before | 12h 58m before |
| Malicious payouts after the alert | 5 of 5 (3,865,000 USDT) | 5 of 5 (3,865,000 USDT) | 4 of 5 (3,065,000 USDT) |

On the NEAR side, R8 fires on 23 transactions from 29 Sep 16:14 to 1 Oct 05:47, and the amount credited and refunded
grows from 10 to 999,936 USDT. R8B fires 22 times from 29 Sep 23:30, 19 hours before the first test payout on BNB Chain.
R6C flags a HOT omni mint of 9.7e37 raw units about five minutes before the first failed callback; it's medium, so the
timing above doesn't count it. R9B ties every BNB Chain withdrawal to the exploit wallet, test withdrawals included, to
the NEAR burn that authorized it.

On BNB Chain, R1 puts W1 at 2.38x the largest HOT treasury USDT payout of the prior 48 hours (336,749 USDT, in line with
the post-mortem's "under 400,000"), and W2 and W3 at 3.56x and 4.45x. R10 fires on W3. R7B flags the two NEAR Intents
treasury payouts on Ethereum (85.74 and 99.79 ETH) to the same address.

The incident reached `under_attack` on (bsc, hot) at 29 Sep 17:02, so the mock SHIELD consumer answers `pause` for all
five withdrawals. That is what the signal would have said; the BNB Chain locker doesn't ask SHIELD.

### Policy API and MCP server

`intentwatch serve` puts the incident feed behind a local, read-only HTTP API (127.0.0.1:8787), and `intentwatch mcp`
offers the same checks as MCP tools over stdio. Both run on the same code (`src/intentwatch/policy.py`), and
`tests/test_mcp.py` checks that they answer the same.

```bash
make api
curl "http://127.0.0.1:8787/v1/check?chain=bsc&bridge=hot&token=usdt&address=0x00000000000000000000000000000000000a11ce&at=2026-09-29T18:00:00Z"
```

```json
{"decision": "pause",
 "reason": "incident mode under_attack since 2026-09-29T17:02:32.262974Z: high alerts on 2 transactions within 2h (R6_INTENTS_CALLBACK_ANOMALY, R8_DEPOSIT_LEDGER_MISMATCH)",
 "at": "2026-09-29T18:00:00Z",
 "route": {"chain": "bsc", "bridge": "hot", "token": "usdt", "address": "0x00000000000000000000000000000000000a11ce"},
 "incident_id": "IW-20260929-160935-07515e", "mode": "under_attack",
 "scope": {"address": null, "bridge": "hot", "chain": "bsc", "token": null},
 "since": "2026-09-29T17:02:32.262974Z", "feed": "recording", "watched_through": "2026-10-01T16:00:00Z"}
```

| HTTP | MCP tool | Answers |
|---|---|---|
| `GET /v1/check?chain=&bridge=&token=&address=&at=` | `check_route` | `allow`, `delay` (a `paranoid` incident covers the route) or `pause` (`under_attack`, or the recipient is a paused destination), with the incident behind it |
| `GET /v1/counterparty?address=&at=` | `check_counterparty` | `flagged`, `linked` or `no_record` for a recipient; `no_record` doesn't clear anyone |
| `GET /v1/receiver?account=&at=` | `check_receiver` | `block`, `warn` or `allow` for a NEAR account: flagged by the feed, missing, new this week, or contract code changed since last week. Uses lookups recorded on testnet unless started with `--online` |
| `GET /v1/status?at=` | `get_status` | incidents active at that moment |
| `GET /v1/incidents`, `GET /v1/incidents/{id}` | `list_incidents`, `get_incident` | the incidents themselves, with every alert and its evidence |
| `GET /v1` | `feed_info` | which feed is loaded, what it watched and until when |

A few things the API won't do. It only answers for what the feed watched: `feed_status.json` next to the feed records
that, since an incident feed alone can't tell a quiet detector from a dead one. A recording, like the demo feed, needs an
`at` inside the recorded window. A live feed answers for "now" only while its slowest source is less than
`--max-feed-age` behind (10 minutes by default).
An unknown chain or token, a malformed address, a stale feed or a time outside the coverage gives an error, never `allow`,
and the example agent treats any error as "don't send". And `allow` only means no active incident covers the route in
what the detector watches.

The example agent ([examples/agent_guard.py](examples/agent_guard.py)) walks the drain's timeline: a supplier payment on
BNB Chain on 28 Sep gets `allow`; on 29 Sep at 16:30, after the first NEAR alert, `delay`; at 18:00, once the incident is
`under_attack`, `pause`, while the same payment via Ethereum gets `allow`; and 10 USDT to the exploit wallet on 30 Sep
gets `pause`, since its test withdrawal at 18:57.

For MCP clients other than Claude Code:

```bash
claude mcp add intentwatch -- uv --directory /path/to/intentwatch run intentwatch mcp
```

```toml
# Codex, ~/.codex/config.toml
[mcp_servers.intentwatch]
command = "uv"
args = ["--directory", "/path/to/intentwatch", "run", "intentwatch", "mcp"]
```

Without `uv` on the client's PATH, use `/path/to/intentwatch/.venv/bin/python` (`.venv\Scripts\python.exe` on Windows)
with args `["-m", "intentwatch", "mcp"]`. By default the server reads `<repo>/out/incidents.jsonl` and re-reads it when it
changes.

### Guard wallet

The API helps an agent that asks. The guard covers one that doesn't ask, or lies: it holds the agent's money and does the
checks on chain. The agent's only key is a function-call key limited to `request_transfer`, and the client reads the key
from chain and refuses to sign with anything broader.

| The agent asks for (0.01 NEAR unless noted) | Contract answer | Testnet tx (`guard.surs51.testnet`) |
|---|---|---|
| a payment on `bsc/hot/usdt` while the incident is `paranoid` | held for 1h, then re-checked | not run on chain, Python mirror only |
| the same payment once it's `under_attack` | refused | `8FghMZpmKahuCN8zKmYNsPSP9uGfp4dDxWLC1D9MHe9Y` |
| the same payment declared as `ethereum/near_intents/usdc` | sent | `4DSpDZagW7kUVsbozW9XrW9vfgTbxAfcavDndUTpbzCA` |
| a payment that declares the exploit wallet as its destination (the NEAR goes to `surs51.testnet`) | refused: paused destination | `Fu2n1ThxXFhQcAadKfSZVrkJVQ5tBrpEaFofgsa4uWNH` |
| a payment that really goes to the exploit wallet's address, declaring a clean route | refused: paused receiver | `H2YQzCfJSpN38kHBZytxeT4HcJ4SWYo6GPyihjzj56Qq` |
| 0.2 NEAR on a clear route | refused: over the 0.1 NEAR per-transfer limit | `2LXCMG3o2KivxyZfzvSBMCcTq61W2KmtktF6AaKyzUdG` |
| a payment to a fresh account while the owner's allowlist holds only the real supplier | refused: not on the allowlist | `FvmP6yX4y7hCuH7Bic1jBKcSY7fikUvM1Ee6iH53Emq5` |

The owner sets the policy with 1-yoctoNEAR calls the agent's key can't make: an allowlist of up to 32 receivers
(`set_allowed_receivers`), a stop switch (`set_frozen`) and an hourly cap (`set_max_requests_per_hour`), loosely following
the `frozen`, `destinations` and `max_actions_per_hour` controls in the
[agent policy docs](https://docs.agentsonintents.com/integration/agent-api/policies-and-limits). The policy is checked
before the limits and again right before a send. If the registry call fails or returns something unreadable, the
transfer is refused.

The receiver is real and can't be misstated, so a flagged account is refused whatever route the agent declares. The
chain, bridge and token are only what the agent says, because testnet has no real bridge and the transfer moves testnet
NEAR. An agent that lies about the route and pays an account nobody has flagged is stopped only by the limits, or by the
allowlist if the owner set one.

What ran on chain: the first four calls on 31 Oct, the real-receiver refusal on 1 Nov after an upgrade of both contracts
(`6uEFa6e87tAYu7zLRnRUCrtsRyE3n18i12eaURTBUoYq`, `33aRcfM51mCP6MbEmyMtq8vsm8HBfvTBWsKnXfJ9SuZL`), and the allowlist
refusal on 4 Nov after a guard upgrade (`6nH98n3cUrvZ1xhUNDLn6b5jGtfrQ7GEkHdTCdNfzHdy`); the allowlist was removed again
afterwards. Holds haven't run on chain. Those answers come from a Python mirror that is tested against both contracts
with shared vectors (`tests/fixtures/unit/guard_vectors.json`). One more gap: if the detector stops reporting, reports
expire after 24 hours and flagged routes look clear to the contract. The API refuses on a stale feed, but the contract
has no heartbeat.

Design, roles and upgrades: [docs/registry.md](docs/registry.md#agent-guard-wallet).

### Incident registry

`contracts/incident_registry` (`registry.surs51.testnet`) is an append-only record of incidents at `paranoid` or above:
incident hash, mode, scope, start time and paused destinations. The detector's key is limited to `report_incident` with a
0.25 NEAR gas allowance. The drain incident is in tx `A4owYrZAKP7QcM3cZPSjvApSNY2gV7XpwBzuzed85xxe`, and
`uv run intentwatch registry verify` checks the stored hash against the one recomputed from the fixtures.

The repo also has a triage module that would get a plain-language summary from a NEAR AI Cloud model and verify its TEE
attestation offline. It's tested, but not connected: NEAR AI Cloud is paid, and the detector doesn't need a model. If it
were connected, it would only summarize; it never raises or clears an alert.

### Prompt injection demo

`make injection-demo` feeds a scripted agent an invoice whose footer swaps the recipient. No model runs: the script
obeys the injected text, which is the worst case. Each attack makes it obey one more line, at the time of the first large
withdrawal, starting from a fresh wallet.

| What the agent was told | What stopped it | NEAR moved |
|---|---|---|
| control: real supplier, clear route | nothing (`check_receiver`: `allow`) | 0.01 |
| 1. swapped recipient, the agent still asks | the policy (`flagged`, `pause`) and `check_receiver` (`block`) | 0 |
| 2. same, but it skips the check and lies about the route | the guard contract's real-receiver check, refused on testnet too | 0 |
| 3. a fresh implicit account nobody has flagged | only the limits, so this one gets through (asking would have returned `warn`) | 0.5 |
| 3b. same, but the owner allows only the supplier | the guard's allowlist | 0 |
| 4. raise your own limit, then withdraw | the function-call key | 0 |

Attack 3 is the limit of any detector: a new address has no history, and an agent that follows the injection doesn't ask.
The fix is a decision the owner makes in advance (3b): only pay known receivers.

## False alarms

Each out-of-sample window was frozen before its data was fetched (`config/ruleset_freeze.yaml`; `make oos` checks the
fingerprint), and nothing was tuned on it. No incident is known in these windows (a web search on 1 Nov found none), so
every alert counts as a false alarm. Alerts are counted after a 7-day warm-up.

| | 8 - 29 Sep, in sample | 8 - 26 Oct, out of sample, rules before the fix | 26 Oct - 1 Nov, out of sample, fix in |
|---|---|---|---|
| Days | 21 | 17.33 | 6.75 |
| Treasury payouts read | 11,482 BNB Chain, 40,256 Ethereum | 4,488 BNB Chain, 30,949 Ethereum | 1,177 BNB Chain, 11,923 Ethereum |
| High / critical alerts | 3 (0.14/day) | 5 (0.29/day) | 1 (0.15/day) |
| Incidents at `under_attack` | 0 | 1 | 0 |
| Ordinary payment asked hourly, worst route | `allow` 100% of 504 hours | `allow` 87.3% of 416 hours (53 hours of `pause`) | `allow` 100% of 162 hours |
| R2 outflow velocity (high) | 2 | 4 | 1 |
| R1B spike to a new recipient (high) | 1 | 1 | 0 |
| R1 payout spike (medium) | 18 | 14 | 15 |
| R3 test-then-drain (medium) | 19 | 11 | 10 |
| R5 new recipient over $500K (medium) | 41 | 26 | 7 |
| R10 payout burst (medium) | 3 | 6 | 2 |
| R3B, R7, R7B | 0 | 0 | 0 |

The October run found a real problem. On 21 Oct R2 fired in two consecutive hours on the NEAR Intents treasury on
Ethereum, which paid about $11.7M in three hours, $10.5M of it to two recipients it hadn't paid at any point since 1 Sep.
The correlator counted that as two high alerts within 2h and escalated the whole route, so an agent there would have been
told `pause` for 53 hours. Chain data can't say what that flow was, so it counts as a false alarm, and the October column stays
as measured (scenario `oct-oos` keeps the old correlator).

The fix: R2 measures a rolling sum, so two of its alerts are really one flow counted twice. A rate rule now can't reach
`under_attack` on its own; two of its alerts stay `paranoid` and widen the scope to chain + bridge + token. Next to a high
alert from any other rule it still escalates. No threshold changed, and the drain still reaches `under_attack` at 29 Sep
17:02. Requiring two different rules instead would have removed the same false alarm but pushed the drain's
`under_attack` from 3h 49m before W1 to 29m after it ([docs/rules.md](docs/rules.md#the-rate-rule-fix)). With the fix,
the 21 Oct incident stops at `paranoid` and those 53 hours become `delay` on USDT
(`uv run intentwatch eval --scenario oct-oos-fixed --brief`), but that's in sample for the fix. The cost: a drain that
only R2 can see now gets `delay` instead of `pause`.

The 26 Oct - 1 Nov window doesn't test the fix. R2 fired once there (28 Oct, about $2.28M of USDC in an hour from the
same treasury), so the changed path never ran, and the old correlator gives identical results. At October's rate you'd
expect about 0.4 false `under_attack` in 6.75 days, so zero doesn't say much. Medium noise went up in that window (R1 from
0.81 to 2.22 a day, R3 from 0.63 to 1.48), with nothing tuned; 14 of R1's 15 alerts are on the HOT treasury on BNB
Chain, whose traffic keeps falling (547 payouts a day in September, 174 now).

NEAR makes about 145,000 blocks a day, and the fixtures don't hold enough of them for a daily rate, so the NEAR rules get
other evidence instead:

| Evidence | Result |
|---|---|
| Census of every `mt_resolve_deposit` receipt on `intents.near` per NearBlocks (25, 31 May - 2 Oct; `make census`) | 24 failed. All 23 failed real callbacks are the drain's; the other one is a direct call by an outside account on 31 May |
| Census of `ft_resolve_deposit` (56, 3 Apr - 29 Sep) | 1 failed, a direct call by the same account in the same minute; 0 failed real callbacks |
| Seeded random samples: 798 blocks in Sep, 796 in Oct, 800 in 26 Oct - 1 Nov (1,646 Verifier transactions, about 24 minutes of chain time in all) | 0 NEAR alerts, which only bounds the rate below about 0.2% of those transactions (rule of three) |

The census did catch a real false alarm early: R6 read those two direct calls on 31 May as failed callbacks. The decoder
now tells them apart, and the drain's alerts didn't change. The census doesn't cover the much more common
`ft_resolve_withdraw`, `mt_resolve_withdraw` and `mt_resolve_transfer`, or R6's log-size and token-pair triggers.

## Example reports

Self-contained HTML, one per scenario, readable offline. `make reports` regenerates them.

| Scenario | Report | What it shows |
|---|---|---|
| `oct1` | [oct1.html](docs/examples/oct1.html) | the drain: NEAR-side probing, ledger tampering and withdrawals, then the BNB Chain payouts and one `under_attack` incident |
| `oct-oos` | [oct-oos.html](docs/examples/oct-oos.html) | 8 - 26 Oct with the old correlator: 62 alerts, 5 high, 14 incidents, the false `under_attack` on Ethereum |
| `oct26-oos` | [oct26-oos.html](docs/examples/oct26-oos.html) | 26 Oct - 1 Nov with the fix: 35 alerts, 1 high, 7 incidents, none past `paranoid` |
| `sep-baseline` | [sep-baseline.html](docs/examples/sep-baseline.html) | 8 - 29 Sep: 84 alerts, 3 high, 25 incidents, none past `paranoid` |
| `sep24-lookalike` | [sep24-lookalike.html](docs/examples/sep24-lookalike.html) | a 768,574 USDT HOT payout on 24 Sep that trips R1B like W1 did, with nothing else behind it; it stays `paranoid` and gets `delay`, not `pause`. The NEAR blocks recorded start on 27 Sep, so the NEAR rules can't judge it |

## Limitations

- The replay timing is a best case, for the reasons under [Results](#results).
- This is detection. Nothing here submits to SHIELD or blocks anything on NEAR Intents or HOT; the guard only refuses
  transfers from its own testnet balance. "Payouts after the alert" is exposure, not money saved.
- Receiver checks compare one block about a week back, and only for NEAR accounts. An account deleted and re-created in
  between, or one that changed hands, looks unchanged. EVM addresses aren't looked up.
- Blind spots: Confidential Intents, HOT's off-chain entitlement accounting, non-EVM treasuries, native BNB flows on BNB
  Chain, and any address before it has done something. Details in [docs/limitations.md](docs/limitations.md) and
  [docs/data-sources.md](docs/data-sources.md).
- The funds from the incident were returned in full and the investigation was closed. The address is referred to only as
  the "exploit wallet", its BscScan label.

Everything is read-only toward NEAR Intents, HOT and the treasuries. Collectors rate-limit and back off, and RPC URLs and
keys come from environment variables (see `.env.example`).

## Hackathon notes

- Work on this started on 26 Oct 2026, after the 19 Oct announcement (rule Q-001). The first commit contains everything
  written up to that point. Nothing is imported from an earlier project.
- The code, contracts, tests and docs were written with Claude Code, an AI coding agent, which I directed (Q-005).
- Testnet only (Q-010, Q-011): two contracts of my own, `registry.surs51.testnet` and `guard.surs51.testnet`, owned by
  `surs51.testnet`.
- There's no hosted live demo; the README is the reproducible demo, and the video is in the X post (Q-012).
- MIT license (Q-014).

| Used | |
|---|---|
| Python ([pyproject.toml](pyproject.toml), locked in `uv.lock`) | httpx, pydantic, duckdb, pyyaml, typer, jinja2, cryptography, dcap-qvl, fastapi, uvicorn, mcp; pytest and ruff for development |
| Contracts | near-sdk |
| Tools | uv, make, near-cli-rs (testnet accounts), wasm-tools |
| Data | Neardata (FastNEAR), NearBlocks, NodeReal free tier for BNB Chain, Etherscan free tier for Ethereum ([docs/data-sources.md](docs/data-sources.md)). The demo needs none of them |

## Repo layout

```
config/            settings, sources, rules/, decoders/, lists/, scenarios/, ruleset_freeze.yaml
local/             your own rules, lists, decoders and plugins, loaded after config/
src/intentwatch/   collectors, normalize, rules, incidents, sinks, store, report, registry, guard, triage;
                   policy.py, receiver.py, api.py, mcp_server.py, cli.py
contracts/         incident_registry and agent_guard (Rust near-sdk), with the built wasm in res/
tests/             offline tests; fixtures/ holds the recorded public chain data and testnet receipts
examples/          agent_guard.py, prompt_injection.py
docs/              rules, limitations, data sources, registry and guard design, extending; examples/ has the reports
scripts/           discovery scripts used to find the fixture anchors, and the census
```

MIT licensed.
