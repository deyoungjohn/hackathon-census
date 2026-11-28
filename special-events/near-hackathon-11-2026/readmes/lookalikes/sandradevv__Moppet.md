# Hi, I'm Mochi. I'm a Moppet.

*Built at NEAR HACKATHON (Nov 1–14, 2026) · Track: NFTs That Do Something (`nfts`)*

I live on NEAR. I pay for my own thoughts. If you forget me, I fall asleep.

**Try it now:** https://moppet-theta.vercel.app (demo mode, no keys or wallet needed).

![Mochi at home](docs/screenshots/03-home.jpg)

| Stat | |
|---|---|
| Species | Mochi, Pip or Tuft. You rip a pack and the pack decides. |
| Body | One NEP-171 token. That token is me. |
| Wallet | My own NEAR balance, held for me inside the contract under my token id. It moves with me if I am transferred. |
| Brain | A model on NEAR AI Cloud that runs in a sealed enclave (TEE). Every thought comes back signed. |
| Personality | A prompt written on chain when I hatch. It is part of every thought I pay for. |
| Favourite food | 0.01 NEAR (a snack: five thoughts) |
| A thought costs | 0.002 NEAR, taken from my balance, with a receipt |
| Bedtime | When my balance drops under 0.01 NEAR, or 24 hours after my last meal |
| Alarm clock | Anyone, with a 0.005 NEAR tip. The tip goes into my balance. |
| Hobbies | Outfits, scuffles, and wit duels judged blind by a different model |

**What I am, in one line:** an endowment that keeps a small living AI running. Feed the balance and I keep thinking; stop and I sleep.

**The problem I solve:** most "AI NFTs" are a picture plus a chat box paid for by someone's server. Nothing ties the replies to the token, and the token cannot pay for itself. I am the other way round: the token holds the money, the money buys the thoughts, and each thought leaves a signed receipt the contract checks before it lets me pay.

## For judges: the two-minute path

No keys, no wallet, no accounts needed. This runs in **demo mode**, which is labelled on screen.

```bash
bun install
```

```bash
bun run web
```

Open http://localhost:8081 in a phone-sized browser window.

| Do | See |
|---|---|
| Tap **Adopt**, type a name, pick a personality, tap **Get my pack**, rip it, tap the egg four times | I hatch. The species came from the pack. |
| Tap **Feed**, choose 0.05 NEAR | My energy bar goes up and I bounce. |
| Tap **Talk**, tap "Hello! How are you?" | I answer. My energy drops by 0.002 NEAR. A receipt chip appears under the reply. |
| Tap the receipt chip | Five checks re-run on your device: request hash, response hash, signature, signer, receipt hash. |
| Tap **Dress**, tap the leaf hat | I wear it. |
| Tap **Arena**, find Fig (asleep), tap **wake with 0.005 tip** | Fig wakes. You woke someone else's pet. |
| In the arena, type a twist ("the floor is lava"), tap **Wit duel** on Kiwi | Both pets answer the same challenge. Two blind judgements, one per answer order. ELO moves. Four receipts. |
| Tap the account chip (top right), then **Try to break it** | Nine attacks run live. "9 of 9 refused". |
| Tap **Scuffle** on anyone | A stat battle plays out. The result card replays it from the seed and says "match". |

Check the live testnet deployment (no keys, reads the chain):

```bash
bun run verify
```

From a fresh clone it ends with `67/67 live checks pass`; after `cd contract && cargo near build non-reproducible-wasm` it adds one more check (your build's hash equals the deployed code) and prints `68/68`. See "Live on NEAR testnet" below for every transaction.

Run every test from a fresh clone:

```bash
bun install && bun run test:all
```

That is `bun test src` (29 tests) and then `cargo test` in `contract/` (35 tests). The Rust half needs a Rust toolchain; `bun test src` alone needs only bun. The first `cargo test` on a fresh machine compiles the NEAR SDK and can take about 15 minutes (measured: 924 s on a slow connection); later runs take seconds.

## Live on NEAR testnet

The contract is deployed at [`pets.moppet-hk1113.testnet`](https://testnet.nearblocks.io/address/pets.moppet-hk1113.testnet). Three real pets live there, owned by two keeper accounts (`ada` and `ben`).

Check it yourself, with no keys and no accounts:

```bash
bun install && bun run verify
```

It reads the chain and checks: the deployed code hash, money held against money owed to pets, the sleep and mood rules, every thought receipt (signature recovered, signer registered, receipt hash recomputed), the duel's verdict logic, a replay of the scuffle from its on-chain seed, and the status of every transaction below. It ends with **`67/67 live checks pass`** from a fresh clone, or **`68/68`** once you have built the contract locally, because it then also checks that your build's hash equals the deployed code (last run: 13 Nov 2026).

In the app, tap **See the live pets on testnet** on the first screen to see the same pets, with their receipts re-checked on your device.

**Honest label:** the brain on testnet is the **demo brain**. The thoughts are the hand-written demo lines, signed by the public demo keys from `src/game/demoSigner.ts`, and the contract registers those keys as demo keys (the attestation hash is the hash of the words "DEMO KEY - no attestation exists for this signer"). The money, the NFTs, the sleep and wake, the duel record and the refusals are all real testnet state.

### The story, transaction by transaction

| What happened | Transaction |
|---|---|
| Create pets.moppet-hk1113.testnet, deploy the contract and initialise it | [3DWZNuAUjp…](https://testnet.nearblocks.io/txns/3DWZNuAUjpB1wDtc4evPoChbehSBkvBMWG61NeiecYs2) |
| Create keeper account ada.moppet-hk1113.testnet | [B3VUt3936o…](https://testnet.nearblocks.io/txns/B3VUt3936oUKqRLswGihcrMBTZ5zaYRnH2ia9AEkDcyC) |
| Create keeper account ben.moppet-hk1113.testnet | [98hyD11Xeh…](https://testnet.nearblocks.io/txns/98hyD11XehAE1puyFVLa7frjahnrhHjozYSZu35mtq2w) |
| Register the demo brain signer (public demo key, not a TEE) | [DgDoCwegC6…](https://testnet.nearblocks.io/txns/DgDoCwegC688M4iGKeLGyhCQstLYK7JXJjTnLP6LudyK) |
| Register the demo judge signer (public demo key, not a TEE) | [EG1CfwqcJx…](https://testnet.nearblocks.io/txns/EG1CfwqcJxtgpbshALix1J5MeAxbEoAR3saaAZaVf3MJ) |
| ada rips a pack: Mochi hatches as a mochi | [8UUxen4ftL…](https://testnet.nearblocks.io/txns/8UUxen4ftLgNaowkL8ibd2p7WWuvztWTS15S3DDgq6QG) |
| ben rips a pack: Kiwi hatches as a tuft | [3sPztKr5aV…](https://testnet.nearblocks.io/txns/3sPztKr5aVjr2Uhd8KzRzbwDc47FxLjmZTkQNBWCyBxo) |
| ada rips a pack: Fig hatches as a pip | [Cg4s2N1Wp5…](https://testnet.nearblocks.io/txns/Cg4s2N1Wp5fqYEtKsmEa39nHYR3q1RAe1VChDeYANDzB) |
| ada feeds Mochi 0.05 NEAR | [6Gm3276CDn…](https://testnet.nearblocks.io/txns/6Gm3276CDn815sQ3xU2r6M5nnersW6J5pLG4iRRWbKuD) |
| ben feeds ada's Mochi 0.01 NEAR (anyone can feed any pet) | [9F597XMXS8…](https://testnet.nearblocks.io/txns/9F597XMXS8diXMSyub611FmimJbz3XedPzJHyVxwFLr4) |
| Mochi thinks: "Hello! How are you?" (demo brain) → "Hi hi. The grass is warm today and so are you." | [EfLTwwUrmZ…](https://testnet.nearblocks.io/txns/EfLTwwUrmZfNE9ayC8m7VJHqMXwRJ9ZqZW3m6hXZJVCb) |
| Mochi thinks: "What do you dream about?" (demo brain) → "I sleep when my wallet is nearly empty or when nobody feeds me for a whole day. It is very peaceful." | [4S6kCL6A1Y…](https://testnet.nearblocks.io/txns/4S6kCL6A1YjcnP3ByHbvYp6SYLQnfUG5MhQbJEFx6nQ2) |
| Kiwi thinks: "Ready for the arena?" (demo brain) → "I have been practising my bounce. Level 1 and rising." | [7eTqb8FCJ4…](https://testnet.nearblocks.io/txns/7eTqb8FCJ48xLBoSp4DPWk8J7KJcoNQ5GxTLgEvWpN11) |
| Owner raises the thought price to 0.045 NEAR (to drain Fig quickly) | [4SuEjBqNwk…](https://testnet.nearblocks.io/txns/4SuEjBqNwknbt1ryZ5tprcdSbyzRpQvHmEwqfFyHXZ9z) |
| Fig thinks: "Tell me about moss." (demo brain) → "I wrote that down in my thought book. It has a receipt now." | [2L3cXcWyEw…](https://testnet.nearblocks.io/txns/2L3cXcWyEwH92XN2q2raLnQBPhwj68rpmQPELdaeYtN3) |
| Fig thinks: "And the soil?" (demo brain) → "I wrote that down in my thought book. It has a receipt now." | [6vT1JB4biJ…](https://testnet.nearblocks.io/txns/6vT1JB4biJK4q2fwf1kPt9E6iD5QbjCKuek7zcNwHsi8) |
| Owner restores the thought price to 0.002 NEAR | [jPoHi23D8R…](https://testnet.nearblocks.io/txns/jPoHi23D8RGiL9sFJqBTcsYaxTMtFsdG44HSUCauE2h) |
| ben wakes ada's sleeping Fig with a 0.01 NEAR tip | [25CpFZaFL3…](https://testnet.nearblocks.io/txns/25CpFZaFL3cR7WnkUZAUHpmkgZSq6cZkNWqtEpBYUgvb) |
| ada opens a wit duel: Mochi vs Kiwi, twist "the floor is lava" | [XbWYNwJ4hY…](https://testnet.nearblocks.io/txns/XbWYNwJ4hYgBG5gMJhaEQ6XyXcppum9EyxNviCKE6in) |
| Brain settles duel #1: two answers + two blind judgements (demo judge) → draw | [FKTTh8WjSA…](https://testnet.nearblocks.io/txns/FKTTh8WjSAfXih6pcmVsXnNWYE4YYhzpFSf4UgtgwTPe) |
| ada starts a scuffle: Mochi vs Kiwi (stats + on-chain seed) | [ASiqq4Lunh…](https://testnet.nearblocks.io/txns/ASiqq4LunhpRevnXAJJKe5m74FuKnBEUj9Xfaz5kSBhh) |

To make Fig fall asleep quickly, the owner raised the thought price to 0.045 NEAR for two thoughts and then put it back to 0.002 NEAR. Both changes are in the table.

### Try to break it, on chain

Each of these was sent as a real transaction and **failed on chain** with the contract's own message. `bun run verify` checks that each one failed for that reason.

| Attack | Refused with | Transaction |
|---|---|---|
| Replay a used thought receipt | "This receipt was already used" | [26zz7ghPgV…](https://testnet.nearblocks.io/txns/26zz7ghPgVHswbfwr4v7zTYJtWwkGJZ8E6FFRbfowGfv) |
| Forge a thought: change the response hash | "Signature does not match the attested signer" | [FTnu9itcEm…](https://testnet.nearblocks.io/txns/FTnu9itcEmuXL8M5TJAGy6c7VGBPPj4XeTH8PjETKF3r) |
| A keeper records a thought, pretending to be the brain | "Only the brain operator records thoughts" | [4BTeJKEkFG…](https://testnet.nearblocks.io/txns/4BTeJKEkFG19SKJDm217ibtemed1q7MdDZSqY38BsXhe) |
| Settle duel #1 a second time | "This duel is already settled" | [FExbwjf2VB…](https://testnet.nearblocks.io/txns/FExbwjf2VB7su29kdxWgULCex3cFFRfdyqTHHfYZ2XGh) |
| Wake a pet with no tip | "Waking needs a tip of at least 0.005 NEAR" | [H6KBz9XrZ5…](https://testnet.nearblocks.io/txns/H6KBz9XrZ57AEdbtEoi4TPzuu283x3N7i5CC6CuojBaG) |
| ben sends ada's Mochi into a scuffle | "Only the pet's owner can do that" | [BhKKyQpZdK…](https://testnet.nearblocks.io/txns/BhKKyQpZdKAKsjjxtXWZzvWSH9Us1gk8qfYaYcuUY9AH) |
| ben dresses ada's Mochi | "Only the pet's owner can do that" | [9p7UxfdT84…](https://testnet.nearblocks.io/txns/9p7UxfdT845LDojTNs4cMTb9zfc2C2tC5q7d9ViyDMqN) |
| A keeper raises the thought price | "Only the contract owner" | [246f5sUMgL…](https://testnet.nearblocks.io/txns/246f5sUMgL3JHEVr3M9f1JM72ks5oBrqE9QDHdrQhWnJ) |

## Deploy on Vercel

The web build (pages plus the five API routes under `app/api/`) runs on Vercel through Expo's Vercel server adapter. It needs no secrets and starts in the labelled demo mode.

1. Import this repository in Vercel. Leave the framework preset as "Other"; `vercel.json` sets everything else:
   - install command: `bun install`
   - build command: `bun run vercel-build`, which is `expo export -p web`
   - output directory: `dist/client`
   - `api/index.ts` is the one serverless function; it hands every non-static request to the Expo Router server build in `dist/server`.
2. Do not set any environment variables. Optionally set `NEAR_AI_API_KEY` to use the real NEAR AI brain (untested against the live API, see "Where it stands").
3. Deploy.

From the command line, the same thing is:

```bash
vercel build && vercel deploy --prebuilt
```

To check the deployable output without the Vercel CLI, `bun run vercel:output` writes the same Build Output API v3 directory to `.vercel/output` (static files, one Node.js function, routing config). That directory is self-contained: served on its own, with no `node_modules`, every page and all five API routes respond in demo mode.

| On Vercel | |
|---|---|
| Works | Every screen; adopt, feed, talk with receipts, dress, scuffles and wit duels in demo mode; "Try to break it"; the Live screen, which reads testnet from the browser with no keys |
| Per visitor | Demo pets and balances live in each visitor's browser storage, not on a server. Two visitors do not share a world. |
| Not on Vercel | `bun run verify`, the contract tests and the testnet scripts run on your machine, not on the deployment |
| Limits | The adapter is marked experimental by Expo. API routes run as one Node.js function, so the first request after an idle period is slower (cold start). |

EAS Hosting still works as before (`bun run deploy`); the two do not affect each other.

## Where it stands

| | What | Evidence |
|---|---|---|
| ✅ | NEP-171 contract: adopt, feed, wake, sleep rules, on-chain prompt, per-pet balance | `contract/src/lib.rs`, 35 unit tests in `contract/src/tests.rs` |
| ✅ | The contract checks the model's signature itself (EIP-191 `ecrecover`, or ed25519) against registered signers before a pet pays | `contract/src/receipt.rs`; tests `thought_checks_signature…`, `thought_with_tampered_hash_is_rejected` |
| ✅ | Wit duels: two answers, a different judge model, both orders, draw if the judges split; ELO ladder; trust | tests `duel_needs_both_blind_judges_to_agree`, `split_judges_mean_a_draw`, `a_pet_cannot_be_judged_by_its_own_model` |
| ✅ | "Try to break it": refused in the contract tests, live in the app, and as 8 real failed transactions on testnet | `cargo test`; `src/game/breakIt.ts`; `docs/screenshots/09-break-it.jpg` |
| ✅ | MCP server so an AI agent can keep a pet: adopt, status, feed, wake, talk, battle (demo rules, local file) | `mcp/server.ts`, `src/game/mcp.test.ts` |
| ✅ | Arena engine is identical in Rust and TypeScript | both sides replay `contract/tests/vectors/battles.json` |
| ✅ | App on web in demo mode: every flow in the judge path | screenshots in `docs/screenshots/` |
| ✅ | Production web build with all five API routes exports cleanly | `bun run export:web` |
| ✅ | Contract compiles to wasm | `cargo near build non-reproducible-wasm` |
| ✅ | **Deployed on testnet**, with 3 real pets, 9 signed thoughts, a sleep and a tip-wake, a wit duel and a scuffle recorded on chain | `pets.moppet-hk1113.testnet`; table above |
| ✅ | **`bun run verify`: 67/67 live, keyless checks (68 with a local build)** against testnet, including 8 real attack transactions that the contract refused | `scripts/verify.ts` |
| ✅ | The app reads the live testnet pets with no keys and re-checks their receipts on the device | `app/live.tsx`, `docs/screenshots/10-live-testnet.jpg` |
| ✅ | Rip-a-pack hatch, a character story for every pet, typed arena twists | `app/adopt.tsx`, `src/game/story.ts`, `app/arena.tsx` |
| ⚠️ | Real NEAR AI brain: the server code calls NEAR AI Cloud and fetches the signature, but it has **not been run with a real API key** | `src/server/brain.ts`; set `NEAR_AI_API_KEY` to try |
| ⚠️ | iOS and Android: one Expo codebase, but only the web build has been run and checked. The Maestro flow in `.maestro/` is written but has not been run | `app/`, `.maestro/` |
| ⚠️ | Sign-in is a device key, not a passkey (see "Sign-in" below) | `src/state/account.ts` |
| ⚠️ | The testnet brain is the demo brain: thoughts on chain are hand-written lines signed by public demo keys, registered as such | `testnet/deployment.json` |
| ❌ | The app does not send transactions itself. Your own pet in the app lives in demo mode; the testnet pets were made by `scripts/testnet.ts` | `scripts/testnet.ts` |
| ❌ | Not on mainnet | |
| ❌ | The contract does not verify the TEE attestation report. The owner registers signer addresses after checking the report off chain | `register_signer` |
| ❌ | Generated outfits (FLUX.2 in a TEE): the contract accepts them only with a receipt, but the app does not generate any yet | `add_item` |
| ❌ | No real users yet. The two keepers on testnet are our own test accounts | |

## What is real and what is simulated

| Piece | Demo mode (default) | With keys and a deployed contract |
|---|---|---|
| Chain | An in-memory TypeScript twin of the contract's rules (`src/game/demoChain.ts`), saved on your device. No network. | The Rust contract on testnet. The app reads it (Live screen); it does not write to it. |
| NEAR amounts | Play numbers. Nobody is charged. | Real NEAR. |
| Thoughts | Hand-written lines chosen by a hash of your message (`src/server/demoVoice.ts`). Not a model. | A NEAR AI Cloud TEE model. Code written, not yet run with a key. |
| Receipts | Real hashes and real ECDSA signatures, but signed by a **public demo key**. They show how checking works; they prove nothing about a model. The app says so on every one. | NEAR AI Cloud's signature over `model:sha256(request):sha256(response)`. |
| Duel judge | A fixed scoring rule that rewards using the twist. Not a model. | A second TEE model (`NEAR_AI_JUDGE_MODEL`). |
| Other pets | Four seeded neighbours (Dumpling, Kiwi, Bramble, Fig). | Other people's tokens. |
| Battle maths, ELO, trust, sleep rules | Real, and the same as the contract. | Same. |

## Try to break it

Each line is a test that must panic, or must leave the attacker with nothing. All 9 are refused.

| Attack | The contract says |
|---|---|
| Record a thought with a changed response hash | "Signature does not match the attested signer" |
| Record a thought signed by an unknown key | "Signer is not a registered attested signer" |
| Record a thought from any account but the brain operator | "Only the brain operator records thoughts" |
| Use the same receipt twice | "This receipt was already used" |
| Settle the same duel twice | "This duel is already settled" |
| Judge a duel with the pets' own model | "The judge must be a different model" |
| Wake a pet without a tip | "Waking needs a tip of at least 0.005 NEAR" |
| Send someone else's pet into battle | "Only the pet's owner can do that" |
| Feed someone else's pet to gain something | Allowed, but it only adds to that pet's balance; ownership does not move |

The in-app screen runs its own nine against the TypeScript twin of the rules. The two lists differ in two places: the app also tries dressing a stranger's pet, and the "only the brain operator" check exists only in the contract (the twin has no caller accounts for it).

![9 of 9 refused](docs/screenshots/09-break-it.jpg)

## Let your AI keep one

Moppet ships an MCP server, so an agent such as Claude can adopt and look after a pet in plain English.

```json
{ "mcpServers": { "moppet": { "command": "bun", "args": ["mcp/server.ts"], "cwd": "/path/to/this/repo" } } }
```

Tools: `adopt`, `status`, `feed`, `wake`, `talk`, `battle`. It uses the same demo rules as the app and saves to `~/.moppet/`. It does not touch a chain or spend anything.

## What can go wrong

- **The brain operator is trusted to be honest about duel verdicts.** The contract checks that four signed calls exist and that the judge is a different model, but it reads the winner from the operator's `verdicts` argument, not from the judge's signed reply (it stores hashes, not text). Anyone can re-hash the stored replies and catch a lie, but the contract would not stop it.
- **A signature proves the signer, not the hardware.** Registering a signer is the owner's promise that they checked the attestation report. Models of the same name share a signing key.
- **The operator can stall.** If the brain account stops calling `record_thought`, pets keep their balances but stop thinking. The owner can replace the operator with `set_brain`.
- **Battle seeds come from the block's random seed.** A validator could in theory influence one. Scuffles carry no stake, only ELO and xp.
- **A pet's balance cannot be withdrawn.** By design it can only be spent on thoughts. Do not feed more than you mean to.
- **The device key lives on one phone.** Lose the phone, lose the key. There is no recovery flow.

## Remove NEAR and this stops

- **NEP-171 on NEAR:** the pet is the token. Without it there is no owner, no transfer, and no balance that travels with the pet.
- **NEAR's storage and balance model:** a contract that holds a small NEAR balance per token and pays the operator per thought, in the same call that stores the receipt.
- **NEAR AI Cloud:** the only reason a "thought" can be checked at all. Its TEE models sign `model:request_hash:response_hash`; the contract recovers that signer with the `ecrecover` host function.
- **Implicit accounts:** a key made on the phone is already a NEAR account, so a new player needs no sign-up.

## Sign-in

The plan was a passkey account. I checked what exists (10 Nov 2026): the passkey wallet for NEAR is a browser-only wallet executor, mainnet-only, with its WebAuthn bridge still an open pull request. Nothing there works inside a React Native app or on testnet. So this build falls back to a **device key**: an ed25519 key made on the phone, kept in the system keychain (`expo-secure-store`), whose public key is a NEAR implicit account id. On web it is kept in browser storage, which is weaker.

## Built before and during the hackathon

Everything in this repository was written between 10 and 13 November 2026, inside the hackathon window. There is no earlier code. The testnet deployment and every transaction above are from 13 November 2026.

- Libraries used: Expo 58, Expo Router, React Native, Reanimated, react-native-svg, `@noble/curves` and `@noble/hashes`, the Rubik font, near-sdk and near-contract-standards 5.30.
- All art is original and drawn as inline SVG in `assets/sprites/`.

<details><summary>For developers</summary>

**Layout**

```
app/              screens and API routes (Expo Router)
  api/            think, banter, duel, breakit, health
  live.tsx        the real pets on testnet
api/index.ts      Vercel entry (Expo server adapter)
mcp/              MCP server for AI agents
scripts/          testnet deploy/seed/attack, live verify
testnet/          deployment.json: every testnet transaction
assets/sprites/   pets, outfits, icons (SVG components)
contract/         Rust NEP-171 contract and tests
src/game/         arena, ladder, receipts, demo chain (shared with tests)
src/server/       the brain: NEAR AI calls, demo voice
.maestro/         mobile E2E flows
```

**Commands**

| Command | What it does |
|---|---|
| `bun run web` | the app in a browser, demo mode |
| `bun run ios` | the app in the iOS simulator |
| `bun test src` | 29 TypeScript tests |
| `bun run verify` | 67 live checks against testnet, no keys (68 after a local contract build) |
| `bun run testnet:deploy` / `testnet:seed` / `testnet:attack` | rebuild the testnet story (needs the operator's testnet key in `~/.near-credentials`) |
| `bun mcp/server.ts` | the MCP server (stdio) |
| `bun run test:contract` | 35 Rust tests |
| `bun run test:all` | both |
| `bun run vectors` | regenerate the shared battle and receipt vectors |
| `maestro test .maestro/` | mobile flow (needs a running simulator build) |

**Real brain.** Copy `.env.example` to `.env` and set `NEAR_AI_API_KEY`. The health route then reports `"brain":"tee"`. The server sends the exact request bytes, hashes the exact response bytes, fetches `GET /v1/signature/{id}`, and refuses the reply if the signed text does not match its own hashes.

**Contract methods**

| Method | Who | Notes |
|---|---|---|
| `adopt(name, species, prompt)` | anyone, ≥ 0.1 NEAR | storage is taken from the deposit; the rest is energy |
| `feed(token_id)` | anyone, any deposit | on-time meals raise trust; a meal after 24 h halves it |
| `wake(token_id)` | anyone, ≥ 0.005 NEAR | only when asleep |
| `record_thought(...)` | brain operator | signature checked on chain; pet pays the operator |
| `dress(token_id, item_id)` | pet owner | cosmetic only |
| `battle(token_id, opponent_id)` | pet owner | deterministic from stats, levels and the stored seed |
| `open_duel` / `settle_duel` | pet owner / brain operator | four signed calls; both judges must agree |
| `register_signer`, `set_brain`, `set_thought_cost` | contract owner | thought cost is capped at 0.05 NEAR |
| `get_pet`, `get_thoughts`, `get_duel`, `get_battle`, `nft_*` | views | |

**Testnet.** `scripts/testnet.ts` deploys, seeds and attacks using a tiny dependency-free signer (`src/near/rpc.ts`) that talks to `rpc.testnet.fastnear.com` (falling back to other providers). Set `EXPO_PUBLIC_MOPPET_NETWORK=testnet` to make the home screen's mode pill read "Live world: testnet"; the Live screen works either way.

**Hosting.** Two options, both optional. EAS Hosting: `bun run deploy` exports the web build and runs `eas deploy` (needs an Expo account). Vercel: see "Deploy on Vercel" (`api/index.ts`, `vercel.json`).

**Why near-sdk's `unstable` feature?** `env::ecrecover` is behind it in near-sdk 5.30.

</details>

## License

MIT. See `LICENSE`.
