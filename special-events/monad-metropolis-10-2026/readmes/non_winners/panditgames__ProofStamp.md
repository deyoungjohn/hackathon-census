# 🔷 ProofStamp

**Blockchain-based document verification primitive for Monad**

ProofStamp lets anyone register a cryptographic fingerprint of any document on the Monad blockchain, creating an immutable, timestamped proof of existence. No documents are ever uploaded — only their SHA-256 hash is stored on-chain.

> Built for **Monad Metropolis Hackathon** — Track 4: Trust, Identity & AI Infrastructure

## ✨ Features

- 🔒 **Privacy-first**: Documents never leave your browser. Only the SHA-256 hash is stored on-chain.
- ⛓️ **Immutable proofs**: Once registered, a proof cannot be altered or deleted.
- 🔍 **Instant verification**: Anyone can verify a document's existence by checking its hash.
- 🧩 **Developer SDK**: Integrate ProofStamp into any application with a simple TypeScript API.
- 🌐 **Monad-native**: Built for Monad Testnet (Chain ID 10143) with fast finality.

## 📁 Project Structure

```
proofstamp/
├── app/                # React + Vite frontend
│   ├── src/
│   │   ├── components/ # React components
│   │   ├── hooks/      # Custom React hooks
│   │   ├── lib/        # Utilities (hashing, contract interaction)
│   │   └── App.tsx     # Main application
│   └── package.json
├── contracts/          # Solidity + Hardhat
│   ├── contracts/      # Solidity source
│   ├── test/           # Contract tests
│   ├── scripts/        # Deployment scripts
│   └── package.json
├── sdk/                # TypeScript SDK
│   ├── src/            # SDK source
│   ├── examples/       # Usage examples
│   └── package.json
├── .env.example        # Environment template
├── README.md           # This file
└── HANDOFF.md          # Architecture & handoff docs
```

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- MetaMask or compatible Web3 wallet
- Monad Testnet MON tokens ([faucet](https://faucet.monad.xyz))

### 1. Install Dependencies

```bash
# Install all packages
cd contracts && npm install && cd ..
cd sdk && npm install && cd ..
cd app && npm install && cd ..
```

### 2. Compile & Test Smart Contract

```bash
cd contracts
npx hardhat compile
npx hardhat test
```

### 3. Deploy to Monad Testnet

```bash
cd contracts
cp .env.example .env
# Edit .env with your deployer private key
npx hardhat run scripts/deploy.ts --network monad
```

Copy the deployed contract address.

### 4. Run the Frontend

```bash
cd app
cp .env.example .env
# Edit .env: set VITE_CONTRACT_ADDRESS=0x...
npm run dev
```

Open http://localhost:5173

### 5. Use the SDK

```typescript
import { ProofStamp, hashDocument } from "@proofstamp/sdk";

// Hash a document
const hash = await hashDocument("My important document");

// Initialize (read-only)
const ps = new ProofStamp({ contractAddress: "0x..." });

// Verify
const result = await ps.verifyProof(hash);
console.log(result.exists); // true/false

// Register (requires signer)
const connected = ps.connect(signer);
await connected.registerProof(hash);
```

## 🔗 Network Configuration

| Property | Value |
|----------|-------|
| Network | Monad Testnet |
| Chain ID | 10143 |
| RPC URL | https://testnet-rpc.monad.xyz |
| Explorer | https://testnet.monadexplorer.com |
| Currency | MON |

## 🏗️ Smart Contract

**ProofRegistry.sol** — Deployed on Monad Testnet

| Function | Description |
|----------|-------------|
| `registerProof(bytes32 hash)` | Register a document hash on-chain |
| `verifyProof(bytes32 hash)` | Check if a hash exists and get details |
| `getProof(bytes32 hash)` | Get the full proof record |
| `proofCount()` | Total number of registered proofs |

### Events

- `ProofRegistered(bytes32 indexed documentHash, address indexed registrant, uint256 timestamp, uint256 blockNumber)`

## 🔐 Security

- Documents never leave the user's browser
- Only SHA-256 hashes are stored on-chain
- No private keys are stored or transmitted
- All transactions require explicit wallet approval
- Smart contract rejects duplicate registrations

## 📜 License

MIT
