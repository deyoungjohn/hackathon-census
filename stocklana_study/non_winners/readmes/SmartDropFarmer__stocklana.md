# STOCKLANA

**Earn fees while buying or selling tokenized stocks.**

STOCKLANA is a USD-first limit-order experience for tokenized stocks on Solana. It makes the NVDAx/SOL Meteora DLMM pool easier to use for people who think in dollars rather than pool-pair prices.

## Live demo

https://stocklana-mvp.adrianmagallon.chatgpt.site

## What it does

- Sets NVDAx buy and sell limit orders in USD.
- Converts the USD target to the NVDAx/SOL pool price for Meteora DLMM.
- Uses Phantom for transaction approval.
- Displays connected-wallet balances and 25%, 50%, 75%, and 100% amount controls.
- Tracks execution progress, remaining amount, and accrued fees.
- Lets users prepare a market completion for an unfinished order with a chosen slippage limit.
- Lets users withdraw executed assets and accrued fees after an order is filled.

## How it works

Buy orders convert USDC to SOL through Jupiter before creating a Meteora DLMM limit order. Sell orders deposit NVDAx directly. Every transaction requires an explicit Phantom approval.

The app uses the live NVDAx/SOL Meteora DLMM pool:

`FCn5zw4gAcfRpQgst5ThFuzBGXbbJ6RocVErgC4vJ9j1`

## Run locally

```bash
npm install
npm run dev
```

Open the local URL shown in the terminal. A Phantom wallet on Solana mainnet is required to use on-chain actions.

## Built with

- Solana
- Meteora DLMM SDK
- Jupiter Swap API
- Phantom
- React and Vinext

## Hackathon

Built for the Solana Stocklana Hackathon main track.
