# Payment scope and checklist

## Current college demo

- [x] Direct wallet-based payment through MetaMask.
- [x] Polygon Amoy test network (chain ID 80002).
- [x] The active marketplace's configured MockUSDC is used for the asset price.
- [x] Test POL is used for gas.
- [x] Purchase entitlement is verified against marketplace state on-chain.
- [x] Auction bids and settlement use the deployed marketplace contracts.

The buyer must hold the exact MockUSDC token accepted by the active marketplace.
POL covers gas and does not pay the asset price. A successful wallet-funding action
does not reserve a listing or grant asset access.

## Still needed for the local demonstration

- [ ] Run signed seller/buyer tests for mint, listing, purchase, and download.
- [ ] Confirm a non-buyer is denied protected download.
- [ ] Run an auction lifecycle with separate test bidder accounts.
- [ ] Record public transaction hashes and sanitized screenshots.

## Future scope only

UPI/cards, fiat-to-crypto conversion, arbitrary crypto swaps, seller fiat payouts,
managed custody, and production payment reconciliation are not part of the current
demo. Any later payment method must show its complete fee quote, independently
verify its settlement, and never grant entitlement from a provider callback alone.
