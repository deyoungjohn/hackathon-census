# Unsell

- Source: https://hackathons.solana.com/hackathons/stocklana/projects/2def747e-8743-4dc3-8b2c-e365f2882031
- Retrieved: 2026-10-23
- Status: Submitted (non-winner, public)
- Builder: @bprime
- Wallet: `EVvm1vXSd11waUMyEN8EV7u5oUDPip9szuhZQwTq6K5z`
- Submitted: 2026-09-25T19:35:52.470Z
- GitHub: https://gitlab.com/Bprime/unsell
- Bounty tracks: Best Use of PreStocks, Best use of Pyth market data

---

## Platform page text (verbatim)

# Unsell

Borrow against your tokenized stocks instead of selling them — and stop overpaying. Unsell reads every stock-backed loan on Solana, re-prices it from the lenders' own accounts, and moves it to the cheapest safe lender in one transaction you sign.

@bprime

·

Stocklana

·

Sep 25, 2026

GitHub

## Competing In

Best Use of PreStocks

$10,000

Best use of Pyth market data

3 months of Pyth Pro access

## About

# THE PROBLEM, IN NUMBERS WE MEASURED TODAY

About

$13.3M

is borrowed against tokenized stock on Solana, across roughly

3,349 loans

on Kamino's xStocks market, Kamino's Sentora market, and Jupiter Lend.

Most of it pays

5.8–5.9% a year

. The same collateral borrows at

0.70%

one market over, because almost nobody is using that pool.

Nobody sees this, because every lender shows you only its own book.

Moving the first

$1M

into the cheaper market saves about

$49K a year

; the saving peaks near

$205K

and then falls as the pool fills, which is why we never quote a fixed rate.

# WHAT UNSELL DOES

### Loan Checkup

Paste any address, no wallet needed.

It finds every loan on all three venues and says in plain words:

- What it costs a year

- How far the price can fall before someone sells your stock

- What that sale would cost you

### Get Cash

Borrow against tokenized stock, routed to the venue that is cheapest

after your own borrow moves the rate

.

### Move

Refinance atomically:

Flash-borrow → repay → withdraw → redeposit → re-borrow → swap → repay the flash loan.

One signature.

### Repay and Withdraw

With the withdrawal refusing, in words, any amount the lender would reject.

### Earn

The same comparison read backwards.

A pool is cheap to borrow from because nobody borrows from it, which is exactly why it pays a depositor almost nothing:

- USDC on the main market:

4.71%

- PYUSD on Sentora:

0.07%

$7.0M

sits in the one that pays least, earning roughly

$326K a year less than it could

.

We show both sides because both are true.

### Supply

Deposit and redeem without an obligation, so the receipt lands in your own wallet,

unpledged and not liquidatable

.

### Where This Collateral Is Safest

Two markets lend against the same stock on terms that are not the same.

At

70% LTV

, a SPYx loan is sold after:

Market

SPYx Price Fall Before Sale

Kamino Main

6.7%

Sentora

11.4%

Jupiter Lend

17.6%

Nobody surfaces this; it was sitting in reserve configs the whole time.

---

## Long description (submission field)

$39
