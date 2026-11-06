# CircleVest

**Collaborative tokenized-stock investing for savings circles, built on Solana.**

CircleVest turns informal savings circles into on-chain investment groups.

Members pool capital into a shared treasury, propose stock trades, approve them through a predefined quorum, and collectively hold tokenized stock positions. The Solana program controls the assets and enforces the group's trading rules, so no single member can unilaterally move the portfolio.

> **Members decide. The program enforces. The circle owns the portfolio.**

---

## The Problem

Savings circles make it easy for groups to pool money, but investing that pooled capital introduces a trust problem.

Who holds the money?

Who decides which stocks to buy?

What happens when members disagree?

How can everyone verify that a trade was actually approved?

Traditional brokerage accounts are generally designed around individual ownership. Informal savings groups are designed around collective participation.

**CircleVest combines the two.**

It gives a group a shared investment treasury where stock trades require collective approval and portfolio assets are controlled by an on-chain program.

---

# How It Works

```text
             MEMBERS
                │
                │ contribute
                ▼
        CIRCLE TREASURY
                │
                │ propose trade
                ▼
        TRADE PROPOSAL
                │
                │ member approvals
                ▼
          QUORUM REACHED
                │
                ▼
        SOLANA PROGRAM
           │          │
          BUY        SELL
           │          │
           ▼          ▼
      STOCK VAULT   TREASURY
```

The entire investment lifecycle follows a **propose → approve → execute** model.

---

# Tokenized Stock Investing

Stocks are the core of CircleVest.

A circle can initialize a stock such as `AAPL`, creating dedicated on-chain accounts for that position:

```text
Circle PDA
   │
   ├── Stock Mint
   │
   ├── Stock Vault
   │
   └── Reserve
```

The stock position is represented using an SPL token and held in the circle's stock vault.

The stock vault is controlled by the Circle PDA, not by an individual member.

This allows the portfolio to remain collectively governed even when different members submit transactions.

---

# Buying Stocks

A member can propose a stock purchase from the CircleVest interface.

The proposal specifies:

* Stock symbol
* Investment amount
* Price per share

Creating a proposal does not immediately move funds.

Other members approve the trade through the UI.

Once the required quorum is reached, the program executes the purchase.

```text
Propose BUY
     ↓
Member approvals
     ↓
Quorum reached
     ↓
USDC → Stock Reserve
     ↓
Stock tokens → Stock Vault
```

The program calculates the corresponding number of shares and mints the stock tokens into the circle's stock vault.

---

# Selling Stocks

Selling follows the same governance mechanism.

A member proposes a SELL specifying the number of shares and price.

The program verifies the trade before execution.

```text
Propose SELL
     ↓
Member approvals
     ↓
Quorum reached
     ↓
Stock tokens burned
     ↓
USDC → Circle Treasury
```

The program checks that:

* The circle owns enough shares.
* The reserve can cover the proceeds.
* The trade has enough approvals.
* The trade has not expired.
* The trade has not already executed.

---

# Quorum-Based Trading

CircleVest makes collective approval part of the trading protocol.

For example, a circle with four members and a quorum of three could have:

```text
Alice    ✓
Bob      ✓
Carol    ✓
Dave     ✗

3 / 4 approvals

       ↓

Trade executes
```

If only two members approve, execution is rejected by the Solana program.

The frontend cannot simply claim that quorum was reached.

The program checks the approval state stored on-chain.

---

# Non-Custodial Asset Architecture

CircleVest separates **governance from custody**.

Members control decisions.

The Circle PDA controls the assets.

When the program executes a trade, it signs token operations using the Circle PDA's seeds.

This means the member submitting the transaction does not receive ownership of the circle's treasury or stock position.

The architecture is:

```text
Members

   │

   │ govern

   ▼

Circle Program

   │

   │ controls

   ▼

Portfolio Assets
```

---

# Frontend

CircleVest includes a Next.js interface for interacting with the investment program.

The current UI supports the core stock workflow.

### Stock initialization

Members can initialize a stock directly from the application.

For example:

```text
Symbol: AAPL

[ Initialize Stock ]
```

### Trade proposal

Members can create BUY or SELL proposals from the trade form.

```text
Symbol:       AAPL
Direction:    BUY
Amount:       200 USDC
Price/share:  250

[ Propose Trade ]
```

### Trade approval

The `TradePanel` displays the active trade and allows eligible members to approve it.

### Trade execution

Once quorum is reached, the UI exposes the execution action.

The frontend therefore mirrors the same governance lifecycle enforced by the smart contract:

```text
Initialize
    ↓
Propose
    ↓
Approve
    ↓
Quorum
    ↓
Execute
```

---

# On-Chain Account Structure

Each stock receives dedicated program-derived accounts.

```text
                    Circle PDA
                       │
             ┌─────────┼─────────┐
             │         │         │
             ▼         ▼         ▼
        Stock Mint  Stock Vault  Reserve
             │         │         │
             │         │         │
             ▼         ▼         ▼
           AAPL      AAPL tokens  USDC
```

The program validates these relationships before executing trades.

It verifies that:

* The treasury belongs to the Circle PDA.
* The stock mint is controlled by the Circle PDA.
* The stock vault uses the correct stock mint.
* The stock vault belongs to the Circle PDA.
* The reserve uses the correct underlying token mint.
* The reserve belongs to the Circle PDA.
* The trade belongs to the correct circle.

---

# Program Instructions

The Anchor program currently exposes:

```text
initialize_circle

join_circle

contribute

start_new_round

propose_withdrawal

approve_withdrawal

execute_withdrawal

init_stock

propose_trade

approve_trade

execute_buy_stock

execute_sell_stock
```

The withdrawal system and stock trading system both use quorum-controlled proposal execution.

---

# Testing

The current Anchor integration suite reports:

```text
8 passing
```

The tests cover successful and rejected flows, including:

* Circle initialization
* Member participation
* Contributions
* Withdrawal quorum enforcement
* Withdrawal execution
* Stock initialization
* BUY proposal and execution
* SELL proposal and execution
* Invalid execution before quorum

The stock trading flow is therefore tested at the program level rather than existing only as frontend functionality.

---

# Judge Setup & Demo Guide

CircleVest is designed to be tested directly on Solana Devnet through Solana Playground.

## 1. Program Setup

Open [Solana Playground](https://beta.solpg.io) and import or open the `circlevest` project.

Alternatively, create a new Anchor project named `circlevest` and paste:

```text
programs/circlevest/src/lib.rs
```

into the corresponding program file.

In Playground:

```text
Build → Build
Build → Deploy
```

Deploy to **Devnet**.

The Playground wallet needs SOL for deployment. If the balance shown at the bottom is zero, use the built-in faucet.

After deployment, note the deployed program ID.

It must match:

```rust
declare_id!("...");
```

in `lib.rs`, and:

```text
CIRCLEVEST_PROGRAM_ID
```

in:

```text
lib/circle.ts
```

---

## 2. Run the On-Chain Test Suite

In Solana Playground's **Test** tab, or through `anchor.test.ts`, click **Test**.

The end-to-end Devnet test performs the following:

* Creates a 5-member circle with quorum set to 4.
* All members fund the circle vault.
* Attempts a withdrawal with insufficient approvals.
* Confirms that the 3-of-4 withdrawal is rejected.
* Adds the fourth approval and executes the withdrawal.
* Calls `init_stock("AAPL")` to create the stock mint, vault, and reserve.
* Creates a BUY proposal.
* Confirms that the BUY is rejected before quorum.
* Adds enough approvals and executes the BUY.
* Mints the corresponding shares into the circle's stock vault.
* Creates and executes a SELL proposal.
* Burns the shares and pays the proceeds back to the circle treasury.

The expected result is:

```text
8 passing
1 intentionally-failing step
```

The intentionally failing step represents the under-quorum rejection test. The failure is asserted behavior, not a program bug.

---

## 3. Get the IDL for the Frontend

After a successful build, Solana Playground generates:

```text
target/idl/circlevest.json
```

Download the file from Playground's file explorer by right-clicking it and selecting **Download**, or copy its contents.

Place it in this repository at:

```text
target/idl/circlevest.json
```

The file should be relative to:

```text
package.json
```

The frontend depends on this generated Anchor IDL to interact with the deployed program.

---

## 4. Run the Frontend

Install the frontend dependencies:

```bash
npm install
```

Create a `.env` file in the project root:

```env
NEXT_PUBLIC_RPC_URL=https://api.devnet.solana.com
```

Start the Next.js application:

```bash
npm run dev
```

Open:

```text
http://localhost:3000
```

Connect a wallet configured for Solana Devnet.

---

## 5. Load a Circle

The circle address is not fixed.

It is a PDA derived from:

```text
creator public key + circle name
```

You can obtain the address from the test run logs or derive it with:

```js
PublicKey.findProgramAddressSync(
  [
    Buffer.from("circle"),
    creatorPubkey.toBuffer(),
    Buffer.from(circleName)
  ],
  programId
)
```

Paste the resulting address into:

```text
CIRCLE ADDRESS
```

and select:

```text
Load Circle
```

---

## 6. Demo Flow

Once the circle is loaded, the complete stock workflow can be demonstrated from the UI.

### Initialize Stock

Enter a stock symbol such as:

```text
AAPL
```

and click **Init Stock**.

Initialize each symbol once.

### Propose a Trade

Create a BUY or SELL proposal and specify the amount and price per share.

```text
Symbol: AAPL
Direction: BUY
Amount: 200 USDC
Price/share: 250
```

### Approve

Connect each eligible member wallet and approve the pending trade.

### Execute

Once the number of approvals reaches the circle's quorum, the **Execute** action becomes available.

Executing the proposal settles the trade through the Solana program.

---

# What the Demo Proves

The demo demonstrates that funds are not controlled by a single member wallet.

Withdrawals, BUY trades, and SELL trades require proposer and quorum approvals, with the final authorization enforced by the Solana program rather than the frontend.

The stock trading environment is simulated. There is no Devnet liquidity for real tokenized equities in the current implementation.

However, the on-chain asset flow is real within the simulated environment. Stock tokens and treasury assets remain inside PDAs controlled by the CircleVest program throughout the demonstrated workflow.

---

# Current Implementation

| Feature                       | Status |
| ----------------------------- | ------ |
| Circle creation               | ✅      |
| Member joining                | ✅      |
| Contributions                 | ✅      |
| Circle treasury               | ✅      |
| Quorum governance             | ✅      |
| Withdrawal proposals          | ✅      |
| Withdrawal execution          | ✅      |
| Stock initialization          | ✅      |
| Tokenized stock mint          | ✅      |
| Stock vault                   | ✅      |
| Stock reserve                 | ✅      |
| BUY proposals                 | ✅      |
| BUY approvals                 | ✅      |
| BUY execution                 | ✅      |
| SELL proposals                | ✅      |
| SELL approvals                | ✅      |
| SELL execution                | ✅      |
| Trade expiry                  | ✅      |
| Duplicate approval protection | ✅      |
| Account validation            | ✅      |
| Frontend stock initialization | ✅      |
| Frontend trade proposals      | ✅      |
| Frontend trade approvals      | ✅      |
| Frontend trade execution      | ✅      |
| Anchor integration tests      | ✅      |

---

# Running Locally

Install dependencies:

```bash
npm install
```

Build the Anchor program:

```bash
anchor build
```

Run the test suite:

```bash
anchor test
```

The current test suite should report:

```text
8 passing
```

The frontend depends on the generated Anchor IDL:

```text
target/idl/circlevest.json
```

Therefore, run:

```bash
anchor build
```

before working with the frontend if the generated IDL is not already present.

---

# Current Scope

The current stock system is a **simulated tokenized-stock environment**.

Prices are supplied as part of the trade proposal rather than being pulled from a live stock-price provider.

This allows CircleVest to demonstrate the core mechanics of:

* Collective stock ownership
* On-chain portfolio custody
* Quorum-based trading
* Tokenized stock positions
* Program-controlled execution

without introducing external market-data dependencies into the current milestone.

---

# Limitations

### Simulated pricing

The current implementation does not yet connect to a live stock-price oracle or brokerage.

### Portfolio valuation

The system tracks stock token balances and treasury assets but does not yet provide a complete live portfolio valuation layer.

### Contribution schedules

Weekly, biweekly, and monthly contribution settings are stored, but automated deadline enforcement is not currently implemented.

### Member management

Member removal and non-payment handling are not currently implemented.

---

# Future Development

Potential next steps include:

* Live stock pricing
* Real tokenized-stock infrastructure
* Portfolio valuation
* Multiple simultaneous stock positions
* Portfolio performance tracking
* Automated contribution schedules
* Member removal and non-payment handling
* Rotating payouts
* Richer portfolio analytics
* Notifications
* Improved mobile experience
* Voice-based circle creation
* AI-assisted circle constitution creation
* Additional Solana ecosystem integrations

---

# The Vision

Most stock investing platforms assume an individual investor.

Most savings circles assume a trusted person holding the group's money.

CircleVest combines the two.

A group can pool capital, collectively decide what to invest in, and hold tokenized stock positions through a program-controlled Solana portfolio.

**The members govern the portfolio.**

**The program controls the assets.**

**The circle owns the investment.**
