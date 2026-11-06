# Overflow

- Source: https://hackathons.solana.com/hackathons/stocklana/projects/78e78e10-225d-46a9-b812-13d12e318937
- Retrieved: 2026-10-23
- Status: Submitted (non-winner, public)
- Builder: @sambhav
- Wallet: `Dhfb27g8S5khRnuGWbwPuKac57ktBp2BAFaYFdeTW1Br`
- Submitted: 2026-09-25T12:28:59.654Z
- GitHub: https://github.com/sambhav999/Overflow
- Demo: https://drive.google.com/file/d/19LvB0lssv755IpwRsECl5nzPzVmk3U7i/view?usp=sharing
- Bounty tracks: Best Use of PreStocks

---

## Platform page text (verbatim)

# Overflow

Overflow is the programmable income layer for tokenized assets protecting principal, isolating genuine earnings, and allowing only those earnings to flow into PreStocks under policy-controlled execution, with Proof of Preservation recorded on Solana.

@sambhav

·

Stocklana

·

Sep 25, 2026

GitHub

Demo

## Competing In

Best Use of PreStocks

$10,000

## About

Overflow is built around a simple idea: if an asset generates income, that income should be programmable without putting the original principal at risk.

The product separates protected principal from genuine earnings and applies a Capital Policy before anything is allowed to move.

For example, a user can define a rule like:

“If available earnings are above $10, allocate them to OpenAI PreStocks only if the execution premium is below 5%.”

Before execution, Overflow shows exactly what is happening: how much principal is protected, how much is actually available as earnings, the reference price, executable quote, premium, route cost, and whether the policy passes.

The core of the system is the Capital Firewall. It answers a question most automated investing flows don’t explicitly answer:

Is this value actually safe to deploy?

That matters because not every balance increase is income. In our demo, a 10:1 stock split could make a naive system interpret roughly 90% of a position as extractable value even though no new economic value was created. Overflow detects the corporate action and retains the position instead of moving funds.

Our main execution invariant is:

$10,000 protected → $186.40 deployable earnings → $0 protected principal consumed

If a policy passes, only the authorized earnings can move. If it fails, nothing moves and the protected principal remains untouched.

After execution, Overflow creates a Proof of Preservation that records the protected principal before and after, the earnings authorized, amount deployed, destination received, policy evidence, and transaction proof.

For pre-IPO exposure, Overflow integrates PreStocks exclusively. The goal is to create a recurring path from onchain income into private-market exposure. Instead of repeatedly allocating fresh principal, users can define rules that let generated earnings flow into PreStocks while the capital that produced those earnings remains protected.

Onchain assets → earnings → Capital Firewall → PreStocks

Overflow is running on Solana devnet for Stocklana. The submitted build includes the Capital Firewall, policy flow, and Proof of Preservation. Where production market infrastructure is not available on devnet, Judge Mode uses clearly identified deterministic market inputs while keeping the underlying Overflow logic and Solana proof flow verifiable.

The larger thesis behind Overflow is straightforward:

Tokenized assets made ownership programmable. Overflow makes the income they generate programmable.
