# Brawl Street — Monad Testnet build

A 3D platform fighter that runs in a browser tab, with on-chain parimutuel settlement.
Built for the Monad Metropolis hackathon.

**Play:** https://locust12.github.io/brawl-street-monad/

## Contracts (Monad Testnet, chain 10143)

| | |
|---|---|
| RektArena | `0x4A8f0c0542ae7782B5935381145E74Ca8b36BE29` |
| BrawlEscrow | `0x09a642ec4Ab5a913C405340b9571701983Ce801D` |
| USDG (test) | `0x552332d17c53df4f5C91e41fb2B50fd4650953F0` |
| REKT (test) | `0xC06c517641AE37E0FF0A6E46f5a407909bb67Ac0` |

Both test tokens expose a public `faucet()` that drips once an hour per address, so anyone can fund
themselves and settle a round without asking us for tokens. The arena cut is set to 0 bps.

## Why the fight can be settled on-chain

The fight simulation is deterministic and seeded: the same seed and the same inputs produce the same
fight, frame for frame. So a result is independently checkable — re-run the seed and compare, rather
than trusting an operator. All 1,092 arena matchups replay identically under V8 and JavaScriptCore:
same winner, same frame count, same path hash.

Game source and the contracts: https://github.com/locust12/brawl-street
