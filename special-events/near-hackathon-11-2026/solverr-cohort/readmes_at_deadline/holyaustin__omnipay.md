# OmniPay NEAR - Production-Grade Payment Gateway

OmniPay NEAR is a universal intent-based payment gateway built on NEAR Protocol. Accept any asset from any chain and settle instantly in USDC on NEAR.

## Features

- **Cross-Chain Payments**: Accept ETH, SOL, USDC, and more from any chain
- **Intent-Based Settlement**: Powered by NEAR Intents and Chain Signatures
- **Production-Grade**: Full Supabase database integration with real payment tracking
- **Meteor Wallet Integration**: Connect via Meteor Wallet (https://meteorwallet.app/)
- **Testnet Ready**: Fully tested on NEAR testnet

## Quick Start

### 1. Prerequisites

- Node.js 18+
- npm 9+
- Supabase account (https://supabase.com)
- Meteor Wallet extension (https://meteorwallet.app/)

### 2. Install Dependencies

```bash
npm install
```

### 3. Set Up Supabase

1. Create a project at https://supabase.com
2. Go to **Project Settings → API** and copy:
   - Project URL → `NEXT_PUBLIC_SUPABASE_URL`
   - anon public key → `NEXT_PUBLIC_SUPABASE_ANON_KEY`
   - service_role key → `SUPABASE_SERVICE_ROLE_KEY`
3. Run the SQL from `src/db/schema.sql` in the Supabase SQL Editor
4. Update `.env.local` with your credentials

### 4. Configure Environment Variables

Create `.env.local`:

```env
NEXT_PUBLIC_NEAR_NETWORK=testnet
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
NEXT_PUBLIC_APP_URL=http://localhost:3000
OMNIPAY_API_SECRET=your_random_secret_string
```

### 5. Run Development Server

```bash
npm run dev
```

Visit http://localhost:3000

## Testing on NEAR Testnet

1. **Install Meteor Wallet** from https://meteorwallet.app/
2. **Create or import a NEAR testnet account**
3. **Connect your wallet** on the OmniPay dashboard
4. **Create a payment link** via the dashboard or landing page
5. **Complete a checkout** using your connected wallet
6. **Verify** the payment in Supabase dashboard

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/checkout` | POST | Create checkout session |
| `/api/checkout` | GET | Get checkout by session token |
| `/api/checkouts` | GET | List checkouts for merchant |
| `/api/payments` | POST | Record payment |
| `/api/payments` | GET | List payments |
| `/api/merchants` | GET/POST | Merchant management |
| `/api/stats` | GET | Dashboard statistics |
| `/api/health` | GET | Health check |

## Project Structure

```
src/
├── app/
│   ├── api/
│   │   ├── checkout/route.ts      # Create/get checkout sessions
│   │   ├── checkouts/route.ts     # List merchant checkouts
│   │   ├── payments/route.ts      # Record/list payments
│   │   ├── merchants/route.ts     # Merchant management
│   │   ├── stats/route.ts         # Dashboard statistics
│   │   └── health/route.ts        # Health check
│   ├── checkout/[id]/page.tsx     # Customer checkout page
│   ├── dashboard/page.tsx         # Merchant dashboard
│   ├── page.tsx                   # Landing page
│   ├── globals.css                # Tailwind v4 styles
│   ├── layout.tsx                 # Root layout
│   └── api.ts                     # API utilities
├── components/
│   ├── layout/
│   │   ├── Header.tsx             # Navigation + wallet connect
│   │   └── Footer.tsx             # Site footer
│   └── ui/
│       └── button.tsx             # Button component
├── db/
│   └── schema.sql                 # Supabase database schema
├── hooks/
│   └── useWalletSelector.tsx      # Meteor Wallet integration
├── lib/
│   ├── supabase.ts                # Supabase client + helpers
│   ├── types.ts                   # TypeScript types
│   └── utils.ts                   # Utility functions
└── middleware.ts                  # Auth middleware
```

## Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| `NEXT_PUBLIC_NEAR_NETWORK` | Yes | NEAR network (testnet/mainnet) |
| `NEXT_PUBLIC_SUPABASE_URL` | Yes | Supabase project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Yes | Supabase public anon key |
| `SUPABASE_SERVICE_ROLE_KEY` | Yes | Supabase service role key (server-side) |
| `NEXT_PUBLIC_APP_URL` | No | Base URL for checkout links |
| `OMNIPAY_API_SECRET` | No | API secret for merchant verification |

## Build & Deploy

```bash
npm run build
npm start
```

## License

MIT
