# KwesPay on NEAR

Non-custodial payment contract for [KwesPay](https://docs.kwespay.xyz). Merchants price in their own currency, customers pay in NEAR or NEP-141 stablecoins, and funds go straight to the merchant's wallet.

Live on testnet at `pay.kwespay.testnet` (1% fee).

## How a payment works

1. The KwesPay backend quotes the payment and signs its terms with Ed25519.
2. The customer's wallet pays the contract: `ft_transfer_call` for tokens, `pay_near` for NEAR.
3. The contract checks the signature, pays the merchant, sends the fee to KwesPay and refunds any overpayment.
4. A `payment_completed` event confirms settlement.

## Pay from any chain with NEAR Intents

KwesPay lets a customer pay an invoice with an asset the merchant doesn't accept, such as XLM or BTC. [NEAR Intents](https://near-intents.org) converts the payment and delivers the merchant's asset.

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant Backend as KwesPay backend
    participant OneClick as 1Click
    participant Intents as intents.near
    participant Contract as KwesPay contract
    participant Merchant

    Backend->>OneClick: Request quote with signed terms
    OneClick-->>Customer: Deposit address
    Customer->>OneClick: Send XLM on Stellar
    OneClick->>Intents: Solvers fill in the merchant's asset
    Intents->>Contract: ft_withdraw with msg = signed terms

    alt Terms valid
        Contract->>Merchant: Amount paid, fee sent to KwesPay
    else Expired, underpaid, duplicate or wrongly signed
        Contract-->>Intents: Full amount returned
        Intents-->>Customer: Refunded through 1Click
    end
```

- **The terms travel with the money.** The backend signs the invoice for `customer = intents.near` and asks 1Click to deliver with those terms as `customRecipientMsg`. `intents.near` hands the message to the contract unchanged as the withdrawal `msg`, and the contract settles it like any other payment: same signature check, same fee, same `payment_completed` event.
- **Nothing is lost on rejection.** An expired, underpaid, duplicate or wrongly signed delivery is refused by `ft_on_transfer`. The full amount goes back to the sender's Intents balance, so 1Click can refund it.
- **No contract change was needed.** The same code serves wallet payments and Intents deliveries.
- **Every delivery is checked.** For merchants paid on other chains, for example USDC on Base, 1Click delivers to the merchant directly. KwesPay verifies every signed 1Click quote and the on-chain transfer before it marks the invoice paid.

`integration-tests/tests/intents.rs` runs the **deployed `intents.near` code** (hash `BtA1BEFNS619KkvXFsgcpQ21Tb5yMm32aaUkn7xNothk`) against this contract in a sandbox:

| Test | Result |
| --- | --- |
| Delivery through `intents.near` | Merchant receives the amount, KwesPay the fee, the payment is recorded with `customer = intents.near` |
| Expired, wrong customer, underpaid, already paid | Sender's Intents balance restored in full; merchant and fee untouched |
| Overpaid delivery | Merchant paid exactly; only the excess returns |
| Delivery with 100 TGas | Settles |

```bash
./scripts/fetch_intents_verifier.sh
cargo test -p kwespay-near-integration-tests --test intents -- --test-threads=1
```

Developers reach cross-chain payments through [`@kwespay/client`](https://www.npmjs.com/package/@kwespay/client) (`checkoutFromAnotherAsset()`) and the KwesPay checkout widget.

## Security

- Every term is signed: payment ID, merchant, wallet, token, amount, deadline, customer, contract and network.
- Funds only go to the merchant's registered wallet, and a payment can't be paid twice.
- No admin withdrawal or upgrade path in the code. A test fails the build if that changes.
- Payouts a merchant can't receive yet are held for that merchant, not lost.
- Admin actions need a full-access key. Fee increases wait 24 hours and are capped at 10%.

## Usage

**Token:** call `ft_transfer_call` on an approved token with `receiver_id` set to the contract and `msg` set to the signed terms from the KwesPay API. Attach 100 TGas.

**NEAR:** call `pay_near({ "args": <terms> })` with at least `amount + fee` attached.

```json
{ "payment_id": "<64 hex>", "vendor_id": "vend-a", "vendor_wallet": "shop.near",
  "amount": "1000000", "deadline_ms": "1760000900000", "signature": "<128 hex>" }
```

`amount` is what the merchant receives, in base units. Fee = `amount × platform_fee_bps ÷ 10000`. Read it with `get_config`, `compute_fee` or `compute_total`.

The signed message format is implemented in `contracts/payment/src/auth.rs`, with a reference signer in `scripts/sign_authorization.py`.

## Development

```bash
(cd contracts/payment && cargo near build non-reproducible-wasm)
(cd contracts/mock-ft && cargo near build non-reproducible-wasm)
./scripts/fetch_intents_verifier.sh
cargo test --workspace -- --test-threads=1
```

Tests include unit and property tests plus end-to-end tests on a nearcore sandbox, including deliveries through `intents.near`. `contracts/mock-ft` is a test-only token; never deploy it.

**Deploying:** build the wasm, deploy and call `new` in one transaction from the contract account, run `storage_deposit` on each approved token, then hand ownership to a multisig. Removing every access key makes the code immutable and can't be undone.

## Contact

[arthur@kwespay.xyz](mailto:arthur@kwespay.xyz) · [docs.kwespay.xyz](https://docs.kwespay.xyz)
