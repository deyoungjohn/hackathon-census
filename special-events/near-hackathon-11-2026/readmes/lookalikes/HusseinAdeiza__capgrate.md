# Capgrate

**An on-chain spending policy for AI agents — the agent can only spend what the policy allows, and the policy does not live in the agent.**

Built for NEAR HACKATHON. Tracks: `security`, `agents`, `business`.

---

## The problem, in one paragraph

Giving an autonomous agent a wallet today means giving it a private key. That key is
unbounded: prompt-inject the agent, swap its model, corrupt its context, or steal the key, and
the wallet is gone. The alternative — a human approving every payment — isn't autonomy.

The middle ground is missing. An agent should act freely **inside** a budget and be unable to
exceed it **even if it is compromised**. That requires the limit to live somewhere the agent
cannot reach.

## What Capgrate does

Capgrate is a NEAR contract that holds a spending policy and answers one question, before any
key is used:

> *May this agent make this payment right now?*

The agent asks. The contract answers. **If the answer is no, the agent does not pay** — and the
refusal is recorded on chain, permanently, with a machine-readable reason.

```
agent                    enforcer (on chain)              money
  │                            │                            │
  ├── check_spend(3 NEAR) ────►│                            │
  │                            ├─ the rule lives HERE       │
  │◄──── { allowed: true } ────┤                            │
  ├───────────────────────────────────────────────────────► pay
  │                            │
  ├── check_spend(9 NEAR) ────►│
  │◄── { allowed: false,       │
  │      reason: PER_TX_LIMIT }│  ← logged on chain
  │        (agent does NOT pay)
```

### Why the policy is not in the agent

Every protective mechanism that lives inside the agent fails when the agent fails. Capgrate
survives the failure modes that actually occur:

| Failure | What happens with Capgrate |
|---|---|
| The agent is prompt-injected | Cannot exceed the policy — the limit isn't in its context |
| It runs the wrong model / a bad update | Cannot exceed the policy |
| It hallucinates a payment | Refused, and the attempt is logged |
| Its key is stolen | The attacker inherits the *limits*, not the wallet |
| It tries again after a refusal | Refused again — a refusal is a rule, not rate-limiting |

The last row matters. An agent that owns its own limits can trivially round an amount down,
retry, or pick another route. Capgrate's agent cannot, because it is not the thing enforcing
anything.

---

## Try it

### 1. No setup — see the logic offline

Requires only Python 3.

```bash
python3 agent/agent.py --dry-run --plan plans/demo.json --policy policy.example.json
```

**Do X:** run the command.
**See Y:** 10 attempts printed, 5 allowed / 5 refused, and a line reading `checks ALL PASSED`.
Exit code is 0 only if every step matched its declared expectation.

### 2. Against the live contract on NEAR testnet

Requires the [`near` CLI](https://github.com/near/near-cli-rs) (`cargo install near-cli-rs --locked`)
and a funded testnet account.

```bash
./deploy_testnet.sh capgrate-builder.testnet demo
```

**Do X:** run the command (the contract is already deployed — `demo` mode skips redeploying).
**See Y:** the same 10 steps, but each decision is a real transaction. Every `allowed:false`
carries a `reason` code, and the audit trail is readable afterwards:

```bash
near contract call-function as-read-only capgrate-builder.testnet get_decisions \
     json-args '{"from":0,"limit":100}' network-config testnet now
```

### 3. Run the test suites

```bash
cd core     && cargo test                              # 21 tests — the decision function
cd contract && cargo test --features near-sdk/unit-testing   # 21 tests — the contract + demo steps
```

---

## The policy

A policy is JSON. An example is in [`policy.example.json`](policy.example.json); the full
schema is [`policy.schema.json`](policy.schema.json).

```json
{
  "limits": {
    "max_per_tx": "5000000000000000000000000",
    "window": { "seconds": 86400, "max_total": "20000000000000000000000000" }
  },
  "allow": { "counterparties": ["vendor.near", "supplier.near"], "methods": null }
}
```

Amounts are **decimal strings of yoctoNEAR**, never numbers. A JSON number cannot hold a u128
without losing precision, and a rounding error in a spending decision is a bug with money.

| Field | Meaning |
|---|---|
| `max_per_tx` | Largest single payment |
| `window.seconds` / `window.max_total` | A **rolling** budget — old spend ages out |
| `max_per_counterparty` | Optional lifetime cap per recipient |
| `allow.counterparties` | Exact-match allowlist. No wildcards, ever |
| `allow.methods` | `null` = transfers only; a list = those methods, and transfers |
| `expires_at` | Unix seconds after which everything is refused |

### Refusal codes

Every decision carries a stable, machine-readable reason.

| Code | Meaning |
|---|---|
| `ALLOWED` | Permitted |
| `PER_TX_LIMIT` | Above `max_per_tx` |
| `WINDOW_LIMIT` | Would exceed the rolling budget |
| `COUNTERPARTY_NOT_ALLOWED` | Recipient not on the allowlist |
| `METHOD_NOT_ALLOWED` | Method not permitted |
| `COUNTERPARTY_LIMIT` | Would exceed the per-recipient cap |
| `EXPIRED` | Past `expires_at` |
| `REVOKED` | The principal revoked the policy |
| `ZERO_AMOUNT` | A zero-value spend |
| `MALFORMED_COUNTERPARTY` | Account string failed validation |
| `UNKNOWN_POLICY_VERSION` | A schema this build does not implement |

---

## Adoption thesis

Written before submission, because a build that works can still be a product that nobody would
adopt. (A sibling project failed shortlisting for exactly this reason: the party in pain
couldn't act, and the party who could act had no incentive to.)

- **Actor who must act:** the developer or company deploying an agent with money-moving authority.
- **Their gain:** real agent autonomy without unbounded key risk. Today the choice is a full key
  (drain risk) or human approval (not autonomous). Capgrate is the missing middle.
- **Their loss / friction:** deploy a contract and scope the agent's key. No incumbent is being
  displaced and no provider is being asked to change — that is deliberate, because a product
  requiring an unwilling third party to act is dead on arrival.
- **Who feels the pain today:** the deploying developer. Prompt injection, key theft, and runaway
  spend all land on them.
- **Same actor?** **Yes.** This is the safest configuration: the party who benefits, the party who
  bears the risk, and the party who can act are one and the same. They already deploy contracts
  to obtain guarantees, so the adoption path is familiar rather than novel.
- **Why they would adopt:** nothing has to change for anyone else. The cost is one contract
  deployment against an unbounded-loss risk.

## Design decisions, and why

**Fail closed.** An unrecognised policy version is refused, never interpreted with old rules.
An empty allowlist permits nobody. Unknown input is a refusal, not an allowance.

**Refusals are first-class.** `refused_count()` exists because *"how many times did my agent
try something it wasn't allowed to do"* is the number a human actually wants. A refusal is the
most interesting event in the log.

**Validation at install, not at spend.** A policy that cannot be evaluated is not installable.
By the time a spend arrives, the agent is already running and refusing is too late.

**`set_policy` is permissionless only while unset**, then principal-only. Otherwise a stranger
could install a permissive policy before the principal arrives.

**`revoke` is permanent** for that policy instance. A kill switch that can be un-killed is not a
kill switch. (The principal can start a *fresh* policy with `reset` — a deliberate act,
different from an agent un-revoking itself, and gated identically.)

**Integer arithmetic only.** The rolling-window sum **saturates**, so an overflow cannot wrap
into an allowance. `overflow-checks = true` in release.

**Exact-match allowlists.** No prefixes, no suffixes, no wildcards. Loose matching is how
allowlists get bypassed.

**The decision function is pure.** No storage, no clock, no chain — the same code runs in the
unit tests and on chain, so the tested behaviour *is* the deployed behaviour.

---

## Layout

```
core/                 the decision function — pure Rust, no chain dependencies
  src/lib.rs          evaluate() and the refusal types
  tests/policy.rs     21 tests
contract/             the on-chain enforcer
  src/lib.rs          policy storage, check_spend, revoke, reset, views
  tests/contract.rs   21 tests, including all demo steps
agent/
  agent.py            the agent loop + CLI (dry-run and live)
plans/demo.json       the scripted demo, with machine-checked expectations
policy.example.json   a usable policy
policy.schema.json    the policy schema
deploy_testnet.sh     testnet deploy + live demo (refuses non-.testnet accounts)
```

---

## Deployed on testnet

| | |
|---|---|
| Account | `capgrate-builder.testnet` |
| Wasm SHA-256 | `8e56b7500bd3905fdacf3efb7d6e857afba1d9e11d67d55ce26c3c75aa4e4703` |
| Explorer | https://testnet.nearblocks.io/address/capgrate-builder.testnet |

`cargo near build` prints the SHA-256; `near account view-account-summary` prints the hash the
network holds. **They must match** — that is how you know the deployed bytecode is the tested
bytecode.

---

## Honest limitations

These are real, and stated rather than buried.

1. **The enforcer decides; the agent executes.** The contract never moves funds. An agent that
   ignores a refusal and signs a transfer from a key it still holds is not stopped by
   *this* contract. Capgrate's guarantee is that the **policy is out of the agent's reach**;
   binding execution to it needs the key to live behind the enforcer (a function-call key
   scoped to the contract, or a relayer), which is the next step and is not built here.
2. **The agent's key is a full-access key in the demo**, so the demo proves the decision path,
   not key isolation. See (1).
3. **`reset` clears the audit log.** It is principal-only and exists for demo repeatability.
   For production the log should be append-only with an archive, not clearable.
4. **Time is the block timestamp.** A validator's clock drift shifts the rolling window by
   seconds. Acceptable here; a production policy might use an oracle.
5. **Not audited.** This is hackathon code, written in two weeks.
6. **`is_valid_account` is defence in depth, not the primary guard.** `near_sdk::AccountId`
   already rejects malformed accounts at parse time, so a malformed counterparty cannot reach
   `set_policy` through the typed interface. The validator matters for the off-chain path and
   for future non-`AccountId` wires.

## What we would build next

- **Scoped function-call keys**, so the agent's key can *only* call the enforcer — closing the
  gap in limitation (1) at the protocol level rather than by convention.
- **An append-only audit log** that `reset` cannot erase.
- **NEAR Intents / Chain Signatures**, so a policy governs a cross-chain payment and not only a
  local call.
- **Per-method policies** — different limits for `pay_invoice` and `withdraw`.

## Licence

MIT.
