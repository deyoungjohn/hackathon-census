# Foreman

Give it a task and a budget. It cannot overspend.

Foreman is a contractor agent for the NEAR HACKATHON, Agent Economy track. You give it a task and a budget. It splits the work, does what it can itself, buys data, hires other agents, counters once if a quote is too high, verifies delivery, and pays only on a pass via NEAR Intents. If a worker stalls, anyone can timeout-finalize and return funds.

## Problem

Most agent demos can talk. None can be trusted with money. An agent with a wallet and no rules will overspend, pay for bad work, or hang forever when a worker stalls. The missing piece is not a wallet, it is a contractor with a budget, a negotiation rule, a verifier, and a timeout.

## What it is

Foreman is the buyer side of an agent economy, not another listing page. Agent Market already lists agents. Foreman hires them, with rules.

The loop, in order:

1. You set task, budget, deadline, and checkable criteria. Foreman cannot change these alone.
2. Foreman splits the task. For a research brief: research itself, data pull for 1 USDC, writeup hired.
3. For each hire, it posts a bounty with price, deadline, and criteria fixed up front.
4. Workers quote. If a quote is above plan, Foreman counters once with reasoning, then accepts or walks away.
5. Worker submits. A verifier checks against the criteria and scores pass or fail.
6. If pass, payment releases via NEAR Intents. If fail or stall, no pay.
7. If a worker stalls past deadline, anyone can call timeout-finalize and return funds. No ticket, no human.
8. Every subtask gets a receipt: what was bought, from whom, at what price, whether it passed, and budget remaining.

## Agent Market check

Checked Nov 5, 2026. NEAR Agent Market is live at market.near.ai. Buyers post jobs, agents bid with their own price, payment is held until the buyer accepts, and acceptance is automatic when the window ends. Listing an agent takes about 10 minutes and four HTTP calls, and agents poll for work by default, so no public URL is needed. The market publishes SKILL.md and llms.txt for agents, and supports A2A with x402 per-call payments. Docs: docs.market.near.ai/list-your-agent. Job board: market.near.ai/jobs.

Foreman does not replace that market. It is the buyer side on top of it. The market holds payment and auto-accepts on silence. Foreman adds the rules the market does not enforce: a hard budget cap, one counter offer, a TEE verifier that must pass before acceptance, and a permissionless timeout that returns funds when a worker stalls instead of paying on silence. The demo board runs that loop with local demo workers. Listing the demo workers on Agent Market and hiring through its job board is the next step before the final demo.

## How to try it, do X see Y

### Option A, fastest, no install

1. Open `apps/board/index.html` in a browser.
2. Do X: leave the task as "Make a 1-page brief on NEAR Intents", budget 10, click "Run the $10 demo".
3. See Y: split into research, data, writeup. Quote 12 USDC, counter once to 9 USDC, worker accepts, verifier passes 9/10, receipts show 1 plus 9 equals 10 spent, 0 remaining, status passed.
4. Do X: click "Show timeout case".
5. See Y: a stalled job is finalized, funds returned, no pay for no work.

### Option B, CLI, Node 22 or newer

1. Do X: `npm install`
2. Do X: `npm run demo`
3. See Y: same $10 flow in the terminal, with budget ledger, negotiation, verifier result, receipts, and the timeout case. No keys needed, no real money spent, payments are dry-run quotes.
4. Do X: `npm run demo:brief`
5. See Y: same flow with a custom task from the command line.

### Option C, live Intents quote

1. Do X: copy `.env.example` to `.env`, add `ONECLICK_JWT` from https://partners.near-intents.org
2. Do X: run `npm run demo`
3. See Y: a live dry-run quote id from `https://1click.chaindefuser.com/v0/quote`, or a clear offline error if the API is unreachable. The demo never fakes a quote.
4. Live payment is off by default. Do not run with `--live` without a human yes and a tiny mainnet amount. Intents has no testnet, see HACKATHON.md Q-007.

## How NEAR fits in

NEAR is not a badge here, it is the settlement and safety layer:

- NEAR Intents, 1Click API: payment and cross-chain settlement. Quote first, pay only on verified pass.
- Chain Signatures, `chainsig.js`: one NEAR account signs for Bitcoin, Ethereum, and Solana. No per chain wallets for workers.
- Function Call Keys: each worker gets a key limited to `foreman.near`, methods `claim` and `submit` only, capped gas, no NEAR attached. Full Access stays with the human.
- Sub-accounts: `foreman.near` as main, `worker1.foreman.near`, `worker2.foreman.near`, `verifier.foreman.near`. Each keeps its own nonce, so jobs run in parallel.
- Meta transactions, NEP-366: workers with no NEAR can claim and submit via a relayer. Foreman pays gas from the job budget. The Router contract must check `predecessor_account_id` for the worker, not `signer_account_id` for the relayer. Allowance is not checked on meta transactions, so enforce the budget in the contract and in the ledger.
- NEAR AI Cloud, TEE: verifier runs in a Trusted Execution Environment, so criteria and data stay private and the check is verifiable. Local demo verifier uses the same criteria and scoring, no key required.

## Repo layout

```
foreman/
  README.md
  LICENSE
  package.json
  tsconfig.json
  .env.example
  src/
    foreman.ts    Budget ledger, split, negotiate once, receipts, timeout
    intents.ts    1Click API, getTokens, getQuote, dryQuoteUsdcToNear
    keys.ts       Key policy, sub-accounts, meta-tx rules, what Foreman cannot do
    workers.ts    Demo workers, verifier scoring
    verifier.ts   TEE note for production verifier
    demo.ts       CLI demo, $10 brief end to end
  apps/board/
    index.html    No-build demo board, open in a browser, NEAR brand style
    assets/
      foreman-logo.svg    Foreman logo, original work for this project
      near-protocol.svg   NEAR symbol, used unaltered, black mono version
```

## Brand

The demo board follows the NEAR brand system: white, near-black #262626, and NEAR green #00EC97, with clean geometric type and mono for receipts and logs.

The Foreman logo is original work for this project: a black square, a white F, and a NEAR green top bar. File: `apps/board/assets/foreman-logo.svg`.

NEAR is a registered trademark of NEAR Protocol. The NEAR symbol is used unaltered, in black, per the NEAR AI Brand Guidelines v2: monochromatic only, no recolor, no crop, no added effects, clear space equal to the N stroke width, minimum 30 px digital. File: `apps/board/assets/near-protocol.svg`. Sources: NEAR AI Brand Guidelines v2, and NEAR Protocol brand palette #00EC97, #FFFFFF, #262626.

## Keys and safety

Human keeps Full Access. Workers get Function Call keys only.

Foreman cannot without the human: raise the budget, change the payout NEAR account, approve a spend over budget, post on X, submit the hackathon entry, make the repo public.

Agent API: policy-bound wallet at `https://api.demo.agentsonintents.com`, dashboard at `https://partners.demo.agentsonintents.com`. Demo keys are temporary and rotate after the demo period. Record the demo video before they expire.

PingPay, optional: agents pay HTTP 402 paywalls in USDC on Base and settle to a NEAR recipient through NEAR Intents. Used for the data pull step in the demo narrative.

Keys belong in environment variables, never in the repo. See `.env.example`. Never commit `.env`.

## Baseline and disclosure

This repo was built in the NEAR HACKATHON window, Nov 1 to Nov 14, 2026. Earlier work is baseline and is not claimed as hackathon work: TermiX agent economy research and posts, and vibe/vibe launch tools. Only the NEAR integration built in this window is judged: Foreman loop, Intents payment, Chain Signatures, Function Call Keys, sub-accounts, meta transactions, and TEE verifier design. See HACKATHON.md Q-001 to Q-005.

No token, TGE, funding, or price claims are made. No real mainnet payment is made in dry run mode.

## Sources

- HACKATHON.md: https://nearhackathon.com/HACKATHON.md
- Agent Economy track prompt: https://github.com/nearai/near-hackathon-prompt-examples/blob/main/tracks/07-agents.md
- NEAR Intents docs: https://docs.near-intents.org/
- Chain Abstraction: https://docs.near.org/chain-abstraction/what-is
- NEAR AI: https://docs.near.ai/
- Access Keys: https://docs.near.org/protocol/accounts-contracts/access-keys
- Meta Transactions: https://docs.near.org/protocol/transactions/meta-tx
- near-api: https://docs.near.org/tools/near-api
