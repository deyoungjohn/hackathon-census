# OMEN Android builds

Direct downloads of the OMEN Android app (APK). Each release lists its SHA-256.

Install: download the APK on an Android phone (Android 10+), open it, allow installs from your browser if asked, then open OMEN and sign in.

Site: https://www.getomen.xyz

## For reviewers

OMEN is a Solana trading app for the phone, built for the Solana Mobile Seeker and any Android phone: buy and sell tokens, tokenized stocks and leveraged tokens, auto-compound the dividends that Stonk tokens and tokenized stocks pay, and ask an on-device research agent what is moving and why.

**Where the code is.** Two repositories: `omen-mobile` (React Native, Expo SDK 57, Privy embedded wallets, Mobile Wallet Adapter) and `omen-landing` (Next.js on Vercel: the site plus the app's one backend, `/api/mobile`, with Supabase). Both are private; reviewers get read access on request from the founder, [@heisenburgirrs](https://x.com/heisenburgirrs). Each repo's README has build and run instructions and a "For reviewers" map of the docs below.

**What to read for each question.**

| Question | Document (in the repo named) |
|---|---|
| Build, run, architecture | `omen-mobile/README.md`, `omen-mobile/docs/ARCHITECTURE.md`, `omen-landing/README.md` |
| An end-to-end on-chain transaction | `omen-mobile/docs/ONCHAIN-EVIDENCE.md` |
| The AI agent's architecture | `omen-mobile/docs/AGENT.md` |
| Solana Mobile integration | `omen-mobile/docs/SOLANA-MOBILE.md` |
| Stickiness and usage | `omen-landing/docs/METRICS.md` (generated from production by `scripts/metrics.mjs`) |
| Fees, the token, risk controls | `omen-landing/docs/TOKENOMICS.md` |

**Three transactions the app produced on mainnet**, all finalized, from the backend's own ledger:

- A sponsored swap: https://solscan.io/tx/5W2htPFJkiZnsjqjbqDqWxvDaPjaXzamdbwM35hyGXMpm3Y2kjCS43LCinKAFsXsLPMFWdL6MPJMuv7dG9kaQpeA
- A swap that opened a token account, rent charged in kind and the sponsor's refund swept: https://solscan.io/tx/5ohAa77cV7n7h2D3VHbyhtUoZKQcYEguiTANhB87cC6XvjAyfTefh5ju5rAxbauX4uH8EMcD5mTAMyezAtZcoJm7
- A dividend reinvested automatically by a DRIP rule (SKR payout swapped into OMEN): https://solscan.io/tx/5V58CZupQYGqs5qviizkxdSE33Qj4Fbpty4fKEcEq2urGXHAowkzCDS52dYghjbjDJ6ttac5dJ4m5CtRBoGPKcv6

**Solana Mobile, in one paragraph.** Sign-in and signing with any installed Mobile Wallet Adapter wallet, the Seeker's Seed Vault Wallet first on a Seeker; a foreground service keeps the app alive while the wallet has the screen; a verified Seeker Genesis Token grants $5 of agent credits after an on-chain check; SKR can be staked with Solana Mobile's Guardian from the SKR page. Details and known gaps in `docs/SOLANA-MOBILE.md`.

**The agent, in one paragraph.** A planner-and-tools loop that runs on the phone with an AES-256-GCM encrypted SQLite memory keyed from the user's wallet; twenty tools over OMEN's API (portfolio, dividends, tokens.xyz, Birdeye, DexScreener) and paid Ryvo tools (X, web, RPC) settled through a USDC x402 payment channel or OMEN's free credits; replies cite tokens and posts as structured references; the agent never executes a trade.
