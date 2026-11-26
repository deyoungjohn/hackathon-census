# CastleChess

CastleChess is a Seeker-optimized local hot-seat chess prototype with simulated Siege spells, mana, captured-piece sacrifice, and $ROOK burn accounting. The UI uses the supplied CastleDAO crest and exposes a stable `GameGateway` boundary for a later MagicBlock adapter.

## Local development

```bash
pnpm install --ignore-scripts
pnpm dev
```

Open `http://localhost:3000`.

## Verification

```bash
pnpm test
pnpm lint
pnpm build
```

The current milestone is a simulation. It connects no wallet, deploys no program, and performs no token operations. See [`CASTLE_ARCHITECTURE.md`](./CASTLE_ARCHITECTURE.md) for the production Solana and MagicBlock design.
