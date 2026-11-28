# Corduro: a memecoin launchpad where the rules can't change

Corduro lets anyone launch a memecoin on NEAR with its own **enforced mechanic**, chosen and configured at launch: holders **burn** tokens for a share of a daily pot, **lock** tokens to earn it, and/or pay a **burn on every transfer**. The factory creates each coin with **no access key**, so after launch nobody (not the creator, not the factory) can change a rule, mint, pause or touch the locked supply.

Built for NEAR HACKATHON 2026, track `memecoins`. Testnet only. Everything in this repository was written during the hackathon.

## The problem

Memecoin "mechanics" are usually a promise. The deployer holds keys, can mint or pause, and holders have no on-chain lever that is actually enforced. Corduro makes the mechanic the token: it is fixed at launch, lives entirely in the contract, and the account that holds it has no key.

## What you can launch

Every coin has a fixed supply (minted once, to the contract: float plus locked pool, **no creator allocation**) and runs rounds. Each round a fixed tranche `T` of the locked pool is at stake.

| Setting | Meaning |
|---|---|
| Ritual **Burn** | `burn(amount)` destroys your own tokens. If at least `N` eligible accounts burned at least `m`, the tranche is shared in proportion to what each burned; otherwise the tranche burns (and so do the participants' tokens) |
| Ritual **Lock** | `lock(amount)` holds your tokens for the round. `claim` returns them in full, win or miss; a hit also pays a share of the tranche in proportion to the stake. A miss burns the tranche but never a stake |
| **Transfer burn** | 0–10% of every transfer burns, on top of either ritual |
| Supply, float, tranche, threshold `N`, minimum `m`, round length, starter claim | creator's choice, validated by the contract |
| Escalation | the `k`-th miss in a row burns a multiple of the tranche, then the counter resets |

An account counts toward the threshold only if it registered (NEP-145) before the round began. The season ends when the locked pool is empty. An idle round is a miss. There is no admin method, no upgrade path and no pause. Full rules of the Burn ritual and the reasoning behind the numbers: [docs/SPEC.md](docs/SPEC.md), [sim/scenarios.md](sim/scenarios.md).

Templates (`deploy/presets.json`), all launched on testnet through the factory `corduro-launchpad.testnet`:

| Coin | Account | Ritual | Rounds | Tranche | `N` | Notes |
|---|---|---|---|---|---|---|
| Proof-of-X `POX` | `pox.corduro-launchpad.testnet` | Burn | 1 day | 10,000,000 | 10 | the flagship |
| Proof-of-X Rapid `POXR` | `pox-rapid.corduro-launchpad.testnet` | Burn | 2 minutes | 100,000 | 3 | a whole season in an afternoon |
| Diamond Hands `DIAM` | `diamond.corduro-launchpad.testnet` | Lock | 1 day | 5,000,000 | 10 | stakes always return |
| Slow Burn `SLOW` | `slow-burn.corduro-launchpad.testnet` | Burn + 2% transfer burn | 1 day | 5,000,000 | 5 | trading shrinks supply |

Tokens have 6 decimals.

## Try it in 3 minutes (no wallet, no install)

Open the page (https://corduro.vercel.app), or run it locally: `npm run build:site && npm run serve`, then open http://localhost:8080.

1. The landing page shows live numbers read from the chain: how many coins the factory has launched, how much has burned, and a live check that the factory has **0 access keys** (the line is amber while the factory still has one).
2. Press **Launch a coin**. A four-step flow: pick a mechanic (for example **Diamond Hands**), name it, tune four choices (round length, pot size, players needed, transfer tax; the rest is under "advanced settings"), then review and press **Launch**. Connect a NEAR testnet wallet (Meteor, which offers Google sign-in, or MyNearWallet), or press **launch with a free test account** to skip the wallet; the test account is made in your browser. One transaction creates `your-address.corduro-launchpad.testnet`, and the page opens it.
3. On the coin page, press **Connect wallet**, or **Use a free test account** for an instant one, then **Register + claim starter**. The log shows the transaction with an explorer link.
4. Wait for a round to start (the countdown says "First round begins in" before that; the 2-minute Rapid coin starts within minutes), then press **Burn** (or **Lock** on a Lock coin). A single account cannot reach `N = 3`: repeat steps 3–4 in two more browser profiles within one round for a hit, or watch a miss.
5. After the round closes press **Settle finished rounds**. The log shows `Win` or `Miss`, and **Claim** pays your share (on a Lock coin: your stake plus the share).
6. `/coins/` lists every coin the factory has launched, with live stats.

The testnet faucet limits accounts per IP address and day. If step 2 says so, wait or use another network.

## Check it yourself

Requirements: Node 20+, Python 3, Rust 1.95+ with the `wasm32-unknown-unknown` target, [`cargo-near`](https://github.com/near/cargo-near) 0.23, Docker (only for reproducible builds). Run `npm install` once.

| Command | What it proves | Time |
|---|---|---|
| `npm test` | 55 engine unit tests: every rule, the Lock ritual, transfer burn, replay of the Python reference model step by step, a randomised check that supply, pool, stakes and balances always reconcile | 30 s |
| `npm run test:sandbox` | 13 tests on a real local NEAR node: the factory launches keyless coins, bad launches revert and refund, a Lock coin returns stakes and pays shares, hit → miss → escalation, exact storage deposit, no admin method, gas of a 30-round backlog | 2 min |
| `npm run check:abi` | the engine exposes no admin method; the only private method is the NEP-141 callback; `new` can be called only by the account itself or its creating factory | seconds |
| `npm run check:model && npm run sim` | the Python reference model is self-consistent and its recorded runs reproduce | seconds |
| `npm run check:live` | on testnet: the factory runs exactly `res/corduro_factory.wasm`, holds exactly `res/proof_of_x.wasm` as its engine, has no access keys; each recorded launch is keyless, runs the engine and has its template's exact rules | seconds |
| `npm run check:web` | the page's templates and factory address match `deploy/presets.json` and `deploy/testnet.json` | seconds |
| `npm run demo` | on real testnet: deploys a Burn token with 40-second rounds and plays a hit, a miss and an escalation with three players, checking every balance | 5 min |

Verify the deployed code against this source (needs Docker; rebuilds in a pinned image):

```
near contract verify deployed-at corduro-launchpad.testnet network-config testnet now
```

The factory contains the engine; a launched coin runs that same engine:

```
near contract call-function as-read-only corduro-launchpad.testnet get_engine_hash json-args {} network-config testnet now
shasum -a 256 res/proof_of_x.wasm
near contract call-function as-read-only corduro-launchpad.testnet get_launches json-args '{"from_index":0,"limit":10}' network-config testnet now
```

### Keys, plainly

```
near account list-keys pox.corduro-launchpad.testnet network-config testnet now
near account list-keys corduro-launchpad.testnet network-config testnet now
```

A launched coin never has a key: the factory creates the account, deploys the engine and calls `new` in one batch with no AddKey action, and there is no later way to add one. The factory's own deployment key is deleted once the checks above pass (`scripts/lock.mjs`); until then the second command shows one key and the landing page says so.

### Read a coin's state directly

```
near contract call-function as-read-only pox.corduro-launchpad.testnet get_config json-args {} network-config testnet now
near contract call-function as-read-only pox.corduro-launchpad.testnet get_status json-args {} network-config testnet now
```

### Keep the logs filled

Settling is lazy: an elapsed round is recorded when anyone calls `finalize`, `burn`, `lock` or `claim`. `npm run keeper` calls `finalize` on every coin of the factory so the round logs are complete; anyone can run it, and it changes no outcome (an idle round is a miss either way).

## Limits, stated plainly

- **Sybil resistance is partial.** Shares are proportional to the amount committed, so splitting across accounts earns nothing extra, and threshold accounts must be registered before the round. But one person can meet the threshold with `N` accounts registered a round earlier, at the cost of `N × m` committed. No account-count threshold can tell that apart from `N` honest people. What limits it: entry stays open until the round closes, so anyone can join the same round and take a proportional share, which competes the easy profit away.
- **Late entries are part of the game.** Totals are public, so the best move is to join near the close if the return is still above 1. The page shows the live return.
- **An idle coin decays.** An empty round is a miss, so the pool burns down. Creators should size the tranche to the community they expect. The launch form shows the season length if nobody shows up.
- **Rules are final, including mistakes.** A coin with bad numbers cannot be fixed; launch another.
- **Settlement is lazy**, at most 30 rounds per call (about 16 Tgas). After a long idle stretch the first caller needs a few `finalize` calls; the page does it automatically.
- **Float distribution** is a capped starter claim, which doubles as the testnet faucet. A mainnet launch would sell the float in a fair auction. Out of scope.
- **One engine, several mechanics.** The Burn and Lock rituals and the transfer burn are modes of a single audited engine. More mechanics would be new engines in the factory, which would need a new factory.
- **Launching costs 3.3 NEAR**, which stays in the coin to pay for its code and storage.
- **Testnet only.** Tokens have no value.

## Repository

| Path | Contents |
|---|---|
| `factory/` | the launchpad contract: creates keyless coins, deploys the engine into them, keeps the registry |
| `contract/` | the token engine (near-sdk 5.30.1): NEP-141/145/148, Burn and Lock rituals, transfer burn, settlement |
| `integration-tests/` | sandbox tests (near-workspaces), engine and factory |
| `sim/` | Python reference model, cross-check vectors, scenario tables |
| `scripts/` | build, factory deploy and launch, lock, keeper, demo, live and web checks |
| `site/` | the Next.js 16 site (TypeScript, React Three Fiber), exported as static files: landing page, `/launch`, `/coins`, `/coin`, `/docs` |
| `deploy/` | launch templates (`presets.json`), recorded testnet deployments, frozen sim parameters |
| `res/` | reproducible-build wasm of the engine and the factory, and the engine ABI |
| `docs/` | [SPEC.md](docs/SPEC.md) (the Burn ritual), [PLAN.md](docs/PLAN.md) |

MIT licensed.
