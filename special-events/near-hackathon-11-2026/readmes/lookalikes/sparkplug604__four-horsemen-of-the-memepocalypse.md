# The Four Horsemen of the Memepocalypse

HORSE is a NEAR memecoin with a daily reckoning.

Built for **NEAR HACKATHON 2026 · Memecoins With Mechanics**.

![The Four Horsemen of the Memepocalypse title over War, Pestilence, Famine and Death.](docs/assets/horsemen-hero.jpg)

The Memecoins With Mechanics track asks builders to give a meme rules that run onchain. HORSE starts with the track’s daily check-in. The NEAR contract tallies the gathering and uses that turnout to determine whether it mints rewards or burns part of the treasury. [Track starter](https://github.com/nearai/near-hackathon-prompt-examples/blob/main/tracks/11-memecoins.md)

**The Horsemen made a pact with the holders of HORSE.** Each day, the holders return to the fire. War answers a crowd, and Pestilence rides when newcomers swell the ranks. Even while the riders sleep, a loyal gathering can earn tribute. When too few return, Famine takes from the treasury. After three failed gatherings in a row, Death comes to collect.

## How the pact works

Register a token account, obtain HORSE, bond **100 HORSE**, then cross a UTC midnight to become eligible. Check in once per UTC day. Your first eligible check-in counts as a newcomer; rejoining never resets that identity.

After midnight, anyone can finalize the day:

| Outcome | What summons it | What happens |
|---|---|---|
| **War** | At least 80 check-ins | Mint 20 HORSE per participant |
| **Pestilence** | 40–79 check-ins, including at least five newcomers | Mint 8 HORSE per participant |
| **The Horsemen sleep** | 40–79 check-ins, fewer than five newcomers | Mint 2 HORSE per participant |
| **Famine** | Fewer than 40 check-ins, first or second consecutive miss | Burn 1% of the remaining treasury |
| **Death** | Third consecutive miss | Burn 5% instead; reset the failure count |

War takes priority over Pestilence. Any successful day clears failures; rewards never stack. Sleep rewards a loyal community without requiring recruitment.

Rewards are reserved at finalization and claimed individually. Burns affect only the tracked treasury, protecting wallet balances, bonds and pending rewards. Bonds are refundable; checking in locks yours until the next UTC day. The contract's first playable day follows initialization, and missed days must be finalized in order.

## Try it locally

Run commands beside this README. Requires **Node 22.22.2+ and npm**.

### Explore the interface

Leave `VITE_CONTRACT_ID` unset, as in a fresh checkout:

```sh
npm ci
npm run dev
```

Open the URL printed by Vite.

![Simulated Gathering showing 62 check-ins, five newcomers, Pestilence's eight-HORSE forecast and the check-in button.](docs/assets/gathering-preview.png)

In **Today's Gathering**, expect 62 check-ins, five newcomers and a Pestilence forecast of 8 HORSE per participant. Click **Check in today** to bring the count to 63. **Reset demo** restores 62. Explore the pact roster and six-day Reckoning history.

**This preview uses simulated data.** It sends no wallet transactions; its balances, wallets and history are illustrative.

### Execute the real contract

After `npm ci`, install Rust stable through rustup. Supported sandbox platforms: macOS Apple Silicon, Linux x64/ARM64. Verified with Rust 1.99.1.

```sh
rustup target add wasm32-unknown-unknown
npm run build:contract
npm run test:sandbox
```

The build sets the SDK's required `--cfg near` flag. The sandbox downloads pinned nearcore 2.14.0, deploys the WASM and submits signed transactions using temporary accounts and the page's request builder.

Expect `PASS` output for all five outcomes, followed by **283 signed transactions**. The flow uses 80 holders across seven finalized days, including 16 expected rejections. It verifies claims, bond refunds, roster behavior and supply conservation. Burns preserve bond and reward reserves.

Only the local node's clock advances; the contract has no time bypass. No public wallet or funds are required. The run stops the node and removes its temporary state. Its generated report is `output/sandbox-verification.json`, excluded from Git. See [verification evidence](VERIFICATION.md).

## What happens over 60 days?

```sh
npm run simulate
```

Five scenarios—steady, growth, decline, recovery and loyalty—each run for **60 days**, under gentle and aggressive settings: ten complete ledgers. Aggressive settings govern the contract; gentle is comparison only.

![Total HORSE supply over 60 days under aggressive settings. Growth ends at 1,080,004; steady at 1,027,840; loyalty at 1,007,200; recovery at 978,167; decline at 899,085, rounded to whole tokens.](docs/assets/supply-60-days.svg)

Growth increases issuance. Quiet loyalty still earns tribute. Sustained decline repeatedly burns the remaining treasury. Results describe assumed attendance; they do not predict prices, recruitment, exits or Sybil behavior.

Each [daily CSV](simulation/) records attendance, newcomers, outcome, mint, burn, supply and treasury. [Summary results](simulation/summary.json) contain day-60 balances. This economic simulation is separate from the seven-day compiled-WASM test.

## Implementation and limits

NEAR provides the NEP-141 token ledger and atomic execution of eligibility, settlement and claims. The [Rust contract](contract/src/lib.rs) holds the rules and state; anyone can invoke settlement. The browser and simulator share a [JavaScript policy](web/mechanics.js); the contract remains authoritative.

- **Sybil friction:** each account needs a 100-HORSE bond across midnight. This is not proof of humanity; funded holders can split across accounts. Crossing midnight can take less than 24 hours.
- **Distribution:** initial supply is 1,000,000 HORSE: 200,000 in treasury, 800,000 assigned to the distributor. Six decimals; no mint cap. The allocation concentrates custody.
- **Parameters:** constants are readable through `parameters`; there is no setter. Full-access deployment keys can still replace code. Immutable public deployment requires removing those keys; that has not been demonstrated here.
- **Release scope:** no public deployment or verified browser-wallet flow. The MyNearWallet adapter needs replacement before public wallet testing. Local sandbox signing is verified.

## Built for this hackathon

Custom work includes the Horsemen mechanics, Rust contract, ritual interface, roster, simulations and sandbox harness. NEP-141 delegation is adapted from NEAR's fungible-token example; SDK, standards and Wallet Selector are reused dependencies.

Codex assisted implementation, testing, copy and documentation. Illustrations were generated and edited with imagegen from a supplied visual reference; [artwork provenance](ARTWORK.md) records prompts and revisions. Code is [MIT licensed](LICENSE).

See the [development reference](docs/DEVELOPMENT.md) for source navigation, checks, contract views and optional deployment.
