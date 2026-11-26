<div align="center">

# 🌍 AfriLoom

### African craft, verified and paid for on-chain.

A native Android marketplace that connects African artisans, designers and makers directly with global buyers, powered by the Solana Mobile Stack.

[![Solana Mobile](https://img.shields.io/badge/Solana-Mobile-9945FF?style=for-the-badge&logo=solana&logoColor=white)](https://solanamobile.com)
[![MWA](https://img.shields.io/badge/Mobile_Wallet_Adapter-integrated-9945FF?style=for-the-badge)](https://github.com/solana-mobile/mobile-wallet-adapter)
[![SKR](https://img.shields.io/badge/SKR-payments_%26_rewards-00D18C?style=for-the-badge)](https://solanamobile.com)
[![Android](https://img.shields.io/badge/Android-APK-3DDC84?style=for-the-badge&logo=android&logoColor=white)](#-getting-started)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

**🏆 Solana Mobile "CLOCK IN" Hackathon Submission**

[Demo video](#-demo) · [Download APK](#-getting-started) · [Architecture](#-architecture) · [Roadmap](#-roadmap)

</div>

---

## Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [SKR Integration](#-skr-integration)
- [User Flows](#-user-flows)
- [Database Schema](#-database-schema)
- [Screenshots](#-screenshots)
- [Getting Started](#-getting-started)
- [Demo](#-demo)
- [Security](#-security)
- [Testing](#-testing)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing) · [Team](#-team) · [License](#-license)

---

## 📖 Overview

AfriLoom lets artisans list their work, tell its story, and get paid anywhere in the world, with no bank account, card network or marketplace middleman. Two ideas set it apart:

|                          |                                                                                                                                       |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| 🪪 **Creator Passports** | A verified identity for every maker (wallet-linked, with origin, craft and reputation) so buyers know who made what.                  |
| 📖 **Product Stories**   | The cultural heritage behind each piece, told by the person who made it. Provenance is part of the product page, not an afterthought. |

Buyers pay in **USDC, SOL or SKR** through the **Mobile Wallet Adapter (MWA)** and earn **5% SKR cashback** on every purchase.

### The problem

African artisans commonly face:

- Limited reach beyond local and social-media customers
- No dedicated digital storefront
- Difficulty proving authenticity and origin
- High fees and exclusion from traditional payment rails

### The solution

A mobile-first marketplace where creators list, tell their story and receive global payments directly to their wallet. Buyers discover authentic work with visible provenance, and every transaction settles on Solana for a fraction of a cent.

---

## ✨ Features

### For buyers

- 🛍️ **Discover** products across Fashion, Crafts, Art, Jewelry and Culture
- 📖 **Product Stories** with the heritage behind each item
- 🪪 **Creator Passports** showing verified profiles, reputation and history
- 🔍 **Cultural and regional search**, an "Accepts SKR" filter and a native QR scanner
- 💎 **Multi-currency checkout** in USDC, SOL or SKR
- 🎁 **5% SKR cashback** on every purchase
- 💸 **SKR tipping** to support creators directly
- 🔔 **Push alerts** for new drops from creators you follow

### For creators

- 📸 **In-app camera** to shoot and upload listings
- 📝 **Story editor** to share the culture and craft behind each piece
- 📊 **Dashboard** for products, orders and earnings
- 🔐 **Biometric login** with fingerprint or face
- 🔔 **Instant sale notifications**
- 💰 **Direct payouts** in USDC, SOL or SKR to your own wallet

### Mobile-native

Built as a real Android app (not a PWA wrapper) with camera, biometrics, haptics and push notifications.

---

## 🏗️ Architecture

```mermaid
graph TB
    subgraph APP["AfriLoom Android App (React Native / Expo)"]
        UI[UI + Navigation]
        SB[Supabase Client]
        MWA[MWA Client]
        NATIVE[Camera · Biometrics · Haptics]
    end

    subgraph BACKEND["Supabase"]
        AUTH[Auth]
        DB[(PostgreSQL + RLS)]
        STORE[Storage]
        EDGE[Edge Functions<br/>verify payment · send cashback]
    end

    subgraph CHAIN["Solana"]
        WALLET[Wallet app<br/>Phantom / Solana Mobile]
        RPC[Helius RPC]
        NET[Solana Network<br/>USDC · SOL · SKR]
    end

    UI --> SB
    UI --> MWA
    UI --> NATIVE
    SB --> AUTH
    SB --> DB
    SB --> STORE
    SB --> EDGE
    MWA --> WALLET
    WALLET --> NET
    EDGE --> RPC
    RPC --> NET
```

### Tech stack

| Layer        | Technology                                                                       | Purpose                                      |
| ------------ | -------------------------------------------------------------------------------- | -------------------------------------------- |
| Frontend     | React Native (Expo, dev build)                                                   | Native Android app                           |
| Database     | Supabase (PostgreSQL)                                                            | Users, products, orders                      |
| Auth         | Supabase Auth + biometrics                                                       | Email/password plus fingerprint/face unlock  |
| Storage      | Supabase Storage                                                                 | Product images, avatars, passports           |
| Server logic | Supabase Edge Functions                                                          | Payment verification and SKR cashback payout |
| Wallet       | `@solana-mobile/mobile-wallet-adapter-protocol`                                  | Wallet connection and signing                |
| Blockchain   | `@solana/web3.js`, `@solana/spl-token`                                           | Transaction building, USDC/SKR transfers     |
| RPC          | Helius                                                                           | Solana RPC endpoint                          |
| Native       | `expo-camera`, `expo-haptics`, `expo-notifications`, `expo-local-authentication` | Camera, haptics, push, biometrics            |

> ℹ️ MWA needs native code, so AfriLoom runs as an **Expo development build / release APK**, not in Expo Go.

---

## 💎 SKR Integration

SKR is woven into the whole commerce loop, not bolted onto checkout.

| Feature                    | How it works                                                                                                                                          |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Multi-currency pricing** | Creators price in USDC, SOL or SKR.                                                                                                                   |
| **Pay with SKR**           | Buyers can pay in SKR on any product marked `accepts_skr`, even if it is priced in USDC or SOL. The app converts at checkout using a live price feed. |
| **5% cashback**            | After a verified purchase, 5% of the order value is paid back to the buyer in SKR.                                                                    |
| **Tipping**                | Buyers tip creators in SKR (preset 10 / 25 / 50, or custom) straight to the creator's wallet.                                                         |

### The SKR flywheel

```mermaid
graph LR
    A[Buyers earn SKR cashback] --> B[Spend SKR on more products]
    B --> C[Creators earn SKR]
    C --> D[Creators list more products]
    D --> E[Buyers discover more work]
    E --> A
```

### Purchase and cashback sequence

Cashback is paid by a **server-side Edge Function** after the payment is verified on-chain. The reward wallet's key never touches the app.

```mermaid
sequenceDiagram
    autonumber
    actor Buyer
    participant App as AfriLoom App
    participant Wallet as Wallet (MWA)
    participant Sol as Solana
    participant Edge as Edge Function
    participant DB as Supabase DB
    actor Creator

    Buyer->>App: Buy Now (choose USDC / SOL / SKR)
    App->>Wallet: Request signature (MWA)
    Wallet->>Sol: Submit payment to creator wallet
    Sol-->>App: Signature confirmed
    App->>DB: Create order (pending, tx hash)
    App->>Edge: verify-and-reward(order_id)
    Edge->>Sol: Verify amount, token and recipient
    Edge->>Sol: Send 5% SKR from reward pool
    Edge->>DB: Mark order paid, store cashback tx
    DB-->>Creator: Push notification: new sale
    App-->>Buyer: "You earned X SKR!"
```

---

## 📱 User Flows

### Buyer journey

```mermaid
flowchart TD
    A[Open app] --> B[Browse home feed]
    B --> C[Open product]
    C --> D[Read Product Story]
    D --> E[View Creator Passport]
    E --> F[Buy Now]
    F --> G{Select currency}
    G -->|USDC / SOL / SKR| H[Approve in wallet via MWA]
    H --> I[Transaction confirmed]
    I --> J[Payment verified server-side]
    J --> K[SKR cashback sent]
    K --> L[Success notification]
```

### Creator journey

```mermaid
flowchart TD
    A[Open app] --> B[Biometric login]
    B --> C[Dashboard]
    C --> D[Add Product]
    D --> E[Snap photos with camera]
    E --> F[Fill in details]
    F --> G[Write Product Story]
    G --> H[Set price, currency, accept SKR]
    H --> I[Publish]
    I --> J[Product live]
    J --> K[Sale]
    K --> L[Push notification]
    L --> M[View order]
```

---

## 📊 Database Schema

Full SQL lives in [`database/schema.sql`](database/schema.sql).

```mermaid
erDiagram
    USERS ||--o| CREATORS : "may have"
    USERS ||--o{ ORDERS : places
    USERS ||--o{ SKR_TIPS : sends
    USERS ||--o{ REVIEWS : writes

    CREATORS ||--o{ PRODUCTS : lists
    CREATORS ||--o{ ORDERS : receives
    CREATORS ||--o{ SKR_TIPS : receives
    CREATORS ||--o{ REVIEWS : gets

    PRODUCTS ||--o{ ORDERS : "included in"
    PRODUCTS ||--o{ SKR_TIPS : "tipped on"
    ORDERS ||--o| REVIEWS : has

    USERS {
        uuid id PK
        text wallet_address UK
        text full_name
        text email
        text country
        text avatar_url
        text role
        numeric total_skr_earned
        timestamptz created_at
    }
    CREATORS {
        uuid id PK
        uuid user_id FK
        text creator_name
        text bio
        text country
        text city
        text craft_type
        text profile_image
        boolean is_verified
        int total_products
        int total_sales
        numeric rating
        text passport_id UK
        timestamptz created_at
    }
    PRODUCTS {
        uuid id PK
        uuid creator_id FK
        text title
        text description
        text product_story
        text category
        text subcategory
        numeric price
        text currency
        text_array images
        text materials
        text country_of_origin
        int quantity_available
        boolean is_active
        boolean is_featured
        boolean accepts_skr
        timestamptz created_at
    }
    ORDERS {
        uuid id PK
        uuid buyer_id FK
        uuid creator_id FK
        uuid product_id FK
        int quantity
        numeric total_price
        text currency
        text transaction_hash UK
        text status
        numeric skr_cashback_amount
        text skr_cashback_tx
        timestamptz created_at
    }
    SKR_TIPS {
        uuid id PK
        uuid buyer_id FK
        uuid creator_id FK
        uuid product_id FK
        numeric amount
        text transaction_hash UK
        timestamptz created_at
    }
    REVIEWS {
        uuid id PK
        uuid order_id FK
        uuid buyer_id FK
        uuid creator_id FK
        int rating
        text comment
        timestamptz created_at
    }
```

---

## 📸 Screenshots

<div align="center">

|                                Home                                 |                             Product Story                              |                               Creator Passport                               |
| :-----------------------------------------------------------------: | :--------------------------------------------------------------------: | :--------------------------------------------------------------------------: |
| <img src="docs/screenshots/home.png" width="220" alt="Home screen"> | <img src="docs/screenshots/story.png" width="220" alt="Product story"> | <img src="docs/screenshots/passport.png" width="220" alt="Creator passport"> |

|                        Search & Discovery                        |                          Checkout with SKR                           |                           Creator Dashboard                            |
| :--------------------------------------------------------------: | :------------------------------------------------------------------: | :--------------------------------------------------------------------: |
| <img src="docs/screenshots/search.png" width="220" alt="Search"> | <img src="docs/screenshots/checkout.png" width="220" alt="Checkout"> | <img src="docs/screenshots/dashboard.png" width="220" alt="Dashboard"> |

</div>

---

## 🚀 Getting Started

### Just want to try it?

1. Download the latest APK from **[Releases](https://github.com/your-username/afriloom/releases)**
2. Install a Solana wallet that supports MWA (Phantom or the Solana Mobile wallet) on the same device
3. Open AfriLoom, connect your wallet and follow the [SKR demo](#skr-demo-script)

> The app points at **Solana devnet**. Use devnet USDC/SOL/SKR (or your own test mints) to try payments.

### Run it locally

**Prerequisites:** Node.js 18+, JDK 17, Android Studio, a physical Android device (MWA needs a real wallet app), and a Supabase project.

```bash
# 1. Clone and install
git clone https://github.com/your-username/afriloom.git
cd afriloom
npm install

# 2. Configure environment
cp .env.example .env     # then fill in your values

# 3. Start in dev-build mode (MWA does not work in Expo Go)
npx expo run:android

# 4. Release APK
npm run build:android
# → android/app/build/outputs/apk/release/
```

### Set up Supabase

1. Create a project at [supabase.com](https://supabase.com).

2. In the SQL Editor, run in order: `database/schema.sql` → `database/policies.sql` → `database/seed.sql` (optional demo data).
3. Create storage buckets: `avatars`, `products`, `passports`.
4. Deploy the cashback function and set its secrets (the reward key lives **here**, never in the app):

```bash
supabase functions deploy verify-and-reward
supabase secrets set REWARD_POOL_PRIVATE_KEY=<base58 key> \
                     SKR_MINT_ADDRESS=<mint> \
                     SOLANA_RPC_URL=<helius url>
```

### Environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

Client-side values (safe to ship, prefixed so Expo exposes them):

```env
EXPO_PUBLIC_SUPABASE_URL=
EXPO_PUBLIC_SUPABASE_ANON_KEY=
EXPO_PUBLIC_SOLANA_RPC_URL=https://api.devnet.solana.com
EXPO_PUBLIC_GOOGLE_WEB_CLIENT_ID=
EXPO_PUBLIC_SKR_MINT_ADDRESS=
```

> ⚠️ **Never put `REWARD_POOL_PRIVATE_KEY` in `.env`.** Anything in the app bundle can be extracted from the APK. It belongs in Supabase secrets only.

---

## 🎥 Demo

[![Watch the demo](https://img.shields.io/badge/▶_Watch-3_min_demo-red?style=for-the-badge&logo=youtube)](https://youtube.com/link-to-your-demo)

| Tim  |                                      |
| ---- | ------------------------------------ |
| 0:00 | Introduction to AfriLoom             |
| 0:15 | Buyer discovers                      |
| 0:45 | Creator Passport                     |
| 1:15 | Immersive search with the SKR filter |
| 1:30 | Purchase with SKR and ca             |
| 2:00 | Tipping a creator in SKR             |
| 2:20 | Creator receivt                      |
| 2:45 | Closing vision                       |

### SKR demo script

1. Toggle **Accepts SKR** in search\*\*
2. Choose **Pay with SKR** at checkout and see the previe*: \_"You'll earn X S*R!"\_
3. Approve in your wallet; after confirmation you'll see _"You earned X SKR!"_
4. From the product page, tip the creator in SKR

---

## 🔐 Security

- **Row Level Security** is enabled on every table ([`database/policies.sql`](database/policies.sql)).
- **Keys never live in the app.** Users sign through MWA, so private keys stay in their wallet. The reward-pool key exists only as a server-side secret.
- **Server-verified cashback.** The Edge Function checks the transaction on-chain (amount, token, recipient) before paying, and a unique `transaction_hash` plus a `skr_cashback_tx` check prevent duplicate payouts.
- **Biometric gate** on sensitive creator actions.
- **Buyers cannot self-mark orders as paid.** Only the service role updates payment status and cashback fields.

---

## 🧪 Testing

```bash
npm test
```

**Manual checklist**

- [ ] App installs and runs on a physical Android device
- [ ] Wallet connects via MWA
- [ ] Buyer can browse products and read stories
- [ ] Purchase works in USDC, SOL and SKR
- [ ] SKR cashback arrives after a verified purchase
- [ ] Creator can upload a product with the in-app camera
- [ ] Creator receives a push notification on sale
- [ ] Biometric login works
- [ ] Haptic feedback fires on key interactions

---

## 🗺️ Roadmap

```mermaid
gantt
    title AfriLoom roadmap
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y

    section Phase 1: MVP
    Ghanaian creators + stories + passports + SKR :p1, 2026-10-01, 30d

    section Phase 2: Africa
    Nigeria, Kenya, South Africa  :p2, after p1, 60d

    section Phase 3: Trust
    NFT certificates + escrow     :p3, after p2, 90d

    section Phase 4: Scale
    Shipping + mobile POS         :p4, after p3, 120d
```

|                  |            |                                                                                     |
| ---------------- | ---------- | ----------------------------------------------------------------------------------- |
| **1. MVP** ✅    | Prove t    | Ghanaian creators, product stories, Creator Passports, wallet payments, SKR rewards |
| \*_2. Africa_    | Expand     | Nigeria, Kenya, South Africa, Senegal, Côte d'Ivoire; multi-language; local -       |
| **3. Trust**     | Authentic  | On-chain certificates (NFTs) for high-value art, verification badges, escrow        |
| **4. Scale**     | Logistics  | Shipping partners, customs and tax handlil                                          |
| **5. Community** | Governance | Creator messaging, forums, DAO governance                                           |

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repo
2. `git checkout -b feature/your-feature`
3. `git commit -m "Add your feature"`
4. `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👥 Team

| e               | Rol              |                                         |
| --------------- | ---------------- | --------------------------------------- |
| [Your Name]     | Full-stack devel | [@yourusername](https://github.com/youe |
| [Team Member 2] | Mobile d         | [@member2](https://github.com/member2)  |
| [Team Member 3] | Designer         | [@member3](https://github.com/member3)  |

---

## 📄 License

MIT. See [LICENSE](LICENSE).

## 🙏 Acknowledgments

**Solana Mobile** for the Mobile Stack and MWA · **Solana Foundation** for supporting the ecosystem · **Radiants** for organizing CLOCK IN · and the **African artisans** whose craft inspired this project.

## 📞 Contact

[afriloom.app](https://afriloom.app) · [@afriloom](https://twitter.com/afriloom) · [Discord](https://discord.gg/afriloom) · team@afriloom.app

---

<div align="center">

**Built with ❤️ for African creators · Powered by Solana Mobile 🟣**

</div>
