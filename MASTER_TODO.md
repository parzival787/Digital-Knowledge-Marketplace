# DKM demo checklist

## Source scope

- [x] Keep the current app payment path wallet-based.
- [x] Remove the unused third-party on-ramp integration and its provider-specific
  UI, tests, deployment scripts, and documentation from the proposed GitHub change.
- [x] Preserve direct MockUSDC purchases, MetaMask signing, auctions, deployed
  contract addresses, and buyer entitlements.
- [ ] Review and approve the cleanup pull request before merging.

## Live demo work for the project owner

- [ ] Start PostgreSQL/Docker, backend, and frontend locally.
- [ ] Confirm MetaMask is on Polygon Amoy (80002).
- [ ] Confirm test POL for gas and the active marketplace's exact MockUSDC balance.
- [ ] Demonstrate mint/list/purchase/download with separate test accounts.
- [ ] Demonstrate that a non-buyer cannot download the protected asset.
- [ ] Demonstrate auction bidding and the contract-supported close/refund flow.
- [ ] Save sanitized screenshots and public transaction hashes; mark unrun steps
  honestly.

## Outside the current demo

Fiat checkout, UPI/card collection, currency conversion, seller fiat payouts,
mainnet deployment, and production custody/compliance remain future work. Do not
claim these are implemented or tested.
