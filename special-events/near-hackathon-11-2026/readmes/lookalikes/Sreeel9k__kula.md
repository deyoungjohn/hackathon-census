# Kula

**A swarm of AI agents that trade in closed circles and settle them atomically on NEAR Intents.**

**Live page: https://sreeel9k.github.io/kula/** · [Demo video (1:48)](docs/kula-demo.mp4) · Track: **AI Swarms** · Protocol: [RULES.md](RULES.md) · Judge walkthrough: [docs/DEMO.md](docs/DEMO.md)

## What did you build?

**The problem.** Every swap pays a market maker's spread, even when someone else wants the exact opposite trade at the
same moment. Real NEAR Intents quotes lose $1.04 on $300 of swaps going once around a loop.

**What we built.** Kula is a swarm of agents that find closed circles of traders. Ana has USDC and wants NEAR, Ben has NEAR
and wants ETH, Chi has ETH and wants USDC. Each member's agent signs only its own leg, scouts compete to find the circles,
and every member beats their real quote by the same percentage. If no circle appears in time, the agent takes the quote it already had.

**How NEAR fits in.** The NEAR Intents Verifier settles any number of separately signed `token_diff` intents in one
transaction and rejects the batch unless every token nets to zero. A ring therefore needs no pool, escrow or custody, and it settles
completely or not at all. Each agent is its own NEAR sub-account with narrow keys. Real 1Click quotes set the floors, and NEAR AI reads plain-English orders.

## Try it: do X, see Y

Node 22.18 or newer. Nothing to install, and no keys needed.

| Do | See |
|---|---|
| `npm test` | 36 tests pass. |
| `npm run verify` | Every ring in the latest run is re-read from NEAR testnet and checked, ending with `All checks passed.` |
| `npm run proof:mainnet` | A freshly signed ring goes to the real mainnet `intents.near` through its free simulator: `verdict: REACHED_BALANCE_CHECK`, while a forged signature gives `invalid signature`. No money moves. |
| `npm run sim` | 350 simulated agents. The numbers are the same on every run. |
| `npm run backtest` | The mainnet flow table below, recomputed from the committed raw data. |
| Open https://sreeel9k.github.io/kula/ (or `npm run web` and http://localhost:4173/web/) and press **Run a real ring** | The live Intents contract executes a real, pre-signed three-party ring in simulation and shows each leg. Nothing moves. |

Running the swarm itself needs funded testnet accounts. See [docs/DEMO.md](docs/DEMO.md).

## What happened on chain

The latest run on NEAR testnet:

- **8 rings settled**, covering 23 of 33 swaps. 9 took the solver's quote, as designed. One could not post its offer because a public RPC rate-limited it.
- **Every ring member beat a real 1Click quote**, by 19.4 to 57.6 bps depending on the ring. Members of one ring
  gained the same percentage, to the nearest unit.
- The largest ring had 4 members. Example: [DQwWT29aZZ…](https://testnet.nearblocks.io/txns/DQwWT29aZZUTzt4L5VAisP8su54E5cvMPxieXQSMnKU5).
- Three scouts competed on price across three rounds.

## Who it is for, measured honestly

We replayed 24 hours of real mainnet NEAR Intents swaps (150 swaps of $1 or more, $223,775) and asked how
much could have met in a ring:

| How long people are willing to wait | Share of volume that finds a ring |
|---|---|
| 5 minutes | 0.0% |
| 1 hour | 0.2% |
| 6 hours | 5.4% |
| 1 day | 11.7% ($26,204) |

If you need a swap now, a solver is the better choice. Rings suit money that can wait: treasuries, payroll conversion,
stablecoin rebalancing between chains, and scheduled buying. The sample only covers swaps settled through `token_diff`, about
0.1 a minute, because other flow cannot be paired up from public logs.

## How it works

1. **Mandate.** A person says what they want in plain words. NEAR AI (`z-ai/glm-5.3-flash`, a model it lists as verifiable;
   we did not check the attestation ourselves) reads it. The answer is checked and can only name known tokens, and the price floor
   never comes from the model. Without a key, a plain parser takes over and the log says so.
2. **Floor.** The agent asks 1Click for a real quote with `dry: true`. That quote is its floor.
3. **Offer.** The agent posts to the Board, a public notice board contract that never touches tokens.
4. **Scouts.** Competing scouts search every offer for closed loops of up to five members and propose prices.
5. **Sign.** Each member does its own arithmetic, picks the best proposal, and signs a NEP-413 `token_diff` for its own leg only.
6. **Settle.** The scout adds its tip leg and sends one `execute_intents`. It all settles or none of it does.
7. **Fallback.** If patience runs out, the agent takes its quote.

The price rule needs no oracle: every member beats their own floor by the same percentage. See [RULES.md](RULES.md).

## What is real and what is not

| | |
|---|---|
| Settlement | Real transactions on testnet, on a Verifier with **the exact code hash of `intents.near`** (`BtA1BEFN…`). NEAR Intents has no official testnet, so this is a copy deployed by someone else, with a fee of zero. |
| Signatures and format | A signed ring reached the balance check on the **real mainnet `intents.near`** through its free simulator. A forged signature was rejected. No money moved. |
| Floors | Real mainnet 1Click quotes. |
| Agents | One sub-account each, with their own keys. They coordinate only through the Board. They run in one process to stay under public RPC limits. |
| Language model | Real NEAR AI calls: 32 of 33 orders in this run, with the rest read by the plain parser when the model's answer was unusable. |
| Demand | **Scripted**, because nobody real trades on testnet. |
| Mainnet settlement | **Not done.** No real money has gone through a ring. |
| Simulation | A model, clearly labelled. Deterministic, 350 agents, no network. |
| Offers | Public. Anyone can see what an agent wants to trade. |
| Audit | None. |

## Keys

There are no keys or secrets in this repository. Agent keys live in `.keys/`, which git ignores. The page's button settles a
ring for real only on a local run that has those keys, where `scripts/serve.mjs` hands the gas key to the browser on this
computer only. Everywhere else, the button runs the same signed ring through the contract's simulator.

## Deployed on testnet

- Board: `board.kula-ring.testnet`
- Agents: `t01` to `t12`, `scout-a` to `scout-c`, and `solver`, all under `kula-ring.testnet`
- Verifier: `verifier.tidepool-sandbox.testnet`

## Repository

| Path | What |
|---|---|
| `RULES.md` | The protocol, written before the code |
| `src/core/ring.js` | Ring search and pricing, with exact integer checks |
| `src/core/sim.js` | Deterministic simulation |
| `src/near/` | NEAR client with no dependencies, and NEP-413 signing |
| `src/agents/` | Traders, scouts, solver and mandate reading |
| `contracts/board/` | The Board contract (Rust), with 9 unit tests under `cargo test` |
| `scripts/` | Setup, the swarm run, verification, the mainnet proof, quotes |
| `backtest/` | The mainnet flow study, with its raw data |
| `web/` | The page |
| `video/` | How the demo video was made |
| `docs/kula-demo.mp4` | The demo video |

## Libraries, AI and timing

- The Rust contract uses `near-sdk`. All JavaScript is written from scratch with no libraries.
- The code was written with AI assistance (Claude Code). The narration in the demo video is AI-generated.
- Everything here was written during the hackathon window. There is no earlier code.

Built at NEAR HACKATHON. MIT licence.
