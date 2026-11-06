# Corpus — Mag 7 · Stocklana entry

**A seven-stock basket whose manager gave up the power to rug you — on chain, where anyone can check.**

Live: [solcorpus.xyz/stocklana](https://solcorpus.xyz/stocklana) · the vault: [Mag 7](https://solcorpus.xyz/quants/Dzuo8qSiMH5KjoVhqj9gd1g7PbB9FotqhgrLEYj3qUZT) · the loop: [solcorpus.xyz/start](https://solcorpus.xyz/start) · Farcaster: [mini.solcorpus.xyz](https://mini.solcorpus.xyz)

Films: [the technical walk (2:18)](https://solcorpus.xyz/film/stocklana-technical) · [the deep dive (3:29)](https://solcorpus.xyz/film/corpus-deep-dive)

This repository is the evidence for the entry and the code that made it — the part of Corpus a judge needs to check the claims. The product's full source (the site, the mini app, the seat collection, the automation) is not published here.

## What is in it

| path | what |
|---|---|
| [`hackathon/SUBMISSION.md`](hackathon/SUBMISSION.md) | the submission, with every step's signature |
| [`hackathon/JOURNAL.md`](hackathon/JOURNAL.md) | the working journal: every step, time, signature, and Findings #1–#20 as they happened |
| [`hackathon/LEDGER.md`](hackathon/LEDGER.md) · [`ledger.csv`](hackathon/ledger.csv) | every transaction the walk's wallet touched, rebuilt from the chain — signature, block time, fee, SOL before/after, token deltas, purpose |
| [`hackathon/purposes.json`](hackathon/purposes.json) | the purpose written for each signature as the step happened |
| [`hackathon/basket.json`](hackathon/basket.json) | the seven xStocks: mint, Raydium USDC pool, weight, pool depth on the day |
| [`hackathon/evidence/`](hackathon/evidence/) | the keeper's own logs for the two auctions (17 and 18 September) |
| [`tools/keeper.mjs`](tools/keeper.mjs) | the keeper: posts prices (with the tick arrays the SDK omits), runs the auction, fills its own legs as atomic flash swaps through Jupiter, claims the bounty |
| [`lib/vault-raw.mjs`](lib/vault-raw.mjs) | reads a vault's permission bits and composition straight off the account, no SDK |
| [`lib/stocklana.mjs`](lib/stocklana.mjs) | the data behind the live page: entries, cost table, limits |
| `hackathon/*.mjs` | the probes and simulations from the walk (price simulation with tick arrays, tick-array coverage, the dust position, Pyth freshness, pool age) |

## Rebuild the ledger yourself

```
node hackathon/ledger.mjs 9YiGcJN4DMoQoWBSs51vUpFMBsPeKLWrFnDhah5bocFL
```

reads every signature on the wallet from the chain and writes `LEDGER.md` and `ledger.csv`. Anyone with the address can produce the same table; that is the point.

## Keys

No key material is in this repository. The scripts read signers from the macOS Keychain by service name and never print them. The RPC is read the same way; set `SOLANA_RPC` to use your own.

## Addresses

- Vault `Dzuo8qSiMH5KjoVhqj9gd1g7PbB9FotqhgrLEYj3qUZT` · MAG7 mint `3yej5SrC6vr5rLVvYPVBs2fo33zSsU4nHNyRHYTu9zUx`
- The walk's wallet `9YiGcJN4DMoQoWBSs51vUpFMBsPeKLWrFnDhah5bocFL`
- Symmetry program `BASKT7aKd8n7ibpUbwLP3Wiyxyi3yoiXsxBk4Hpumate` · Quants collection `4PgcSUpyjyYPEde911nNaZtNS9stTmwCK4aATqd69vtk`
