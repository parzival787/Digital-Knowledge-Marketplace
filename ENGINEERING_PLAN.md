# DKM engineering scope

## Current demo scope

The local college demo uses the existing wallet-based marketplace flow on Polygon
Amoy. Buyers sign marketplace transactions in MetaMask, pay the configured test
MockUSDC, and use test POL for gas. The demo also includes minting, fixed-price
listings, auctions, protected downloads, semantic search, and research experiments.

The active checkout is direct wallet-to-contract. Fiat checkout, on-ramp conversion,
and seller fiat payouts are outside the current demo.

## Remaining hands-on acceptance

- Start the local database, backend, and frontend using the repository setup guide.
- Confirm the active chain, marketplace, and MockUSDC addresses from the app's
  capability/readiness endpoint and the deployed Amoy contracts.
- Use separate seller and buyer test wallets to mint, list, buy, and download.
- Repeat access checks from a wallet that did not purchase.
- Exercise auction bidding, finalization, and eligible refunds with test accounts.
- Save only sanitized screenshots and public transaction hashes.
- Report actual observations separately from automated or historical test results.

## Boundaries

This plan does not authorize a deployment, a contract-address change, a mainnet
transaction, or real-money checkout. Preserve the deployed KnowledgeAsset and
marketplace contracts and all existing entitlements. Local source changes are not
evidence that deployed bytecode changed.
