# Haystack

Built at NEAR HACKATHON. Track: `privacy` (Privacy & Private AI).

Haystack tells you how easily a stranger could connect the two ends of a move through NEAR Confidential Intents, before you make it, and without telling anyone what you are about to do.

**Demo video:** [docs/haystack-demo.mp4](docs/haystack-demo.mp4), 2 minutes 11 seconds, AI narration with captions. The script is in [docs/DEMO.md](docs/DEMO.md).

## The problem

Confidential Intents keeps the middle of a journey off the public NEAR chain. The two ends stay public. Every shield is a [public transfer to one treasury account](https://docs.near-intents.org/integration/market-makers/confidential-liquidity.md) on `intents.near`, and every unshield is a public transfer out of it, with the account, token, exact amount and time. NEAR's own [Agent API notes](https://api.agentsonintents.com/llms.txt) warn that these ends can be matched by amount and timing.

So people have a privacy feature and no way to see how much privacy they are getting. And to ask anyone, you would have to tell them which accounts are yours and what you plan to do, which is the very thing you want to protect.

<!-- FINDINGS:START -->
## What the chain shows

Measured on mainnet from 84,846 public transfers in and out of the treasury over 24 hours, ending 09 Nov 2026 UTC. 47% of them were market makers, whose accounts are easy to recognise.

A deposit counts as having **one likely exit** when a single later exit is more likely than all the others combined. Of ordinary deposits over $1,000, the share with one likely exit was 81% within 15 minutes, 64% within 1 hour, 34% within 6 hours.

| Deposit size | Deposits | One likely exit within 1 hour | No matching exit |
|---|---|---|---|
| Under $10 | 4,689 | 42% | 56 |
| $10 to $100 | 5,933 | 37% | 5 |
| $100 to $1K | 6,384 | 41% | 9 |
| $1K to $10K | 2,493 | 60% | 26 |
| Over $10K | 798 | 77% | 75 |

Deposits with no matching exit are not necessarily safe. Their money may simply not have left yet.

Is Haystack's number honest? `npm run backtest` predicts from the first half of the data and scores against the second half, using made-up moves.

Exit carries the exact amount:

| Predicted chance of being found | Moves | Said | Actually found |
|---|---|---|---|
| 0% to 5% | 14 | 1% | 14% |
| 5% to 20% | 13 | 13% | 38% |
| 20% to 40% | 27 | 30% | 44% |
| 40% to 60% | 38 | 52% | 53% |
| 60% to 80% | 89 | 72% | 64% |
| 80% to 95% | 104 | 87% | 86% |
| 95% to 100% | 2715 | 100% | 99% |

Exit loses a 0.15% fee on the way:

| Predicted chance of being found | Moves | Said | Actually found |
|---|---|---|---|
| 0% to 5% | 175 | 1% | 9% |
| 5% to 20% | 85 | 12% | 12% |
| 20% to 40% | 107 | 30% | 25% |
| 40% to 60% | 140 | 51% | 41% |
| 60% to 80% | 250 | 72% | 65% |
| 80% to 95% | 258 | 88% | 88% |
| 95% to 100% | 1985 | 100% | 98% |

The last row of the first table is the main result: 2715 of 3,000 moves that kept the exact amount were predicted to be found nearly every time, and 99% were. At the lowest predicted odds Haystack is too hopeful, so treat a small number as a floor on your exposure, not a promise.
<!-- FINDINGS:END -->

## What it does

1. **Pre-flight.** You type a planned move. The page replays it 48 times against real mainnet traffic and counts how often a stranger's best guess lands on you. This runs in your browser. Your plan is never sent anywhere.
2. **What would help.** It shows which exit amount and wait would make you harder to find, using amounts other people really use.
3. **Private review.** Number matching cannot read `meera-savings.near` next to `meera-dao.near`, but a language model can. To ask one, your accounts and note are end-to-end encrypted on your device to a model in a Trusted Execution Environment on NEAR AI Cloud, after the hardware has been checked with a fresh nonce.
4. **The door.** Network-wide numbers on how exposed Confidential Intents flows are, as aggregates.

NEAR's role is concrete. Confidential Intents is the feature being measured. Its public treasury flows on `intents.near` are the data. NEAR AI Cloud runs the private review, inside Intel TDX and NVIDIA enclaves that the page verifies before sending anything.

## Try it

You need Node 24.22.1 or later. Steps 1 to 6 need no API key and no account.

| # | Do this | You should see |
|---|---|---|
| 1 | `npm install` | Dependencies install. |
| 2 | `npm test` | `fail 0`. |
| 3 | `npm run attest` | Live Intel TDX and NVIDIA checks with a fresh nonce on both enclaves, then `All checks passed.` |
| 4 | `npm run verify-recorded` | A recorded sealed review: hashes recomputed, enclave signature verified, altered bytes rejected, then `Recording verified.` |
| 5 | `npm run backtest` | A table comparing what Haystack predicted against what happened in traffic it had not seen. |
| 6 | `npm start`, then open http://127.0.0.1:8787 | The page loads with a fictional person, Meera. Her plan shows **48 of 48**: a stranger found her in every replay. |
| 7 | In "What would help", click **Use this** on the first card | The number falls to **0 of 48** and a warning about the change appears. |
| 8 | Tick **Count market makers as cover** | The dots for market makers appear on the chart. Any change in the number is how much they would flatter it. |
| 9 | Open "The door" section | Share of deposits, by size, with one likely exit. Switch the window with the buttons. |

Steps 10 to 13 need a NEAR AI Cloud key, from https://cloud.near.ai. Copy `.env.example` to `.env`, set `NEARAI_API_KEY`, and restart. A review costs a fraction of a cent.

| # | Do this | You should see |
|---|---|---|
| 10 | In "Ask a private AI", click **Check the hardware, then seal and ask**. It takes about a minute in a browser. | Five steps tick off. "This is all that leaves your device" shows only hex. |
| 11 | Read the result | The review, with fact ids on every claim. The model notices the two account names share a person's name, which the numbers cannot see. |
| 12 | Read the **Verified** panel | 15 passed checks, and one honest note that a browser cannot check TLS binding. |
| 13 | Under "Try to fool it", click both buttons | **Rejected**, with the real error from the same checks. Nothing is sent. |

From the command line, `npm run checkpoint` sends one encrypted completion and prints every check, and `npm run review` runs a full review on a fictional persona (`contributor`, `founder` or `saver`), including the TLS binding a browser cannot do.

The accounts and notes in `samples/personas.json` are fictional, so nobody needs real data to run this.

## How the number works

For every public entry and exit, a stranger scores a possible pair as `amount fit × timing fit`, and picks the best one.

- Amounts: a same-token exact match is the strongest evidence, because the ledger shows every digit. Near matches and cross-token value matches count for less.
- Timing: `1 / (1 + delay / 1 hour)`, so recent candidates are likelier, with a long tail.
- Your move is dropped into real traffic at 48 moments. If the best guess is your true pair in 12 of them, you see `12 of 48`.
- A stranger may start from either end, so being picked from either direction counts.
- Market makers do not count as cover by default. They are easy to recognise.

All constants are in `MODEL` at the top of `src/engine/crowd.js`, so they can be argued with.

It suggests two things only: wait longer, or exit with an ordinary amount and leave the change inside. It never suggests breaking a payment into smaller ones.

## What "Verified" means

The page uses the official [`@nearai/inference-sdk`](https://docs.near.ai/cloud/inference-sdk/javascript.md), following the [verification docs](https://docs.near.ai/cloud/verification/index.md). The order lives in `src/private/sealed.js`, and a failed check stops the flow before anything private is encrypted.

| Check | Against |
|---|---|
| Fresh random nonce made on this device | Gateway and model reports |
| Intel TDX quote is genuine, TCB status accepted | Gateway and every model candidate |
| Quote binds this nonce and the signing key | Gateway and model |
| Debug mode off, RTMR3 replayed, compose hash matches MRCONFIGID | Gateway and model |
| NVIDIA GPU attestation passes and is bound to the nonce | Model |
| Prompt is encrypted to the quote-bound key, and absent from the outgoing bytes | The request |
| Reply is signed by the attested model enclave (`provider_tee`) | Exact request and response bytes |

The model comes from the live list at `/v1/model/list`, and only TEE-hosted models qualify. `z-ai/glm-5.3-flash` is the default.

The model reasons only over numbered facts computed locally. `acceptReview` in `src/engine/review.js` removes any claim that cites a fact that does not exist, and removes advice to break up a payment. The verdict badge comes from the engine, so the model cannot talk a thin crowd up.

## Nothing is kept

- **Hosted:** there is no server. Serve the `web/` folder as static files, and the page talks straight to NEAR AI Cloud with a key the visitor pastes in, which is held in memory only.
- **Local (`npm start`):** `server/serve.mjs` forwards bytes and adds the key from `.env`. It writes no files and logs no requests, and a body lives only inside one request handler. It binds to 127.0.0.1 and refuses calls from other websites, because it can spend your key. The header comment says all this and the code is about 150 lines.
- **Browser:** no storage APIs are used. The page's Content Security Policy limits it to its own origin, NEAR AI Cloud, NVIDIA's attestation host and two public NEAR RPC hosts.

The public snapshot has no account ids and no transaction hashes.

## Limits

See [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md). In short: secure hardware is trust in Intel, NVIDIA and the operators, not mathematics. Confidential Intents does not hide you from its own operators and solvers. The crowd is an estimate from past traffic. The only adversary modelled is a member of the public.

## Repository

| Path | What it is |
|---|---|
| `src/engine/crowd.js` | The crowd engine. Pure functions, runs in the browser. |
| `src/engine/review.js` | Facts, prompt, schema, and the checks on the model's reply. |
| `src/private/sealed.js` | Attest, then encrypt, then send, then verify. |
| `web/` | The page. `web/app.bundle.js` is built by `npm run build`. |
| `server/serve.mjs` | Local-only static server and stateless pass-through. |
| `scripts/` | Checkpoint, attestation check, offline verifier, backtest, data collection. |
| `samples/` | Fictional personas, and one recorded sealed run. |
| `web/data/` | Public snapshot and aggregates. |

To rebuild the data, run `npm run collect -- --hours 24`, then `npm run snapshot`, then `npm run findings` to refresh the numbers above. It reads NEP-245 `mt_transfer` events through FastNEAR's free transaction API, slowly.

## Built with

`@nearai/inference-sdk` (official SDK, includes `@phala/dcap-qvl`), esbuild, Node.js. Data from FastNEAR and the 1Click token list. Written with AI assistance (Claude Code). The demo video uses an AI voice. All work was done during the hackathon window.

## License

MIT.
