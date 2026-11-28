# CRYPT

**A graveyard for dead NEAR memecoins.** Bury a dead coin, get back the NEAR its storage deposit
locked in your wallet, and mint SOUL by the share of the coin's supply you buried. When enough of a
coin is buried, the contract certifies it dead on chain and posts its obituary on near.social.

Built at NEAR HACKATHON (November 2026) for the track **Memecoins With Mechanics** (`memecoins`).

**Live page:** https://prabinsudhkar.github.io/crypt/ reads NEAR testnet directly. Connect any testnet wallet to dig, bury and exhume.

| | |
|---|---|
| **What it is** | A NEP-141 token, SOUL, whose contract is also a crypt. Holders bury dead NEP-141 memecoins in it. Every SOUL is minted by a burial, on a fixed curve of the share of the coin's supply buried. |
| **The problem** | Every NEP-141 coin a NEAR account holds locks 0.00125 NEAR of that account's money as a storage deposit, plus a line in the coin's contract state. Dead memecoins keep both locked for ever, and wallets keep listing them. meme.cooking alone has created more than 2,000 memes (its meme ids pass 2,250), and nothing on chain says which coins are dead. |
| **What is new** | The mechanic needs no price and no oracle: souls depend only on the share of supply buried, read live from the coin. A grave can never release more than a fixed number of souls, and splitting a bag over many accounts earns nothing extra. Death is a public certificate any wallet or contract can read with one view call. The crypt is a near.social account with no keys, so its funeral notices and obituaries can't be faked or stopped. |
| **Status** | Working on NEAR testnet. Every rule has run as a real transaction ([docs/PROOF.md](docs/PROOF.md)), and `node scripts/verify.mjs` re-checks it all from the chain. Both contracts have no access keys. |
| **Demo video** | [docs/crypt-demo.mp4](docs/crypt-demo.mp4), about 90 seconds, filmed on the live page on testnet: a real burial takes $WEN past the line, the page shows it certified dead, and the crypt's obituary appears from near.social. |

## The five rules

All of them live in [the contract](contracts/crypt/src/lib.rs). Every number is set once in `new`
and readable with `rules()`. There is no owner, no admin method and no upgrade.

1. **Dig.** Anyone opens a grave for a coin by paying a 0.05 NEAR fee. Only coins whose account
   name ends with an eligible suffix qualify. On mainnet that is `.meme-cooking.near`: only
   `meme-cooking.near` can create `x.meme-cooking.near`, so the name alone proves where the coin
   came from. The crypt registers itself on the coin and posts a **funeral notice** on near.social.
2. **Bury.** Holders send the coin to the crypt with `ft_transfer_call`. The crypt keeps it. If
   you bury your whole balance, the same transaction unregisters you from the coin and its storage
   deposit comes back to you.
3. **Souls.** Each burial mints SOUL to the mourner. With `f` the share of the coin's supply the
   crypt holds, a grave has released `S · f · (2 − f)` souls in total, where `S` is one million.
   A burial that moves the share from `f0` to `f1` mints the difference. The first mourners earn
   up to twice the linear rate, the last ones almost nothing, and no grave can ever pass `S`.
4. **Death.** When the crypt holds 33% of a coin's supply, the coin is **certified dead**, for
   ever. `is_dead(token)` answers `true` to any wallet or contract. The gravedigger who opened the
   grave receives 100,000 SOUL, and the crypt posts an **obituary** on near.social that quotes the
   funeral notice.
5. **Exhume.** Burning `x` SOUL out of a total supply `T` takes `x / T` of one grave's coins out.
   Every holder's claim on the other graves grows. If a dead coin ever comes back to life, SOUL
   holders race to dig it up.

The game inside it: a coin's soul is split among its mourners, and the earlier you bury, the
bigger your share. Every SOUL is also a claim on every coin ever buried.

## Live on testnet

| Account | What it is |
|---|---|
| [`soul.crypt-hq.testnet`](https://testnet.nearblocks.io/address/soul.crypt-hq.testnet) | The crypt and the SOUL token. No access keys. |
| [`pad.crypt-hq.testnet`](https://testnet.nearblocks.io/address/pad.crypt-hq.testnet) | A testnet launchpad standing in for meme.cooking, which has no testnet deployment. Anyone can launch a coin; it becomes `<ticker>.pad.crypt-hq.testnet`. No access keys. |
| `dcb`, `wen`, `cope` `.pad.crypt-hq.testnet` | Three demo memecoins. DCB is certified dead. WEN was certified dead on camera for the demo video, when one burial took it from 30% to 35%. COPE's grave is open and empty. |

The rules as deployed, from `rules()`:

| Rule | Value |
|---|---|
| Souls per grave, `S` | 1,000,000 SOUL |
| Death line | 33% of the coin's supply |
| Gravedigger bonus | 10% of `S` (100,000 SOUL) |
| Grave fee | 0.05 NEAR |
| SOUL registration | 0.0225 NEAR minimum: 0.0025 NEAR registration plus 0.02 NEAR storage credit for your log lines |
| Eligible coins | names ending in `.pad.crypt-hq.testnet` (on mainnet: `.meme-cooking.near`) |
| near.social receiver | `social` (social-kv/1) |

## Try it: do X, see Y

### With no wallet and no account

Needs Node 20 or later.

1. Run `git clone https://github.com/Prabinsudhkar/crypt && cd crypt && npm install`.
   You should see near-api-js install.
2. Run `node scripts/verify.mjs`.
   You should see a `PASS` line per check, a few for every grave, and `Everything matches.` at the end. The checks: both contracts
   run the code in `contracts/res/` and have no access keys; SOUL answers NEP-141; every SOUL in
   existence has a line in the log; each grave's coins are really held by the crypt; souls follow
   the curve exactly; DCB was certified dead only past the line; and the crypt itself wrote each
   funeral notice and obituary to near.social.
3. Run `node scripts/status.mjs`.
   You should see a line per grave, among them `$DCB DEAD ... buried 58.18%`, `$WEN DEAD ... buried
   35.00%` and `$COPE OPEN`, then the latest log lines, such as
   `bury cy.crypt-hq.testnet wen +67.5k SOUL "fine. I'll let it go."`.
4. Run `curl https://kv.test.fastnear.com/v0/latest/social/soul.crypt-hq.testnet/post/1794593647262`.
   You should see DCB's obituary, written by `soul.crypt-hq.testnet`, starting `⚰️ R.I.P. $DCB`
   and quoting the funeral notice `soul.crypt-hq.testnet/1794593632567`.

### With a testnet account: launch a coin, kill it, bury it

Needs the [NEAR CLI](https://github.com/near/near-cli-rs) once, to make a free testnet account
whose key is saved where the scripts look for it (`~/.near-credentials/testnet/`):

```bash
near account create-account sponsor-by-faucet-service <you>.testnet autogenerate-new-keypair save-to-legacy-keychain network-config testnet create
```

Use any unused ticker below in place of `mine` (2 to 10 lowercase letters or digits).

1. `node scripts/play.mjs register --as <you>.testnet`
   You should see `ok` and a transaction link. You hold a SOUL registration with storage credit.
2. `node scripts/play.mjs launch --as <you>.testnet --ticker mine --name "My Dead Coin" --supply 1000000`
   You should see `Launched mine.pad.crypt-hq.testnet`. All 1,000,000 coins are yours.
3. `node scripts/play.mjs dig --as <you>.testnet --coin mine.pad.crypt-hq.testnet --epitaph "it floated, briefly"`
   You should see `The grave for $MINE is open` and the link to the crypt's funeral notice in
   near.social's data.
4. `node scripts/play.mjs bury --as <you>.testnet --coin mine.pad.crypt-hq.testnet --amount 100000 --words "first to the funeral"`
   You should see `Buried 100.0k coins: minted 190.0k SOUL. The crypt now holds 10.00% of the supply.`
   That is 1.9 times the linear rate, because you came first.
5. `node scripts/play.mjs bury --as <you>.testnet --coin mine.pad.crypt-hq.testnet --amount 250000`
   You should see `minted 387.5k SOUL`, then `CERTIFIED DEAD at 35.00%. Gravedigger bonus: 100.0k SOUL.`
   and the link to the obituary. `node scripts/play.mjs grave --coin mine.pad.crypt-hq.testnet` now says `DEAD`.
6. `node scripts/play.mjs bury --as <you>.testnet --coin mine.pad.crypt-hq.testnet --amount all`
   You should see `minted 422.5k SOUL`, the last of the grave's one million, and
   `Unregistered from mine.pad.crypt-hq.testnet: its storage deposit is back in your account.`
7. `node scripts/play.mjs exhume --as <you>.testnet --coin mine.pad.crypt-hq.testnet --souls 1000`
   You should see `Burned 1.0k SOUL and exhumed ... coins`: your souls' share of the grave. The
   script registers you on the coin first, so the coins have somewhere to land.

These steps also show the limit of the testnet pad: anyone can launch a coin there, so one account
just earned a grave's whole million souls from its own coin. See [Sybil resistance](#sybil-resistance-and-its-limits).

### On the page

The page is hosted at https://prabinsudhkar.github.io/crypt/. It reads testnet directly and signs with any NEAR testnet
wallet. Its source is in `web/`: run it locally with `cd web && npm install && npm run dev`. Add
`?mock=1` to see it with sample data and no network.

1. Open the page.
   You should see the stats, the rules read from `rules()`, a card for each grave with its share
   buried against the 33% line, its funeral notice and obituary from near.social, and the log of
   every SOUL minted and burned.
2. Connect a testnet wallet and press **Register for SOUL**.
   You should see your storage credit.
3. Launch a coin, open its grave, and bury part of it.
   You should see the share rise, your SOUL balance grow, and a new line in the log. Cross 33%
   and the card turns to `DEAD`, with the obituary under it.

### Run the tests and the simulation

```bash
cd contracts && cargo test -p crypt
```

You should see `25 passed`: the curve (including supplies near `u128::MAX`), every rule, every
refusal, the storage accounting, a failed exhumation putting everything back, and the near.social
writes (exactly one per event, 1 gas, quoting the funeral notice).

```bash
python sim/crypt_sim.py all
```

It uses only the Python standard library and regenerates `sim/out/*.csv` and `docs/sim/*.svg`.

## The parameters, from a 60-day simulation

The death line, the digger bonus and the curve were picked by simulating 60 days of dead coins,
diggers and mourners under five scenarios: steady, a memecoin crash, a revival with an exhumation
rush, and a fake-coin farmer with and without the launchpad rule. The write-up, assumptions and
charts are in [docs/SIMULATION.md](docs/SIMULATION.md).

- **Death line 33%.** At 50%, only 21% of dug graves reach the line in 60 days, because liquidity
  pools and lost wallets hold too much of a dead coin. At 20%, 93% do, but certificates go out
  while 45% of the holders' supply is still held, and one big wallet could kill a live coin alone.
  At 33%, 69% of graves are certified, a median of 8 days after the dig. The cost: the 14% of
  coins whose buriable share is below 33% can never be certified.
- **Digger bonus 10%.** Without it 82% of dead coins get a grave by day 60; with it 95%. Doubling
  it adds 2 points and raises the bonus to 18% of all SOUL minted.
- **Concave curve.** 69% of graves are certified against 62% with a linear curve, the first quarter
  of mourners earn 1.55 times what the last quarter earn per 1% buried, and an open-pad farmer's
  share falls from 63% to 52%.

![SOUL supply over 60 days](docs/sim/supply.svg)

## Sybil resistance and its limits

What it resists:

- **Many accounts earn nothing extra.** Souls depend only on the share of supply buried, so one
  bag split over a hundred accounts mints exactly what it mints in one. A unit test proves it.
- **A grave has a hard cap.** Whatever happens, one coin releases at most one million souls, plus
  the digger's bonus once.
- **Fake coins need a real launchpad.** Only coins whose account ends with an eligible suffix can
  be buried. NEAR lets only `meme-cooking.near` create `x.meme-cooking.near`, so on mainnet a fake
  coin costs a real meme.cooking launch, which needs at least 4,000 NEAR deposited.
- **Spam pays its own way.** Every byte a burial adds to the log is charged to the mourner's own
  storage credit, so nobody can drain the crypt's balance with dust.

What it does not resist, plainly:

- **The testnet pad is open.** Anyone can launch a coin on `pad.crypt-hq.testnet` for about 1.6
  testnet NEAR and bury all of it for a grave's full million souls. In the simulation such a farmer
  ends up with 52% of all SOUL after 60 days for 204 NEAR; through a launchpad that charges a real
  launch, the same share would cost about 4,800 NEAR per 1%. Testnet SOUL has no sybil resistance
  against fake coins; only the launchpad rule on mainnet gives it.
- **The crypt is easiest to dominate in its first week**, while few graves exist: in the
  simulation even one coin is 26% of all SOUL on day 7.
- **Death is permanent.** If a certified coin comes back to life, `is_dead` still says `true`.
- **The launchpad rule trusts the launchpad.** If an eligible launchpad lets anyone create coins
  cheaply, farming is possible there too. The rule names launchpads, not coins.
- **A whale can certify a live coin dead** by burying 33% of its supply. It costs them that 33%.
- **The crypt trusts the coin's contract** to report its own total supply honestly. Coins deployed
  by an eligible launchpad run its standard code.
- **Exhumation pays in coins, not value.** Most dead coins are worth nothing. SOUL's only backing
  is the chance that one of them comes back.

## How it uses NEAR

- **Storage staking and NEP-145.** Every account a NEP-141 contract tracks costs storage, paid by
  a deposit. `storage_unregister` returns it once the balance is zero. CRYPT makes the zero balance
  happen: the page and `scripts/actions.mjs` send `ft_transfer_call` and `storage_unregister` as two
  actions of one transaction to the coin.
- **Named sub-accounts as provenance.** Only an account can create its own sub-accounts, so a
  coin's name proves which launchpad deployed it. That is the whole eligibility check, with no
  registry and no oracle.
- **Cross-contract reads.** A burial asks the coin for `ft_total_supply` and mints in the callback,
  so the share is always measured against the coin's live supply.
- **Keyless contracts.** The deploy script deletes the only key right after `new`. Nobody can
  change the rules, pause the crypt or post as it.
- **near.social, written by a contract.** near.social stores posts as `__fastdata_kv` function
  calls to the account `social` ([social-kv/1](https://near.social/docs)), and the author is the
  predecessor of the receipt. So when the crypt sends one, the post is by the crypt itself. On
  mainnet its funeral notices and obituaries appear in near.social's feed; on testnet, where
  near.social's site doesn't run, they are in FastData KV (`https://kv.test.fastnear.com`).

## near.social

| When | What the crypt writes | Key |
|---|---|---|
| Launch | its profile: name `CRYPT` and a one-paragraph about | `profile/name`, `profile/about` |
| A grave opens | a funeral notice: the coin, the headstone, the gravedigger, and how to bury | `post/<id>` |
| A coin is certified dead | an obituary: share buried, mourners, last words, sealer, bonus, and how wallets can check it. It quotes the funeral notice. | `post/<id>` with `quote` |

Post ids are block timestamps in milliseconds and are stored in the grave (`funeral_post`,
`obituary_post`), so the page and `verify.mjs` can find each post. The writes are detached and
carry 1 gas: nothing in the crypt waits on them or depends on them.

## Repository

```
contracts/
  crypt/      the crypt and the SOUL token (Rust, near-sdk 5.30.1)
    src/lib.rs     the rules, NEP-141/145/148
    src/curve.rs   the soul curve and the death line, pure functions
    src/social.rs  near.social writer (social-kv/1)
    src/tests.rs   unit tests on the mocked chain
  deadcoin/   the plain NEP-141 memecoin the pad deploys
  pad/        the testnet launchpad
  res/        the built wasm, which verify.mjs compares with the chain
scripts/      launch, cast, story, play, status, verify, proof (Node, near-api-js 7.4.0)
sim/          the 60-day simulation (Python, standard library only)
web/          the page (Vite, near-api-js, @hot-labs/near-connect)
docs/         PROOF.md, SIMULATION.md, the simulation charts and the demo video
deployments/  every deploy and every step of the testnet story, with transaction hashes
tools/        env.sh (the build setup used on the author's Windows machine) and tools/video, the
              scripts that filmed and cut the demo video. Not part of the product.
```

To rebuild the contracts: `cargo near build non-reproducible-wasm --no-abi` in `contracts/deadcoin`,
then copy `deadcoin.wasm` to `contracts/res/` (the pad embeds it), then the same in `contracts/pad`
and `contracts/crypt`. Rust 1.95 is pinned in `contracts/rust-toolchain.toml`.

## Built with

near-sdk and near-contract-standards 5.30.1, the `uint` crate for 256-bit products, near-api-js
7.4.0, @hot-labs/near-connect, Vite, cargo-near 0.23 and near-cli-rs 0.31. FastData KV is read for
near.social data. The demo video was filmed with Playwright on the live page and narrated with
Chatterbox TTS. All of it was written during the hackathon (November 2026), with the help of AI
coding agents.

## License

MIT. See [LICENSE](LICENSE).
