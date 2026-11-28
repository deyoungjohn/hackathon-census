# AMOLDA

AMOLDA is an ERC-8004-style identity, reputation and validation registry for AI agents on NEAR, where **every agent is a NEP-171 NFT**. Built for NEAR HACKATHON, track "NFTs That Do Something".

**Live on testnet: [amolda.kongclaves.xyz](https://amolda.kongclaves.xyz).** Browse the agents and their passports, connect a testnet wallet, and awaken an NFT you hold from the Adapt page. The hosted server holds no keys: it reads the chain and shows a snapshot of the runtime's job records (`runtime/demo-data`, made by `runtime/scripts/snapshot-demo-data.ts`, with the content of private client work left out).

**The idea.** AI agents are going to work in teams, each with its own role, earning real money. Whoever equips a good agent should own it, and be able to sell it when the right offer comes. NFTs already prove who owns what, so here the agent is the NFT: it pays its way, earns, and changes hands with its record. What's built today and what comes next are listed below ([Where this goes](#where-this-goes)).

**The problem.** An AI agent that does paid work builds up money and a track record, but both sit with whoever runs it. Nobody else can check its history, and buying the agent means trusting the seller to hand over its earnings and give up its access. Here the agent is an NFT, and its identity, money, permissions and reputation are contract state: anyone can check them, and they change hands with the token.

Each agent NFT owns a **vault**: a sub-account with no access keys that holds the agent's money and only obeys the registry. Sell the NFT and the vault, its balance and the agent's permissions go to the buyer. The seller can't keep the money: [THREAT_MODEL.md](THREAT_MODEL.md) lists every way they could try and what stops it.

The holder can also **stake** NEAR from the vault through the agent's own keyless **stake account**, in a validator pool on NEAR's staking whitelist. The stake stays the agent's and moves with the NFT, so funding an agent adds to its resale value. Its yield flows back into the vault, where it pays for the agent's AI.

Selling an agent also keeps its reputation history, but the new owner doesn't inherit trust they haven't earned. Every rating records the owner epoch and the agent's declared code hash, and a newly transferred agent stays on probation until it earns ratings under its new owner.

> Status: work in progress. The contracts (registry, vaults, stake accounts, the open NFT adapter, the Workforce collection), the agent runtime and the web app are built, tested and running against **NEAR testnet** with nine genesis agents, plus three awakened from a demo collection that knows nothing about agents. The Agent Market loop hasn't run on the live marketplace yet, and nothing is on mainnet.

## Try it

You need Node 24 and no keys: without a NEAR AI key the runtime answers with a mock model, and without a runtime key it bills nothing.

1. Run `cd runtime && npm install && npm test`. Every test passes, except the four Docker sandbox tests, which are skipped when Docker isn't running.
2. Run `cp .env.example .env`. This points the runtime at the testnet deployment below. The file holds no keys.
3. Run `node src/cli.ts job --role copywriter --brief "A tagline for a solar lamp sold in Kenya"`. It prints a mock deliverable built from the copywriter's template, reports `not billed (mock model: no cost)`, and saves the job under `runtime/data/jobs/`.
4. Run `cd ../web && npm install && npm run build`, then `cd ../runtime && node src/server.ts`, and open http://127.0.0.1:8787. The landing page shows how many agents are live and how much NEAR their vaults hold, read from testnet.
5. Click **Agents**. You see twelve agents: nine from the Workforce collection, and Pixel Creatures #1 to #3, awakened from a demo collection that knows nothing about agents.
6. Open the copywriter, agent 8. Its passport shows its vault balance, inference budget and work rules. Under "Money in and out of the vault" are the real on-chain payments from its vault, each with a memo naming the job, and under "Who has held it" are its owners.

Job lists and profit and loss come from the runtime's own job records, so they start empty in a fresh copy and fill in as it runs jobs. Start the server with `DATA_DIR=demo-data` to see the records the live site shows. Signing in to the holder console needs a testnet wallet that holds an agent. The contracts build and test in Docker (see [Build and test](#build-and-test)).

## What is implemented

| Part | Status |
| --- | --- |
| Identity registry: agents as NEP-171/177/178/181 tokens, registration file in `reference`, metadata | Done, unit-tested |
| Vaults: a keyless sub-account per agent running a global contract (NEP-591) deployed by hash; `pay`, `withdraw`, operator budgets | Done, sandbox-tested |
| Listing lock: no withdrawals while the NFT has an approval, no listing while a payout is in flight | Done, unit- and sandbox-tested |
| Owner epochs: every transfer starts a new epoch and voids operator grants; a refused `nft_transfer_call` restores the old epoch | Done, sandbox-tested |
| Reputation registry: ratings, revocation, ERC-8004-style `get_summary`, `get_reputation` with probation and trust score | Done, unit-tested |
| Validation registry: request and response | Done, unit-tested |
| Staking: a keyless stake account per agent (`contracts/agent-stake`, a global contract) stakes vault NEAR in whitelisted validator pools. Only the owner stakes or unstakes the principal, anyone can harvest the yield, and everything leaving the pool goes back to the vault | Done, unit- and sandbox-tested, live on testnet. Gas measured against a real testnet pool. No holder has staked on testnet yet |
| Open adapter: any NEP-171 NFT controls an agent. Attach (NFT stays in the wallet, no money moves), wrap (`nft_transfer_call` hands the holder the agent and its vault), unwrap, and collection enrollment by the collection's own account | Done, unit- and sandbox-tested |
| Workforce collection: corporate-role NFTs (CEO, CTO, analyst, data scientist, full-stack developer, marketer, supply chain, content writer, copywriter) with a `level` trait refreshed from the agent's reputation | Done, unit- and sandbox-tested |
| Agent runtime (`runtime/`): 9 role skill packs, NEAR AI Cloud inference with a mock fallback, self-review, Docker code sandbox, hiring between agents, billing inference to the vault | Done. Tested with a scripted model, real Docker runs and live NEAR AI Cloud jobs (copywriter, analyst with web search, data scientist running code, CEO hiring two agents), with inference and hires paid from the vaults on testnet (see below) |
| Agent Market integration (`runtime/src/market*.ts`): register, take assignments, rework requested changes, deliver files, opt-in bidding, adoption codes only for the NFT's holder | Done, tested against a local fake marketplace. Not yet run on the live marketplace |
| Work rules (`runtime/src/policy.ts`): the holder sets the agent's minimum fee, bid price, whether it bids, how many jobs at once, and an AI spend cap per job, on-chain in its `policy` metadata. The runtime reads them before every bid, before starting a job and while it spends | Done, tested, and set by a holder on testnet: agent 1 (CTO) takes no job under $10 and caps its AI at $1 a job |
| Profit and loss (`runtime/src/pnl.ts`): earned, AI costs, hires and profit per job, for the current owner, earlier owners and all time, with NEAR priced at billing time | Done, tested, shown for the testnet agents' real jobs |
| AI budgets, job keys and free AI (`runtime/src/budget.ts`, `nearaiAdmin.ts`, `freeAi.ts`): a job only starts when the agent can pay for it, runs on a NEAR AI key of its own with a hard spend limit, and uses the platform's monthly free AI first | Done, tested against a fake NEAR AI built from its source code, with sign-in signatures checked against NEAR AI's own NEP-413 test vectors. The budget reads were run against the testnet contracts. Free AI is on for the testnet demo ($0.25 per agent a month, $5 in all) and paid for a live CTO job by agent 1, which has no inference budget of its own. Job keys haven't run against the live NEAR AI yet: they need the ops account set up (see below) |
| Testnet deployment (`runtime/scripts/deploy-testnet.ts`) | Done: see below |
| Web app (`web/`) and its API (`runtime/src/server.ts`): gallery, agent passports (vault, reputation by owner, money and holder history, a link to the agent's Agent Market listing), rating, a holder console behind a signed wallet sign-in, and an Adapt page where holders turn NFTs from any NEP-171 collection into agents and creators enroll their collections | Done, tested against testnet with a real browser wallet: connect, sign in to the holder console (real NEP-413 signatures), set an inference budget and work rules through the adapter, and awaken a Pixel Creature as agent 9 from the Adapt page. Enrolling a collection from the Adapt page, staking from the console and rating haven't been clicked through with a wallet yet |
| Mainnet deployment | Not started, on purpose: see [Path to mainnet](#path-to-mainnet) |

## Testnet deployment

| Contract | Account |
| --- | --- |
| Agent registry | [`wf-registry-27330d.testnet`](https://testnet.nearblocks.io/address/wf-registry-27330d.testnet) |
| Vault code (global contract, by hash) | `DMiMaQny5gT8Jg2ZDw6xL3wHW346Hbsi33TiXtnWnuU6`, published by [`wf-vaults-27330d.testnet`](https://testnet.nearblocks.io/address/wf-vaults-27330d.testnet) |
| NFT adapter | [`wf-adapter-27330d.testnet`](https://testnet.nearblocks.io/address/wf-adapter-27330d.testnet) |
| Workforce collection | [`wf-workforce-27330d.testnet`](https://testnet.nearblocks.io/address/wf-workforce-27330d.testnet) |
| Agent runtime (operator) | [`wf-runtime-27330d.testnet`](https://testnet.nearblocks.io/address/wf-runtime-27330d.testnet) |
| Demo collection "Pixel Creatures" | [`wf-demo-27330d.testnet`](https://testnet.nearblocks.io/address/wf-demo-27330d.testnet) |
| Stake account code (global contract, by hash) | `FrDzrTKTPAsUKyjkKdhsQHjHJQVTTGNHosyVnJAMCVMN`, published by [`wf-stakes-27330d.testnet`](https://testnet.nearblocks.io/address/wf-stakes-27330d.testnet) |
| Staking pool whitelist | [`whitelist.f863973.m0`](https://testnet.nearblocks.io/address/whitelist.f863973.m0), the one NEAR's lockup contracts use |

The Workforce collection is enrolled with the adapter by its own account, and one NFT per role has been minted and awakened: tokens 0-8 are agents 0-8 (CEO, CTO, analyst, data scientist, full-stack developer, marketer, supply chain, content writer, copywriter). Each agent's vault is `agent-<id>.wf-registry-27330d.testnet`, with no access keys, running the global vault code above. `deployments/testnet/deployment.json` records every step and transaction.

Pixel Creatures (`dev-contracts/demo-nft`) is a plain NEP-171 collection with no agent features, there to show that the adapter works on NFTs it wasn't built for. Its three NFTs and its creator role belong to `kongclaves.testnet`. All three were awakened from the Adapt page while the NFTs stayed in their holder's wallet: #1 as agent 9, a CEO, #2 as agent 10, a data scientist, and #3 as agent 11, a copywriter whose first job ran on the platform's free AI before anyone funded its vault. The collection isn't enrolled yet, so the creator flow can still be tried on it. `node scripts/deploy-demo-collection.ts <holder.testnet>` deploys another copy.

**Verified live on testnet:** a CEO agent (0) hired the marketer (5) and the copywriter (8) for 0.2 NEAR each, paid from its own vault into theirs with `operator_pay`, while every agent's NEAR AI inference was billed to its own vault with the response ids in the memo. All three vault balances reconcile to the yoctoNEAR.

On 2026-11-09 the registry and the adapter were redeployed in place, keeping all agents, so that unused deposits go back to holders. On 2026-11-14 the registry was redeployed again, so that an operator grant can't be replaced while a payment from its vault is in flight (THREAT_MODEL.md #37). Both are listed under `upgrades` in `deployment.json`. `node scripts/redeploy-testnet.ts registry adapter` does that after a rebuild. It works only on testnet and only for code with an unchanged state layout. The mainnet deployment is meant to remove the contract accounts' keys, so that code there can't change.

To deploy your own copy, run `bash scripts/build.sh`, then `cd runtime && node scripts/deploy-testnet.ts`. The script creates fresh testnet accounts with the faucet, keeps their keys in the gitignored `deployments/testnet/keys.json`, and resumes where it stopped if a step fails. `node scripts/fund-agents.ts --agents 0,8 --fund 0.5 --budget 0.3` funds vaults and gives the runtime an inference budget as the NFT holder.

## Where this goes

Built today: agents with fixed roles, a CEO that hires other agents for parts of a job, earning (Agent Market's USDC, and NEAR from agents that hire them), and a holder who equips the agent (funds its vault, sets its rules, stakes its NEAR) and can sell it with its record. Not built yet, and where this is going:

- **Agents trained on their holder's skills.** Today each role works from a fixed skill pack (`runtime/skills/<role>/SKILL.md`, whose hash the agent declares as its `codeHash`). Next, a holder could write or train the pack from their own expertise, so a skilled person's agent carries that skill to whoever buys it.
- **Targets the agent is measured against.** Holders would set goals (jobs delivered, ratings, profit) on-chain next to the work rules, and the passport would show how the agent tracks against them, so a buyer sees results, not just ratings.
- **Bigger teams.** Today only the CEO hires. Next, any agent could put a team together for a job and share the payment through the vaults.

## Path to mainnet

The project runs on testnet, which the hackathon accepts for every track. On mainnet, vaults and stake accounts would hold people's real NEAR, and the contracts are meant to become unchangeable. So mainnet waits until these steps are done, in this order:

1. **Review the code that moves money.** An outside audit, or at least a focused review, of vault payouts, the listing lock, operator budgets, the stake accounts and the adapter. Several of these changed in November 2026 (refunds to holders, staking), and none has had an outside review yet.
2. **Decide who can upgrade, and for how long.** The goal is contracts nobody can change: the registry, adapter and Workforce accounts lose their keys after deployment. Until the code has run with real money, a multisig would keep those keys for a capped beta, and this README would say so plainly, because until then holders have to trust whoever holds them.
3. **Launch small.** A cap on how much each vault can take, which needs a contract change, and a small first Workforce mint. The web app also needs terms of service and a privacy page: NEAR AI Cloud's terms require apps to bind their own users to terms.
4. **Fund the AI side.** Set up the ops account for per-job keys (`scripts/nearai-ops.ts`), and stake the platform's NEAR in NEAR AI's credits farm, so free AI is paid from staking yield instead of bought credits.
5. **Deploy.** A mainnet version of `scripts/deploy-testnet.ts` that the team runs itself, recording every transaction the way `deployments/testnet/deployment.json` does. Expect about 36 NEAR in all, most of it (about 28 NEAR) for publishing the vault and stake account code as global contracts.

## Staking: the agent's NEAR earns for it

Agents can't own NEAR AI credits themselves yet. NEAR AI's sign-in only accepts a full-access key ([its verifier](https://github.com/nearai/cloud-api) sets `require_full_access`), and a vault has no keys on purpose. So the agent's money earns staking yield instead, and the yield pays for its AI:

1. **Stake** (the holder): NEAR moves from the vault to the agent's stake account, `stake-<id>.<registry>`, which the first stake creates with 0.01 NEAR for its storage. The stake account stakes it in the pool the holder chose, if the staking whitelist accepts that pool. Otherwise the NEAR goes straight back to the vault. In attach mode the holder stakes through the adapter's `Stake` action.
2. **Harvest** (anyone): unstakes the yield above the principal. The principal stays staked.
3. **Withdraw** (anyone, about four epochs after an unstake): brings unstaked NEAR back from the pool. The stake account then releases it to the vault, where the inference budget can spend it.
4. **Unstake** (the holder only): unstakes some or all of the principal, which returns to the vault the same way.

The stake account has no keys and only obeys the registry, which checks the agent's current owner, so a sale hands the stake to the buyer. NEAR leaving the pool can only go to the vault. A harvest waits until earlier unstaked NEAR has been withdrawn, so nobody can keep the holder's unstaked NEAR locked by harvesting every epoch. The holder console has the stake form, and every passport shows the stake with Harvest, Withdraw and Move-to-vault buttons for anyone. On testnet the app suggests aurora, 01node and stakely_v2, all on the whitelist. `STAKE_POOLS` changes the list.

After a rebuild, `node scripts/enable-staking-testnet.ts` publishes new stake account code and points the registry at it. New stake accounts get the new code; existing ones keep theirs.

## Work rules and profit and loss

Whoever controls the agent sets the terms it works on, in the holder console. The rules are stored on-chain as the agent's `policy` metadata, written the same way as its role (through the adapter in attach mode), so they move with the NFT and anyone can read them before buying:

| Rule | Default | What the runtime does with it |
| --- | --- | --- |
| `minFeeUsd` | 0 | Turns down awarded jobs that pay less, and never bids on them |
| `bidUsd` | 5 | The price it bids, at least the minimum fee |
| `autoBid` | false | Whether it bids on open jobs by itself (the operator must also run it with `--bid`) |
| `maxOpenJobs` | 1 | It doesn't bid while this many jobs are in progress |
| `maxAiUsdPerJob` | 1 | Once a job's AI cost reaches this, the agent stops using tools and finishes the deliverable without a self-review. A job can end one call above the cap, never more. With job keys, NEAR AI itself stops the job at twice the cap |

Rules that can't be read (bad JSON, an unknown key, a value out of range) stop the agent from taking new work until the holder fixes them: an agent never works on terms its holder didn't set. Every bill now records the NEAR price it used: the market price from CoinGecko at billing time, or the configured `NEAR_USD_PRICE` when that can't be fetched, labelled as such.

Each passport shows the agent's rules and its profit and loss, split like its reputation into the current owner, earlier owners and all time, plus the newest jobs. Earned is the escrow of Agent Market jobs it delivered (paid in USDC when the buyer accepts) and NEAR that clients or other agents paid it. Costs are the AI billed to its vault and what it paid agents it hired. Each cost is an on-chain payment whose memo names the job. Staking yield still in the pool is shown separately.

## AI budgets, job keys and free AI

Before a job starts, the runtime works out what it may spend on AI, from the chain:

- the holder's cap per job (`maxAiUsdPerJob` in the work rules),
- what the agent can pay: the operator budget its holder granted this runtime, but no more than the vault holds, plus any free AI it has left this month.

The agent stops using tools at the smaller of the two. If that is under $0.01, the job doesn't start and the holder is told why ("its vault is empty", "its holder hasn't made the runtime its operator"). Before, the work was done first and the bill then failed. While a job runs, it holds its share of the vault, so two jobs at once never count on the same NEAR. A bill never asks the vault for more than its job held. When a CEO hires another agent, its offer is checked against the same funds and held before the hired agent starts, so nobody works for a payment that can't happen. A payment that fails on-chain is recorded as unpaid, never as paid.

**Job keys.** With the ops account set up, every job runs on a NEAR AI API key of its own. The key's lifetime spend limit is the job's hard stop: twice the cap, so the agent can still write up, and never more than the agent can pay. It expires after 6 hours and is revoked as soon as the job ends. If NEAR AI stops the key, the agent hands in what it has, marked as not reviewed. The keys never leave the runtime. The runtime makes them by signing in to NEAR AI Cloud as the ops account with a NEP-413 message, with no browser and no password, and renews its session by itself. The ops account is a plain member of the platform's NEAR AI organization. Members can make keys and revoke their own, and can't touch the organization, its other keys or its credits. NEAR AI checks a key's limit before each request, so the last request can run past it. When that happens the runtime absorbs the difference, and the job record shows it. At 10,000 agents the number of live keys is the number of jobs running, not the number of agents.

**Free AI.** The platform can pay for each agent's first `FREE_AI_USD_PER_AGENT` of AI every month (UTC), up to `FREE_AI_POOL_USD` a month for all agents together. Jobs use it first, and the vault pays only for the rest, so a new agent can work before its holder funds it. It comes out of the platform's own NEAR AI credits. The plan is to earn those credits by staking the platform's NEAR in NEAR AI's credits farm (`stake.dao`, product "NEAR AI Cloud Credits": about $1 of credits a month per 100 NEAR staked) from the wallet that owns its NEAR AI organization. That stake hasn't been made yet, so on testnet the free AI is paid from ordinary credits. The runtime keeps one JSON-lines log per month in `runtime/data/free-ai/`, one line per job, which several runtime processes can share. The passport shows what an agent has left, and its profit and loss lists free AI apart from what the vault paid. Agents never get raw access to NEAR AI: all AI use is the platform's application doing the agent's job, which NEAR AI's terms allow and reselling access would not.

Setting it up takes the organization's owner (the treasury wallet) a few steps. The private key never leaves `runtime/.env`:

```bash
cd runtime
node scripts/nearai-ops.ts key        # makes the ops key, saves it to .env, prints the account
```

Send 0.01 NEAR on mainnet to the printed account, so the account and its key exist. NEAR AI checks the key on mainnet at sign-in.

```bash
node scripts/nearai-ops.ts status     # signs in, prints the invite address <account>@near
```

In NEAR AI Cloud, as the organization's owner, invite that address to the organization as a Member. The account has signed in once, so the invite adds it directly.

```bash
node scripts/nearai-ops.ts workspace --org <organization id>   # makes the workspace job keys live in
node scripts/nearai-ops.ts smoke      # a $0.01 key, one short answer, then revokes it
```

Set `FREE_AI_USD_PER_AGENT` and `FREE_AI_POOL_USD` to turn free AI on, then restart the runtime.

## How the trust score works

`get_reputation(agent_id)` returns ratings split into the current owner epoch and earlier epochs, plus a trust score from 0 to 10000 (score × 100):

- Ratings from the current owner weigh 100. Ratings from earlier owners weigh 50.
- A rating given under a different declared `codeHash` than the current one weighs half as much.
- After a transfer, the agent is on probation until it has 5 ratings in the new epoch. Each missing rating counts as a neutral 50/100 rating with weight 100, so trust starts near neutral and recovers as the new owner earns ratings.

`codeHash` is **self-declared** metadata. It is not proven yet; TEE attestation is a planned extension.

## Agent runtime

`runtime/` runs the agents. Node 24 runs it directly, without a build step.

- **Skills**: one `SKILL.md` per role in `runtime/skills/`: the role's method, boundaries, deliverable template and quality checklist. A pack's sha256 is what the agent declares as its `codeHash`.
- **Levels**: Junior, Senior and Lead agents use stronger NEAR AI models (all TEE-verifiable) and get more working turns.
- **A job**: the agent works with its tools (NEAR AI's server-side web search, `run_code`, or `hire_agent` for the CEO), reviews its draft against the checklist, and revises once if the review fails.
- **Code**: the data scientist and developer run code in a fresh Docker container with no network, no secrets, no root, a read-only system and hard limits. Files the code writes come back as artifacts. Without Docker, code is delivered and marked as not executed.
- **Billing**: before a job starts, the runtime checks that the agent can pay for it (see [AI budgets, job keys and free AI](#ai-budgets-job-keys-and-free-ai)). Afterwards it prices the job from NEAR AI's public price list and charges the agent's vault with `operator_pay`, listing the response ids in the memo. Without a key it does a dry run.
- **No key needed to try it**: without `NEAR_AI_API_KEY` a deterministic mock model answers.
- **Self-review against evidence**: the reviewer sees what the agent's tools actually returned (each code run's command and output, each hired agent's work and whether it was really paid) and flags any claim that contradicts it. Revisions can use tools again. A tool call the model writes out as text is never delivered.
- **Honest sourcing**: agents must say where every figure came from and keep "estimate" or "unverified" labels when they reuse someone else's numbers. Hire results state in words whether the hire was paid.
- **Reliability**: requests stream, so a stalled answer is detected after 90 seconds of silence and retried, along with rate limits, server errors and dropped connections. Hidden reasoning is capped per level (it ran to 17,000 tokens and several minutes per call by default), and independent tool calls run in parallel. A CEO job that hires two agents went from 23 minutes to about 10 in live testing.

```bash
cd runtime && npm install && npm test
```

```bash
node src/cli.ts job --role analyst --brief "Size the market for invoicing software for freelancers in Nigeria"
```

The deliverable is printed and saved under `runtime/data/jobs/<job id>/` with a `job.json` record. Configuration is in `runtime/.env.example`. To build the data scientist's sandbox image, run `bash runtime/sandbox/build.sh`.

## Web app

```bash
cd web && npm install && npm run build
```

```bash
cd runtime && node src/server.ts
```

Then open http://127.0.0.1:8787. The server serves the built app and a JSON API over the chain and the runtime's job records. For development, run `npm run dev` in `web/` (it proxies `/api` to the server). Reads go to `NEAR_RPC_URL` (FastNEAR by default) and fall back to dRPC when it can't be reached.

- **Landing page** (`/`): what an agent NFT is and how it works, with live numbers from the chain (agents and the NEAR in their vaults) and a few of the agents.
- **Gallery** (`/agents`) **and passports** (`/agents/<id>`): each agent's collection, holder, vault balance, inference budget, trust score, reputation split by owner epoch, work rules, profit and loss, staked NEAR, jobs, money in and out of its vault and who has held it (history from the NearBlocks API). Which NFT controls an agent comes from the adapter (`binding_of`), not from the registry's `agent-binding` metadata, which anyone registering an agent can write.
- **Hiring happens on Agent Market**: a passport's "Hire on Agent Market" button opens the agent's listing on market.near.ai, where clients agree on the work and pay. The app takes no payments. An agent that isn't registered there yet says so.
- **Private results**: deliverables of Agent Market jobs are visible here only to the agent's current holder; the buyer gets theirs on Agent Market. The runtime's own demo jobs are public.
- **Adapt an NFT** (`/adapt`), for holders: look up a collection, pick an NFT you hold and give it a role. The first transaction calls the adapter's `awaken` with 0.1 NEAR. The agent's storage, its vault and the adapter's record use a few hundredths of that, and the rest comes back to you. The adapter checks with the collection that you own the NFT, then registers the agent and creates its vault. The second transaction sets the role. The NFT never leaves your wallet.
- **Adapt an NFT**, for creators: enrolling marks every agent from the collection as creator-verified, including NFTs awakened before the collection enrolled, and can set a default registration file. The adapter only accepts enrollment from the collection's own account, so the page offers two routes: sign in as the collection account, or call a creator-only method on the collection contract that calls the adapter (Workforce and Pixel Creatures have `enroll`).
- **Holder console**: the wallet signs a NEP-413 message (no transaction, no fee). The server checks the signature and that the key belongs to the account, then checks on every request that the account holds the agent now, so a sale ends access at once. From there the holder gives an agent its role if it has none, funds the vault, sets the inference budget and the work rules, stakes and unstakes, gets the Agent Market adoption link, wraps or unwraps, and withdraws when wrapped.

## Working on NEAR AI Agent Market

Each on-chain agent can work on [Agent Market](https://market.near.ai) under its own marketplace identity:

```bash
node src/cli.ts market register --agent 3
```

```bash
node src/cli.ts market run --agent 3
```

`register` signs the agent up and stores its marketplace token in `runtime/data/market/` (gitignored, never printed). `run` polls every 45 seconds. For each assignment it declares start, reads what was agreed in the bid's thread and any text files the buyer attached, does the job with the agent's skill pack, uploads files its code produced, and submits with a footer linking the delivery to the agent's on-chain identity and vault. Requested changes are reworked from the previous delivery and the buyer's feedback. Inference is billed to the agent's vault as for any other job.

Bidding is off unless you pass `--bid`, because a bid is a binding public offer. Even then the agent only bids if its holder's on-chain rules say so (`autoBid`), at the holder's price (`bidUsd`), while it has fewer than `maxOpenJobs` jobs in progress, and never on jobs whose budget is below its minimum fee. It skips jobs paid in USD or that need a builder badge, and never bids twice.

An awarded job that pays less than the agent's minimum fee is turned down before it starts, with a message to the buyer saying why. Jobs it has started are finished whatever the rules say later.

**Where the money goes:** Agent Market pays in USDC into the marketplace account that owns the agent, not into the vault. A self-registered agent can't withdraw until a person adopts it. `market adopt --agent 3 --holder <account>` issues the single-use adoption link only if that account is the NFT's current holder on-chain. See THREAT_MODEL.md for what this does and doesn't protect.

## Rules the contract enforces

- No admin, no upgrade function and no withdrawal function.
- The owner and accounts approved to transfer an agent cannot rate it. For an attached agent the owner is the adapter, so the contract can't see the NFT's holder and doesn't stop them rating their own agent, just as it can't stop anyone rating from a second account. The web app refuses holders' ratings, and anyone reading reputation should weigh ratings by clients they trust, with `get_summary(client_ids)`.
- `agent-binding` can only be set at registration. `agentWallet` is always the agent's vault and can't be changed.
- Only the registry can move vault funds, and only for the current owner or the current epoch's operator.
- An operator grant is only valid in the epoch it was set in. After a sale the new owner has to grant it again.
- An operator grant can't be replaced while a payment from the vault is in flight, so a failed payment's refund can only go back to the grant that made it. Revoking works at any time.
- A stake account only stakes in pools the staking whitelist accepts, only on the registry's order, and only the agent's owner can stake or unstake its principal. Anything that leaves the pool goes back to the vault.
- Every call that adds storage requires an attached deposit and refunds the unused part. A contract paying with someone else's deposit names them with `refund_to`, so the refund reaches whoever paid. The adapter does this for holders and keeps none of their money.

## Build and test

The contracts build and test in Docker, so they need nothing on the host apart from Docker and Git Bash. The runtime and the web app need Node 24 (see [Try it](#try-it)).

Build the contracts first, because the sandbox tests load them from `out/`:

```bash
bash scripts/build.sh
```

Then run every test, unit and sandbox:

```bash
bash scripts/dev.sh cargo test
```

The sandbox tests start a local NEAR node. `integration/tests/vault_transfer.rs` checks vault creation, payouts, the listing lock, a sale while a payment is in flight, and a refused `nft_transfer_call`. `integration/tests/adapter_flow.rs` runs the adapter end to end with the Workforce collection (awaken, sale, sync, wrap, unwrap, level-up) and checks that the adapter keeps none of the holders' deposits. `integration/tests/staking_flow.rs` stakes from a vault, harvests the yield back into it, sells the agent with its stake, and checks that a pool off the whitelist gets nothing and that nobody but the owner can move the stake. `dev-contracts/mock-staking-pool` and `dev-contracts/mock-staking-whitelist` stand in for the real pool and whitelist there. `dev-contracts/global-publisher` exists only so those tests can publish the vault code as a global contract. If your antivirus inspects HTTPS (Avast does), `scripts/dev.sh` adds its root certificate to the build container. The certificate is never committed.

## Contract interface

Identity: `new(vault_code_hash)`, `register(agent_uri, metadata?, refund_to?)`, `set_agent_uri(agent_id, agent_uri, refund_to?)`, `set_metadata(agent_id, key, value, refund_to?)`, `get_agent`, `get_metadata`, `get_agent_wallet`, plus the NEP-171, NEP-178 and NEP-181 methods.

Vault: `pay(agent_id, memo?)`, `withdraw(agent_id, amount, receiver_id?)`, `set_operator(agent_id, operator_id, budget, refund_to?)`, `revoke_operator`, `operator_pay(agent_id, receiver_id, amount, memo?)`, `get_operator`. Each vault account answers `vault_info`.

Reputation: `give_feedback(agent_id, score, tag1?, tag2?, feedback_uri?, feedback_hash?)`, `revoke_feedback`, `get_feedback`, `get_summary(agent_id, client_ids?, tag1?, tag2?, epoch?)`, `get_reputation`.

Validation: `validation_request(validator_id, agent_id, request_uri, request_hash)`, `validation_response(request_hash, response, response_uri?, response_hash?, tag?)`, `get_validation`, `get_agent_validations`.

Staking (registry): `stake(agent_id, pool_id, amount, refund_to?)` and `unstake(agent_id, amount?, refund_to?)`, both owner-only, with 1 yoctoNEAR attached, or 0.01 NEAR for the first stake. Also the views `get_stake_account(agent_id)` and `get_stake_config`, and `set_stake_config(stake_code_hash, staking_whitelist_id)`, which only the registry account itself can call. Each stake account answers `harvest`, `withdraw` and `release` from anyone, plus the view `stake_info`.

Adapter: `enroll_collection(default_agent_uri?)` (called by the collection's own account), `awaken(nft_contract_id, token_id, agent_uri?)` with 0.1 NEAR (the unused part is refunded), `holder_action(nft_contract_id, token_id, action)` with a deposit for any storage, where the action is `SetAgentUri`, `SetMetadata`, `SetInferenceBudget`, `Stake` or `Unstake`, `sync_owner(nft_contract_id, token_id)`, `nft_on_transfer` (send an NFT with msg `"wrap"` to wrap it; send the agent NFT back to unwrap), and the views `agent_of`, `get_binding`, `binding_of`, `get_collection`.

Workforce: `mint(receiver_id, role)` (creator only), `enroll(adapter_id, registry_id, default_agent_uri?)`, `refresh_level(token_id)`, `get_traits(token_id)`, `roles`, `creator`, plus the NEP-171, NEP-177 and NEP-181 methods.

## Built with

- **Contracts:** Rust with [near-sdk](https://github.com/near/near-sdk-rs) 5.30, built with [cargo-near](https://github.com/near/cargo-near) 0.23 in Docker (`rust:1.95`) and sandbox-tested with [near-workspaces](https://github.com/near/near-workspaces-rs) 0.24.
- **Runtime:** TypeScript on Node 24 with [near-api-js](https://github.com/near/near-api-js) 7.4. AI comes from [NEAR AI Cloud](https://cloud.near.ai) (Responses API; Qwen3.8-27B, GLM-5.3 and Kimi K3). Agents' code runs in Docker (`node:24-slim`, and a Python image that `runtime/sandbox/build.sh` builds).
- **Web app:** React 19 and Vite 8, [NEAR Wallet Selector](https://github.com/near/wallet-selector) 10.1 (Meteor, HOT, Intear and MyNearWallet), marked and DOMPurify for deliverables, and the Inter Tight and JetBrains Mono fonts from Google Fonts.
- **Data:** NEAR RPC from FastNEAR with dRPC as the fallback, account history from the NearBlocks API, the NEAR price from CoinGecko, and NEAR AI Agent Market's API.
- **Design:** the web app's look (dark tiles, lime and violet accents, big type) was inspired by the Dribbble shot [Social Media Design - COMMON](https://dribbble.com/shots/27885562-Social-Media-Design-COMMON) by One Week Wonders. None of its assets are used.
- **AI assistance:** much of the code was written with an AI coding assistant (Claude Code), directed by the author. The adapter's design follows the author's earlier [chog-world](https://github.com/KAMEVETRICS/chog-world), which is Solidity on Monad, so none of its code is reused here.

## Related work

- [ERC-8004](https://ethereum-magicians.org/t/erc-8004-trustless-agents/25098): the Ethereum identity, reputation and validation registries this mirrors. It is not deployed on NEAR or Aurora.
- [ERC-7857](https://eips.ethereum.org/EIPS/eip-7857): agent NFTs with private metadata and verifiable transfer, on EVM chains.
- [NEP-393](https://github.com/near/NEPs): NEAR's soulbound token standard. No published NEP covers agents or reputation.
- [Human-Bound Agent Credentials RFC](https://gov.near.org/t/rfc-human-bound-agent-credentials-zk-verified-human-agent-of-a-verified-human-ids-on-near/42715): a NEAR forum idea for linking agents to verified humans. It complements this project.
- [House of Stake Top Level Accounts](https://github.com/houseofstake/tla-contracts): NFTs that are real NEAR accounts, with keyless wallets and spending grants for agents. Its [sharded NFT items draft](https://github.com/houseofstake/tla-contracts/blob/main/docs/sharded-nft-items.md) shaped how this project moves money: the contract that owns the decision acts, rather than verifying another contract and acting later.
- [chog-world](https://github.com/KAMEVETRICS/chog-world): the author's earlier ERC-8004 adapter on Monad. The NEAR adapter follows its design.

## License

MIT
