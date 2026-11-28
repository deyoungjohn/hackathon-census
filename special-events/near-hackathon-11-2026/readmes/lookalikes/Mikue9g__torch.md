# Torch

**A NEAR validator you can hand on.** Each Torch validator is a staking pool from the official
factory, owned by an account nobody holds a key to. That account obeys whoever holds its NEP-171
NFT. Sell or give the NFT and the whole validator moves in one transaction: the pool and its
delegators, the commission it has earned, its staking key, and its own voice on near.social.

Built at NEAR HACKATHON. Track: `nfts` (NFTs That Do Something).

**Demo film:** [video/torch-demo.mp4](video/torch-demo.mp4), 1:34, filmed through the app on the
practice chain (the real contracts and the real pool code). The script and how it was made are in
[docs/DEMO.md](docs/DEMO.md).

**Status:** 53 tests pass against the compiled contracts and the exact staking pool code deployed
on testnet. The practice chain runs the whole product on your machine, or in your browser with no
install (`npm run build:standalone`). The collection and the deed code are live on testnet: see
[Live on testnet](#live-on-testnet). Not audited. Not on mainnet.

## The problem

A NEAR staking pool's `owner_id` is set when the pool is created and can never be changed. The
official pool contract has no method for it.

So a validator is welded to one account. When its operator wants to retire, sell the business or
hand it to a team, there are two options today:

1. **Shut it down.** Delegators' NEAR stays in a pool that no longer validates and earns nothing
   until each delegator notices and moves it. On testnet today, 600 pools have been created by the
   official factory and 27 accounts are validating.
2. **Send someone the seed phrase.** The buyer has to trust that the seller kept no copy, and the
   seller can still change the commission, the node key or pause the pool at any time.

Delegators carry a second risk the same way: an operator can raise the commission from 5% to 100%
in one transaction, effective at the next epoch, and delegators find out afterwards.

## What Torch does

- **The owner of the pool is a deed account with no keys.** `create_validator` makes the pool with
  the official factory (`pool.f863973.m0` on testnet, `poolv1.near` on mainnet) and names a new
  account, `<name>.<collection>`, as its owner. That account is created in one batch with no key,
  runs one published program (a global contract, by hash) and takes orders only from the collection.
- **The NFT decides who runs it.** The collection is a NEP-171 contract. Whoever holds the token can
  rotate the staking key, set the commission, pause and resume, cash out commission, post as the
  validator and name a successor. Nobody else can, including whoever held it before.
- **Selling hands on everything at once.** A purchase pays the seller, moves the token, tells the
  deed its new holder, points the pool at the buyer's node and posts a handover notice on
  near.social, in one transaction. Delegators' stake never moves.
- **It speaks on near.social as itself.** The deed account writes its own profile and posts. The
  contract composes a notice for every change delegators care about: commission rises (with notice),
  cuts, key rotations, pauses, listings and handovers. The operator can post updates as the
  validator, and each one carries the operator's name. Followers and post history stay with the
  validator when it changes hands.
- **Delegators get guarantees no pool gives today.** Each validator has a commission cap set at
  creation and printed on the NFT, which no holder can ever exceed. A rise must be announced on
  near.social at least 4 epochs ahead (the pool's unbonding time), so a delegator can be fully out
  before it applies.
- **A succession plan.** The holder can name a successor. If the holder does nothing for the grace
  period, the successor can take over and keep the pool running, instead of it going dark.
- **A record that travels with it.** Every operator's tenure: how they got it, what it earned while
  they ran it, what they cashed out and what they sold it for. Plus a log of every event.
- **An operator room** that only the current holder can open, holding the handover notes operators
  leave for each other. It checks the chain on every request.

## Try it in five minutes

No wallet, no test NEAR, no network. Needs Node 22 or newer. The compiled contracts are in `res/`,
so Rust is not needed for these steps.

```bash
npm install
```

| Do | See |
| --- | --- |
| `npm test` | 53 tests pass. They run the compiled wasm in `res/` on a small local NEAR host, with real staking pools made from the exact pool code deployed on testnet (`tools/localnet/staking_pool_testnet.wasm`, code hash `J1arLz48fgXcGyCPVckFwLnewNH6j1uw79thsvwqGYTY`) |
| `npm run story` | The whole sale in the terminal on the practice chain, every claim read back from the chain: listing, purchase with key rotation, Kofi refused four ways, Asha's stake unchanged, the commission cap, history. Ends with "Every claim held." |
| `npm run build:standalone`, then open `app/dist-standalone/torch-demo.html` | The same practice chain running inside the page, with no server: the compiled contracts and the pool code execute in your browser's WebAssembly. One file, 1.9 MB, to open or host anywhere |
| `npm run demo`, then open http://localhost:8787 | The app on a practice chain with three validators, 41 delegators and 136 epochs of history. Use **You are** at the top right to switch between Kofi, Mei, Asha and Ade, and **Skip an epoch** to move time |

Then in the app:

| Do | See |
| --- | --- |
| As **Kofi**, open **lantern** | "You run this validator". 1,071,822 NEAR delegated by 41 delegators, 642.98 NEAR of commission held, **0 keys** to the owner account |
| Open the **near.social** tab | The validator's own profile and posts. Notices are marked "composed by the contract", Kofi's updates "written by kofi.near" |
| In **Hand it on**, list it for 2400 NEAR | Status "For sale". A new post: "This validator is for sale for 2400 NEAR…" |
| Switch to **Mei**, open lantern | The **For sale** panel lists exactly what she gets, with her node key filled in |
| Click **Buy for 2,400 NEAR** | "lantern is yours. The pool now signs with your node." Two new posts: the handover notice and the key rotation. The profile now names Mei |
| Switch to **Kofi** | "You no longer run this validator". Click **Raise commission to 9%**: "Refused by the chain: Only the current holder can do this" |
| Switch to **Asha**, open **Your feed** | The handover notice from the validator she follows: "Your stake has not moved." Her 2,500 NEAR is unchanged on the lantern page |
| As **Mei**, set commission to 25 | Refused: "never go above 10%" |
| As **Mei**, set commission to 7 | Announced on near.social, applies at epoch +4. Click **Skip 4**, then **Apply it** (anyone can) |
| As **Mei**, **Cash out commission** 100 NEAR | Earmarked to Mei, unbonding for 4 epochs. Skip 4, **Collect it** |
| **History** tab | Kofi's tenure (created, earned, cashed out 300, sold for 2,400) and Mei's (bought for 2,400) |
| **Check it yourself** tab | 14 checks read from the chain, each with the values it compared |
| As **Mei**, **Open the operator room**, sign in | Kofi's handover notes. Switch to Kofi and open it: "This validator has a new operator", refused on the next request |

## How control passes on transfer

```text
 holder ──asks──► collection ──orders, with seq──► deed (0 keys) ──is owner_id of──► staking pool
  (NFT)          torch-deeds.testnet               lantern.torch-deeds.testnet       lantern.pool.f863973.m0
                 decides who may act                obeys only its parent             official code
                                                    writes to near.social as itself
```

1. **Only the collection can make a deed.** `<name>.<collection>` can only be created by
   `<collection>`, by NEAR's own rule for sub-accounts. The collection creates it in one batch:
   `CreateAccount`, `Transfer`, `UseGlobalContract(deed code hash)`, `FunctionCall(init)`. No
   `AddKey` is ever sent, so the account has zero access keys from its first block.
2. **Nothing can ever add a key to it.** NEAR lets an account add keys only to itself, or to an
   account being created in the same batch. The collection's batch adds none. The deed's own code
   imports no host function that adds or deletes keys, deploys code, stakes or deletes the account:
   `tests/proofs.test.mjs` reads the compiled import table to prove it.
3. **The pool's owner is the deed, for good.** The official pool has no method to change its owner.
4. **The deed obeys only its parent.** Every deed method that acts checks
   `predecessor == <collection>`.
5. **The collection obeys only the current holder.** Each holder action checks
   `owner_id == predecessor` in the same receipt that sends the order to the deed. From the receipt
   that records a sale, the old holder fails that check.
6. **Orders from before a sale die at the deed.** Every order carries the holder generation (`seq`)
   it was decided under. A transfer moves `seq` forward at the deed, and the deed refuses any order
   whose `seq` is not current, wherever it was delayed. Tested by interleaving receipts in
   `tests/transfer.test.mjs` and `tests/payout.test.mjs`.
7. **A purchase rotates the node.** With a staking key, `buy` chains `update_staking_key` after the
   deed's rotation, so the pool switches to the buyer's node in the same transaction.

What stops the old owner from keeping access: there is no key to keep, no approval to leave behind
(NEP-178 approvals are refused), no successor (a transfer clears it), no order that survives the
sale (the `seq` check), and no admin or upgrade method on either contract. The full list of every
way a seller could try to keep the money, and the test that covers each, is in
[docs/THREAT_MODEL.md](docs/THREAT_MODEL.md).

### A sale in the middle of a payout

Commission accrues as the deed's stake in the pool. Cashing it out takes two steps four epochs
apart: `unstake`, then `withdraw`. A sale can land in between. Torch handles it like this:

- **The cash-out is earmarked before any NEAR moves.** Recipient and amount are written to the
  collection's books when `cash_out` is called.
- **The listing shows it as not included.** The buyer's panel says "Not included: 2 NEAR already
  being cashed out to kofi.near".
- **After unbonding, anyone can call `collect`.** It withdraws exactly that amount from the pool and
  pays exactly the earmarked account. The buyer can collect it, and it still goes to the seller.
- **One cash-out at a time.** The pool restarts an account's unbonding clock on every `unstake`, so
  a second cash-out could hold the first hostage. It is refused until the first is collected.

`tests/payout.test.mjs` runs this: cash out, list, sell, unbond, collect. The seller receives the
earmark once, the buyer receives nothing from it, a second collect pays nobody, and everything left
is the buyer's.

## near.social

near.social stores data as FastData key-value writes: a function call to the account `social` with
method `__fastdata_kv`. The FastData indexer records the call's arguments with the receipt's
predecessor as the author, and does not look at whether the receipt succeeded. So a contract can be
an author, and the deed account writes as itself with one call carrying 1 gas.

| When | The validator writes |
| --- | --- |
| it is created, and with every notice | `profile/name`, `profile/about` (naming the current operator and the commission terms), `profile/tags/*` |
| commission rise announced | `post/<n>`: "Notice: commission will rise from 5% to 7% at epoch 1234, 4 epochs from now…" |
| commission applied, or cut | `post/<n>` |
| staking key rotated, paused, resumed | `post/<n>` |
| listed for sale | `post/<n>` |
| handover: sold, given or taken by a successor | `post/<n>`, in the same receipt that records the new holder at the deed |
| the operator posts an update | `post/<n>` with `"by": "<operator>"` |

Every post carries `kind` (`notice` or `update`), `by` and `seq`. near.social ignores fields it does
not know, and FastData keeps them. The app reads the feed straight from FastData KV
(`kv.test.fastnear.com` on testnet). Delegators follow a validator with an ordinary
`graph/follow/<deed account>` write of their own.

The operator cannot forge a notice: notices are composed by the collection from the event itself
and signed `by` the collection, and only the deed account can write as itself.

## History view and gated page

- **History** (`validator` view, `tenures`): each operator, how they got it (created, bought, given,
  succession), what they paid, the epochs they ran it, the commission it earned during their tenure
  (from the pool's own accounting, read by a checkpoint at every change of holder), what was paid out
  to them and what they sold it for. The last 12 operators are kept on chain, plus a log of the last
  40 events.
- **Operator room** (`server/room.mjs`, page `/room/<deed>`): sign a NEP-413 message with a
  full-access key of your account. Every request then asks the chain again whether that account
  holds the validator. Sell it, and the next request from the old holder gets
  `403 validator_moved_on`.

## Tests

`npm test` runs 53 tests in `tests/`, against the compiled wasm and the real pool code:

| File | What it covers |
| --- | --- |
| `lifecycle.test.mjs` | Creation through the factory, refunds when the factory refuses or the name belongs to someone else's pool, a deed still made when only the factory's whitelist step fails, commission accrual, key rotation, pause, posts, NEP-171 views |
| `transfer.test.mjs` | Gifts, handover notices, the old holder refused everything, a stale order bouncing at the deed, successor cleared, approvals refused, `nft_transfer_call` (kept, returned, and returned when the receiver fails) |
| `market.test.mjs` | Sale with key rotation, a listing freezing the deed, stale nonce refunds, exact price, two buyers racing, a seller who cannot be paid, commission going to the buyer |
| `payout.test.mjs` | Cash-out and collect, **a sale in the middle of a payout**, one cash-out at a time, a bounced payout, a stale withdraw |
| `delegators.test.mjs` | The commission cap, notice before a rise, cuts, cancelling, succession, every post authored by the deed |
| `proofs.test.mjs` | The deed's import and export tables, no admin methods, zero keys, the pair check from the Sharded NFT Items draft |
| `room.test.mjs` | The operator room, on the server's real code: the holder gets in, the old holder is refused on the next request after a sale, a stranger's key opens nothing, a challenge works once |

## How NEAR fits

| NEAR feature | What Torch uses it for |
| --- | --- |
| Staking pools from the official factory | The validator itself. Torch changes nothing in the pool contract and delegators see an ordinary pool |
| Named sub-accounts | `<name>.<collection>` can only be created by the collection, so membership is a suffix check |
| Accounts with no access keys | The reason there is nothing to keep after a sale |
| Global contracts (NEP-591) | Every deed runs one published program by its hash |
| NEP-171, NEP-177, NEP-181, NEP-297 | The deed is an ordinary NFT with live metadata (an SVG drawn from the validator's state) and standard events |
| Sharded NFT Items draft (House of Stake) | Each deed answers `nft_item_info`; the app and `verify:testnet` run the pair check |
| near.social on FastData | The validator's public voice, authored by the deed account itself |
| NEP-413 signed messages | Sign-in to the operator room |

## Live on testnet

| What | Where |
| --- | --- |
| Collection (NEP-171) | [`torch-deeds.testnet`](https://testnet.nearblocks.io/address/torch-deeds.testnet), created in [CsXffPwf…](https://testnet.nearblocks.io/txns/CsXffPwfsgj1m3QzTGw884Pr7gRMuNh4aRAJappVL1Wy), deployed and initialised in [CKow46au…](https://testnet.nearblocks.io/txns/CKow46aucereVbfnEKdWJN6zcLTa5KDF5nBmFV2rtwV3), code replaced with the final build in [3ZwovzXB…](https://testnet.nearblocks.io/txns/3ZwovzXBeZgdT1hSQwHJNxyMqjesEAgMqo4VhJ1pAJgX) |
| Deed code, shared by every deed | Global contract `FjyzDNksDpXpZCGfmxgdoskb46CgzwMstN2aKFj4WsAY` (47,416 bytes, the sha256 of `res/torch_deed.wasm`), published in [7YjirAft…](https://testnet.nearblocks.io/txns/7YjirAftDotfdxhdA2zTT37jpTNr2sjkBUxHmf2kwD5D) for 4.742 NEAR |
| Pool factory | The official testnet factory, `pool.f863973.m0` |
| Record | [deployments/testnet.json](deployments/testnet.json) |

`npm run verify:testnet` checks it with no keys: the collection runs `res/torch_collection.wasm`,
the deed code it uses is `res/torch_deed.wasm`, pools come from the official factory, and every
validator passes the 14 checks the app shows.

<!-- TESTNET-STATUS -->
**Not yet on testnet: a validator.** The official factory takes 30 NEAR per pool, and the testnet
faucet gives 10 NEAR per account every 11 hours, so the first validator is waiting for test NEAR.
`node scripts/e2e-testnet.mjs` then runs the whole story there (create, delegate, follow, list, buy
with a node key, the old holder refused, a commission notice) and records every transaction in
`deployments/e2e.json`.

A pool on testnet joins the validator set only above the seat price (about 112,000 NEAR today), so
a Torch pool on testnet will not earn rewards. Commission accrual is shown on the practice chain,
where epochs and rewards are simulated around the real pool code.

## Limits

- Not audited. Not on mainnet.
- **The handover window.** The protocol picks validators two epochs ahead, so the old node's key
  keeps its seat for up to two epochs after a sale. A buyer should run their node before buying.
- **Off-chain things** (servers, monitoring, the node's key file) are handed over outside the chain.
- **Gas** is not metered by the local test chain. It is measured on testnet.
- **A callback that never ran would leave a validator marked busy.** Every order to a deed has a
  callback with fixed, generous gas, so this should not happen, but there is no `unstick` method yet:
  a validator stuck that way could not be listed or given until one is added.
- **The hosted demo restarts its practice chain when the page reloads.**
- **Existing pools** cannot join: their owner is an ordinary account. A future version could let an
  operator turn their owner account into a deed, verified by the same checks.

## Repository

```text
contracts/deed/         the validator's owner account: keyless, obeys only the collection
contracts/collection/   NEP-171 deeds, creation through the factory, holder actions, market, near.social notices
res/                    the compiled wasm the tests, the app and the deploy use
tests/                  53 tests on a local NEAR host
tools/localnet/         the local NEAR host, the pool factory mock and the official pool code
lib/                    checks, NEP-413, testnet access
server/                 the app's server: practice chain, testnet backend, operator room
app/                    the web app (React)
scripts/                build, testnet deploy, end-to-end story, read-only verification
docs/                   threat model, how the film was made, the post and submission text
video/                  the demo film
```

To rebuild the contracts: install Rust and cargo-near, then `npm run build:contracts`. The toolchain
is pinned in `rust-toolchain.toml`.

## Built with

- **Libraries:** `near-sdk` 5.30.1 (Rust contracts), `near-api-js` 7 (testnet scripts), React 19,
  React Router 7 and Vite 8 (the app), playwright-core (filming), and fonts from Fontsource
  (Fraunces, Archivo, IBM Plex Mono).
- **Code that came from outside this project:** the official staking pool code
  (`tools/localnet/staking_pool_testnet.wasm`, read from testnet), and the author's own earlier
  tooling, MIT: the local NEAR host in `tools/localnet/chain.mjs` (Torch added `invoke` and a
  pure-JavaScript SHA-256), `lib/nep413.mjs`, `lib/base58.mjs`, `lib/near.mjs`, and the film
  tooling in `tools/video/`. Everything else was written for Torch during the hackathon.
- **AI:** the code, tests and documents were written with Claude Code (Anthropic's AI coding agent),
  directed and reviewed by the author. The film's voices are AI-generated with the open Orpheus
  model, using its stock voices, and the people in the demo are fictional.

## License

MIT. See [LICENSE](LICENSE).
