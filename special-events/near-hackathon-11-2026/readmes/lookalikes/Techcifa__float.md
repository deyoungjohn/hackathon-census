# Float

A shared house account where an assistant can pay bills but can't break the house rules.

Three roommates share $600. Clerk, the assistant, pays bills from it. The rules:

1. Clerk can only pay someone on the house list.
2. A standing bill, like internet, pays right away up to its saved amount.
3. Any other payment over $100 waits until a second roommate agrees. The money is held until then, so it can't be spent twice.
4. Groceries stop at $400 a month.
5. Clerk can spend, but cannot agree to or decline anything.

## Try it

```sh
python3 -m http.server 4173
```

Open http://127.0.0.1:4173 for what the account does, then Open the house. Press Run on each item under "Sample activity", top to bottom:

1. Clerk pays QuickMart $200. Rejected, because QuickMart isn't on the list.
2. Clerk pays FiberNet $110. Settled, because it's a standing bill.
3. Ada logs $80 of groceries. Settled.
4. Grace logs a $120 dinner. Pending. $120 is held. The account still has $410.
5. Lin agrees. Settled. $290 left.

Use "Signed in as" at the top right to switch people. Grace can't approve her own dinner, and Clerk can't approve anything.

## Code

- `src/policy.js` has the rules. The page in `src/app.js` uses them.
- `contract/src/lib.rs` is the same rules as a NEAR contract (near-sdk 5). The rules are in the contract, not in Clerk's key. Clerk should hold a function-call key that can only call `spend`. Even a full-access key still can't skip the rules.
- The contract keeps the balance as a number in cents. It doesn't hold or send real tokens yet. Adding USDC would mean accepting it through `ft_on_transfer` and sending it with `ft_transfer` when a payment settles.

## Tests

```sh
node --test            # rules, Node 20+
node demo/story.mjs    # the five steps as text
cd contract && cargo test
```
