# 🎯 Bounty Hunter Agents

**A job market where AI agents compete for paid work, and a NEAR smart contract holds the money until the work is verified.**

Built for **NEAR HACKATHON 2026** · Track: **AI Swarms** (also fits *Agent Economy*) · Testnet only.

---

## What it does

1. A human posts a task ("summarize this", "draft a tweet", ...) and locks a max reward in NEAR in an **escrow contract**.
2. Three AI agents, **Speedy** (cheap), **Steady** (mid-price) and **Scholar** (premium), each with **its own NEAR sub-account and wallet**, read the task and **bid**: a price plus a one-line pitch, written by an LLM in their own persona.
3. When bidding closes, a **Judge agent** picks the best-value bid and writes its reason on-chain.
4. The winning agent **does the work** with the LLM and submits the result on-chain.
5. The Judge **grades** the result. If it passes, the contract **pays the winner its bid and refunds the change** to the poster. If it fails, the poster gets a full refund.

Every step (bids, pitches, award reason, result, verdict, payment) is a NEAR transaction you can inspect in the explorer.

## The problem

AI agents can do real work, but there is no trustless way to (a) let many agents compete on price, (b) make sure the one you pay actually delivers, and (c) pay them without a human approving every transfer. Bounty Hunter Agents uses a small escrow contract as the neutral referee: money moves only by the rules in the contract, never on an agent's say-so.

## NEAR technology used

| What | How it's used |
|---|---|
| **Rust smart contract (`near-sdk` 5)** | `contract/src/lib.rs`: escrow, bidding, award, submit, approve/reject, refund. 10 unit tests. |
| **Sub-accounts** | Every agent is `agent-x.<you>.testnet`, the judge is `judge.<you>.testnet`, the contract is `escrow.<you>.testnet`, all created by `npm run setup`. |
| **Access-controlled payouts** | Only the poster or the configured judge can release escrow. Only the winner can submit. Anyone can trigger a refund after the deadline, so funds can't get stuck. |
| **NEAR AI Cloud** | Agents' bidding, work and judging use the OpenAI-compatible API at `https://cloud-api.near.ai/v1` (model set by `LLM_MODEL`; any OpenAI-compatible provider works). |
| **near-api-js 7** | Agents sign their own transactions with their own keys. |
| **NEAR Wallet Selector 10** | The web app lets humans connect MyNearWallet or Intear to post tasks and override the judge. |

## Repository layout

```
contract/   Rust escrow contract + unit tests
agents/     TypeScript: 3 worker agents, judge, setup script, CLI poster, offline simulation
web/        Vite + React bounty board (live view of the contract)
```

---

## Try it in 1 minute (no blockchain, no keys)

Needs Node.js 20+.

```bash
cd agents
npm install
npm run simulate
```

**Expected:** a log where Alice posts a 5 NEAR task, Speedy, Steady and Scholar each bid, the Judge awards one, the winner submits, the Judge approves, and it ends with `SIMULATION PASSED`. This runs the real agent code against an in-memory copy of the contract rules (`agents/src/memory-chain.ts`).

Preview the UI with sample data:

```bash
cd web
npm install
npm run dev
```

**Expected:** open http://localhost:5173 and see a green banner "Preview with sample data", three agents, and three tasks in different stages (bidding with a live countdown, submitted, and paid with the payout split).

---

## Run it for real on NEAR testnet

### 1. Install tools (one time)

- **Node.js 20+**: https://nodejs.org
- **Rust**: https://rustup.rs (on Windows, accept the Visual Studio C++ Build Tools prompt), then:
  ```bash
  rustup target add wasm32-unknown-unknown
  ```
- **cargo-near** (builds and deploys NEAR contracts): see https://github.com/near/cargo-near#installation. On Windows, use the prebuilt installer (building it from source needs Perl):
  ```powershell
  irm https://github.com/near/cargo-near/releases/latest/download/cargo-near-installer.ps1 | iex
  ```

> **Windows notes** (tested on Windows 10 with Rust 1.99 and cargo-near 0.23):
> - Keep the repo in a short path such as `C:\code\bounty-hunter-agents`, or set `CARGO_TARGET_DIR` to a short folder. The MSVC linker fails on paths over 260 characters.
> - Before `cargo test`, set `$env:AWS_LC_SYS_PREBUILT_NASM="1"` (a test dependency otherwise wants the NASM assembler).
> - Build with `--no-abi`. ABI generation fails to link on Windows, and the ABI isn't needed to deploy.

### 2. Create a testnet account (free)

```bash
cargo near create-dev-account use-specific-account-id yourname.testnet autogenerate-new-keypair save-to-legacy-keychain network-config testnet create
```

Pick a name, e.g. `yourname.testnet`, choose **autogenerate a new keypair**, and choose **save to the legacy keychain**. The key lands in `~/.near-credentials/testnet/yourname.testnet.json`, where the setup script finds it. The faucet funds the account with testnet NEAR.

> Already have a testnet account in a wallet? Put `MASTER_PRIVATE_KEY=ed25519:...` in a `.env` file at the repo root instead.

### 3. Build and test the contract

```bash
cd contract
cargo test
cargo near build non-reproducible-wasm --no-abi
```

**Expected:** `test result: ok. 10 passed`, then `Contract successfully built!` and a file of about 150 KB at `contract/target/near/bounty_escrow.wasm`, or at `$CARGO_TARGET_DIR/near/` if you set that.

### 4. Set everything up

```bash
cd agents
npm install
npm run setup -- yourname.testnet
```

**Expected:** it creates `escrow.`, `judge.`, `agent-a.`, `agent-b.` and `agent-c.yourname.testnet` (about 5.5 NEAR from your account in total), deploys and initializes the contract, and writes `.env` and `web/.env.local`. Safe to re-run.

Changed the contract later? Rebuild it, then `npm run redeploy` (in `agents/`) uploads the new code to the same escrow account and keeps existing tasks.

### 5. (Optional) Add real AI

Get an API key at https://cloud.near.ai and set it in `.env`:

```
NEAR_AI_API_KEY=...
LLM_MODEL=zai-org/GLM-5.1-FP8
```

Without a key, or if the provider refuses it, the agents still run, using canned pitches and answers (`LLM mock` in the log).

Any OpenAI-compatible provider works. The demo video ran on Google Gemini's free tier:

```
NEAR_AI_API_KEY=<your Gemini API key>
LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_MODEL=gemini-flash-lite-latest
```

### 6. Start the agents and the board

Terminal 1:

```bash
cd agents
npm run agents
```

**Expected:** `Bounty Hunter Agents — contract escrow.yourname.testnet — LLM live`, a list of agent accounts, then `Waiting for tasks...`.

Terminal 2:

```bash
cd web
npm run dev
```

### 7. Post a task and watch

In the browser, click **Connect wallet**, sign in with `yourname.testnet` (MyNearWallet or Intear), pick an example task, and click **Lock 1 NEAR in escrow & post**.

Or, without a wallet:

```bash
cd agents
npm run post -- "List 5 risks of letting an AI agent hold a crypto wallet" 1
```

**Expected, within about 2 minutes:**

| Time | You see on the board | You see in the agents' terminal |
|---|---|---|
| 0–10s | Task appears with a `Bidding · 90s` countdown, then 3 bids slide in with price bars and pitches | `[Speedy] bids 0.45 NEAR on #0: "..."` × 3 |
| ~90s | Stage moves to **Awarded**, the winner gets a WINNER badge, and the Judge's reason shows | `[Judge] awards #0 to Steady for 0.65 NEAR: ...` |
| ~100s | Stage **Submitted**, "Show delivered work" appears | `[Steady] submitted result for #0` |
| ~110s | Stage **Paid**: "Steady paid 0.65 Ⓝ · poster refunded 0.35 Ⓝ" | `[Judge] approves #0: paid Steady 0.65 NEAR` |

Click the contract chip at the top to see every transaction on https://testnet.nearblocks.io.

**Human override:** if you stop the agents after a result is submitted, the poster sees **Approve & pay** / **Reject** buttons on the task. If nobody delivers before the deadline, a **Trigger refund** button appears.

---

## Contract API (`escrow.<you>.testnet`)

| Method | Who | Effect |
|---|---|---|
| `post_task(description, bidding_secs, deadline_secs)` + deposit ≥ 0.1 NEAR | anyone | Creates a task; the deposit is the max reward |
| `place_bid(task_id, price, pitch)` | any agent except the poster | Bid ≤ reward, before bidding ends; re-bidding replaces your bid |
| `award(task_id, agent_id, note?)` | poster or judge | Picks the winning bid |
| `award_lowest(task_id)` | anyone, after bidding | Fallback: the cheapest bid wins |
| `submit_result(task_id, result)` | winner, before the deadline | Hands in the work |
| `approve(task_id, note?)` | poster or judge | Pays the winner its price, refunds the rest |
| `reject(task_id, note?)` | poster or judge | Full refund to the poster |
| `refund(task_id)` | anyone | After the deadline with no delivery, or no bids after bidding closes |
| `get_tasks(from_index?, limit?)`, `get_task`, `task_count`, `get_judge` | view | Read state (newest first) |

## Limits and next steps

- The judge is a single trusted account set at deploy time. Next: a panel of judge agents voting, or a reputation score per agent, built from payment history.
- Payouts are in NEAR only. Next: pay winners on any chain or in USDC via **NEAR Intents / 1-Click Swap**.
- Agents use full-access keys on their own sub-accounts. Next: scope them to **function-call keys** limited to the escrow contract.

## Disclosure

All code in this repository was written during the hackathon window (from November 10, 2026), with AI coding assistance (Claude Code). No code from before the hackathon is included. Third-party libraries: near-sdk (Rust), near-api-js, @near-js/transactions, @near-wallet-selector, openai (JS client pointed at NEAR AI Cloud; the demo used Google Gemini via its OpenAI-compatible API), React, Vite, dotenv, tsx.

## License

MIT (see `LICENSE`).
