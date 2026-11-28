# NPC-Town 🏡
### An AI-Powered Autonomous Village Economy on NEAR Protocol

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![NEAR](https://img.shields.io/badge/NEAR-Testnet-blue.svg)](https://nearblocks.io)
[![Phaser](https://img.shields.io/badge/Game_Engine-Phaser_4.2-green.svg)](https://phaser.io)

**NPC-Town** is a 2D pixel-art village economy simulation where autonomous villagers produce goods, trade with one another, negotiate deals with the player using AI-powered dialogue, and settle transactions transparently on NEAR Testnet (or in simulated Demo Mode).

---

## ⚡ Try It Right Now: Demo Mode (No Setup, No Keys Needed)

The fastest way to experience NPC-Town is **Demo Mode**. You do not need a NEAR wallet, private keys, or API tokens. Everything runs out of the box with simulated settlement and built-in dialogue.

```bash
# 1. Clone the repository
git clone https://github.com/PRANAV0443s/npc-town.git
cd npc-town

# 2. Install dependencies
npm install

# 3. Start the game in Demo Mode (CHAIN_ENABLED=false is default if no .env exists)
npm start
```

- **Play the Game**: Open [http://localhost:3000](http://localhost:3000)
- **View the Town Ledger**: Open [http://localhost:3000/ledger](http://localhost:3000/ledger)
- **Reset to Clean Demo State**: `npm run reset-demo`

---

## 🧭 System Boundaries: What is LLM, Code-Enforced, and On-Chain

To maintain absolute security, reliability, and determinism, NPC-Town maintains a strict separation of concerns:

| Layer | Component | How It Works |
|---|---|---|
| 🤖 **LLM (AI Dialogue)** | Villager Persona Voices | Powered by NEAR AI Cloud (`https://cloud-api.near.ai/v1`, e.g. `google/gemini-2.5-flash-lite`) with automatic scripted fallback. The LLM generates in-character flavor text, replies, and negotiation banter. **The LLM never sets prices, never alters inventory, and never signs transactions.** |
| ⚙️ **Code-Enforced (Server Engine)** | Economy, Pricing & Rules | All pricing curves, safety cost floors `costBasis * (1 + margin)`, 3-round haggle step-downs, coin deductions, stock tracking, quest progression, repeatable cycles, achievements, and treasury refill guardrails are **100% computed and enforced by deterministic JavaScript code on the server**. Numbers in dialogue are validated against server calculations before display. |
| ⛓️ **On-Chain (NEAR Protocol)** | Blockchain Settlement & Audit | When `CHAIN_ENABLED=true`, purchases settle cryptographically on NEAR Testnet with real transaction receipts (`0.001 NEAR` per trade). NPC gas reserves are monitored and automatically topped up by a testnet treasury account. Complete audit logs and explorer links are visible on `/ledger`. |

---

## 🌟 Key Features

### 🌾 Living Village Supply Chain
- **Farmer Haru** (`farmer.npctown-dev.testnet`): Cultivates and harvests Golden Wheat.
- **Miller Mo** (`miller.npctown-dev.testnet`): Buys wheat to grind into Fine Flour.
- **Baker Belle** (`baker.npctown-dev.testnet`): Buys flour to bake fresh loaves of Fresh Bread.
- **Autonomous NPC Trading**: Villagers inspect their inventory, calculate needs, and trade among themselves on regular production ticks.

### 🤝 Multi-Round Haggling
- **Interactive Negotiations**: Walk up to any merchant and propose your own price.
- **Step-Down Counter-Offers**: Offer below the asking price, and the villager will counter for up to 3 rounds.
- **Code-Enforced Safety Floors**: Villagers lower their price step by step toward their cost floor, but they will never sell at a loss.
- **Final Round Resolution**: In round 3, the merchant gives their final in-character counter-offer ("take it or leave it"). Further haggling is locked out to ensure definitive trade resolution.

### 📜 Quests, Missions & Trophies
- **Repeatable Village Quests**: Help villagers with supply deliveries to earn coins. Quests re-open after a short cooldown timer.
- **In-Game Quest Journal**: Track active objectives, requirements, rewards, and completion history.
- **Trophies & Achievements**: Earn unlockable trophies for trading milestones and village service, with optional on-chain anchoring.

### 🏦 Automated Treasury & Telemetry
- **Continuous Gas Monitoring**: Real-time balance queries via FastNEAR Testnet RPC.
- **Automated Refills**: Treasury account automatically replenishes testnet gas for NPCs when balances drop below threshold.
- **Safety Caps**: Enforces per-NPC mutex locks, cooldown windows, and 24-hour refill limits to protect the treasury from draining.

### 📒 Town Ledger (`/ledger`)
- Real-time dashboard showing account balances for all villagers and the player.
- Live feed of trades with direct transaction links to NearBlocks Testnet Explorer.
- In Demo Mode, trades are clearly designated as simulated.

---

## 🛠️ Technology Stack

| Layer | Technology | License |
|---|---|---|
| **Game Engine** | [Phaser v4.2.1](https://phaser.io/) | MIT License |
| **Backend Framework** | [Express v5.3.0](https://expressjs.com/) | MIT License |
| **Blockchain SDK** | [near-api-js v7.2.0](https://github.com/near/near-api-js) | Apache-2.0 |
| **AI Cloud Gateway** | [NEAR AI Cloud](https://cloud-api.near.ai/v1) (OpenAI-compatible) | Service API |
| **RPC Infrastructure** | FastNEAR Testnet RPC (`rpc.testnet.fastnear.com`) | Public Infrastructure |
| **Explorer** | [NearBlocks Testnet](https://testnet.nearblocks.io) | Public Explorer |
| **Build Tool** | [Vite v8.3.5](https://vitejs.dev/) | MIT License |
| **Fonts** | Google Fonts: Rajdhani & Cinzel | SIL OFL 1.1 |
| **Visuals** | Procedural Canvas Sprites via `PixelTextureGenerator` | Custom MIT |

---

## 🏗️ Architecture

```text
                     PLAYER
                       |
                       v
               NPC-Town Game UI
               (Phaser 4 Engine)
                       |
                       v
               Node.js / Express
                       |
      +----------------+----------------+
      |                |                |
      v                v                v
 NEAR AI Cloud    Trade Engine      Treasury Engine
 (Dialogue Only)  (Code-Enforced)   (Gas Monitoring)
      |                |                |
      +----------------+----------------+
                       |
                       v
             NEAR Protocol Testnet
             (FastNEAR Resilient RPC)
                       |
                       v
           NearBlocks Testnet Ledger
```

---

## 🚀 Full Setup & NEAR Testnet Configuration

To connect the game to live NEAR Testnet accounts:

### 1. Configure `.env`

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Configure your testnet settings:
```ini
# Blockchain Execution Mode
CHAIN_ENABLED=true

# NEAR Network & RPC
NEAR_NETWORK=testnet
NEAR_RPC_URL=https://rpc.testnet.fastnear.com
NEAR_RPC_URL_FALLBACK=https://test.rpc.fastnear.com
NEAR_EXPLORER_BASE=https://testnet.nearblocks.io

# Treasury Account (for automated NPC gas refills)
NEAR_TREASURY_ACCOUNT_ID=npctown-dev.testnet
NEAR_TREASURY_PRIVATE_KEY=ed25519:...

# NPC Accounts & Signing Keys
DEV_ACCOUNT_ID=npctown-dev.testnet
DEV_PRIVATE_KEY=ed25519:...
FARMER_ACCOUNT_ID=farmer.npctown-dev.testnet
FARMER_PRIVATE_KEY=ed25519:...
MILLER_ACCOUNT_ID=miller.npctown-dev.testnet
MILLER_PRIVATE_KEY=ed25519:...
BAKER_ACCOUNT_ID=baker.npctown-dev.testnet
BAKER_PRIVATE_KEY=ed25519:...
PLAYER_ACCOUNT_ID=player.npctown-dev.testnet
PLAYER_PRIVATE_KEY=ed25519:...

# Optional: NEAR AI Cloud Dialogue
NEAR_AI_BASE_URL=https://cloud-api.near.ai/v1
NEAR_AI_API_KEY=your_near_ai_api_key_here
NEAR_AI_MODEL=google/gemini-2.5-flash-lite
```

### 2. Build & Run

```bash
# Clean demo state (resets player coins, inventory and quests without touching keys or accounts)
npm run reset-demo

# Build the client bundle (outputs to public/assets/)
npm run build

# Start the game server
npm start
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

---

## 🕹️ HOW TO PLAY: VILLAGE GUIDE

### CONTROLS
Move with **W A S D** or the **Arrow Keys**. Click a villager to talk when you are close.

### MEET THE VILLAGERS
- **Farmer Haru** grows Golden Wheat.
- **Miller Mo** grinds it into Fine Flour.
- **Baker Belle** bakes Fresh Bread.

### HOW THE VILLAGE WORKS
Villagers buy and sell from each other on their own. Prices rise and fall with supply and demand.

### HAGGLING
Make an offer and haggle for up to 3 rounds. Villagers lower their price step by step, but they never sell at a loss. In round 3, accept their final counter-offer or walk away.

### QUESTS AND TROPHIES
Help villagers to earn coins and unlock trophies. Quests come back after a short break.

### TOWN LEDGER
Every trade is recorded in the Town Ledger. Open it from the Ledger link on the navigation menu or visit `/ledger`.

---

## 🧪 Verification & Test Suites

Run automated test scripts to verify game systems:

```bash
# 1. Test live NEAR AI dialogue integration & schema validation
node scripts/test-llm-integration.js

# 2. Test multi-round haggling, step-downs, and round 4 lockout
node scripts/test-baker-haggle.js

# 3. Test dynamic pricing, supply/demand reactions, and cost floors
node scripts/test-dynamic-pricing.js

# 4. Test player buy flow and settlement
node scripts/test-buy-flow.js

# 5. Test repeatable quest cycles and cooldowns
node scripts/test-repeatable-quests.js

# 6. Test treasury engine, refill rules, and daily limits
node scripts/test-treasury.js

# 7. Test demo mode keyless simulation
node scripts/test-demo-mode.js
```

---

## 👨‍💻 Project Information & AI Tool Credits

Created by Pranav Pathak, game design, economy rules, testing and integration. Built with AI assistance: Google Antigravity, ChatGPT, Claude (chat guidance).

- **Repository**: [https://github.com/PRANAV0443s/npc-town](https://github.com/PRANAV0443s/npc-town)
- **Built for**: NEAR AI & Web3 Gaming Ecosystem

---

## 🎨 Asset Credits & Licensing

### Libraries & Frameworks
- **Phaser 4** (`v4.2.1`): [Phaser](https://phaser.io/) — MIT License
- **Express** (`v5.3.0`): [Express](https://expressjs.com/) — MIT License
- **near-api-js** (`v7.2.0`): [NEAR Protocol](https://github.com/near/near-api-js) — Apache-2.0 License
- **cors** (`v2.8.6`): [cors](https://github.com/expressjs/cors) — MIT License
- **dotenv** (`v18.0.9`): [dotenv](https://github.com/motdotla/dotenv) — BSD-2-Clause License
- **Vite** (`v8.3.5`): [Vite](https://vitejs.dev/) — MIT License

### Fonts
- **Rajdhani**: Google Fonts — SIL Open Font License 1.1
- **Cinzel**: Google Fonts — SIL Open Font License 1.1

### Graphics
- **Pixel Art**: 100% custom procedural canvas textures generated at runtime via `PixelTextureGenerator` (no external tilemaps or sprite packs used).

---

## 📄 License

Released under the **[MIT License](LICENSE)**.
