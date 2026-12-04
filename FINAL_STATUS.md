# DKM current status

The project is a local college demo centered on wallet-based blockchain purchases.
The current intended payment flow is MetaMask on Polygon Amoy (chain ID 80002),
with the deployed marketplace's configured MockUSDC for asset prices and test POL
for gas. Fiat checkout and currency conversion are outside this demo.

## Implemented project areas

- Account login and authenticated application navigation.
- Knowledge-asset upload, assessment, encryption, IPFS storage, minting, and
  protected download flow.
- Marketplace listings, direct wallet purchases, seller-side fee accounting, and
  on-chain access checks.
- Auctions, bids, settlement, and refund functions supported by the deployed
  contracts.
- Semantic search and separate QAOA/VQC simulator experiments.

## What still needs live demonstration

Use separate test wallets and record the actual outcomes for minting, listing,
purchase, access denial for a non-buyer, download, and auction lifecycle. These
steps require the local app, an Amoy RPC, MetaMask signatures, test MockUSDC, and
test POL. Historical automated results in TEST_EVIDENCE.md are dated evidence and
are not a fresh run for this cleanup.

## Safety and deployment boundary

No contract deployment or transaction was performed as part of the source cleanup.
Do not treat local Solidity changes as a deployed contract upgrade. Existing
contract addresses, NFT ownership, listings, and buyer entitlements must remain
unchanged.
