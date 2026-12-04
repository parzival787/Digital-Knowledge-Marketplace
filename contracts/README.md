# DKM smart contracts

This is the active Solidity/Hardhat project for knowledge registration, access purchases, auctions and fee distribution. The application uses Polygon Amoy (chain ID 80002) with a mock ERC-20 payment token and native test POL for gas.

## Core contracts

| File | What it stores or enforces |
| --- | --- |
| [contracts/KnowledgeAsset.sol](contracts/KnowledgeAsset.sol) | ERC-721 knowledge registration with content/metadata CIDs, creator, reference price, license, quality and active state. Current source minimum price is 10,000 six-decimal units (0.01 USDC). |
| [contracts/KnowledgeAssetSuccessor.sol](contracts/KnowledgeAssetSuccessor.sol) | Reads the fixed original token prefix 1-6 from the legacy registry and creates new registrations from 7 onward. Preserves old NFTs rather than copying ownership. |
| [contracts/Marketplace.sol](contracts/Marketplace.sol) | Fixed-price listings, cancellation, access purchases, funded-settlement support, auctions, bid escrow, refund credits and purchase counters. |
| [contracts/RoyaltySplitter.sol](contracts/RoyaltySplitter.sol) | Restricted marketplace-triggered distribution of platform fees, configured royalties and seller proceeds. |
| [contracts/MockERC20.sol](contracts/MockERC20.sol) | Test token with configurable decimals and externally callable mint. Its unrestricted issuance is suitable for the demo, not a production stablecoin. |
| [contracts/PaymentReceiptRegistry.sol](contracts/PaymentReceiptRegistry.sol) | Optional controlled audit-receipt recording. It does not replace marketplace purchase entitlement. |
| [contracts/interfaces](contracts/interfaces/README.md) | Interfaces and shared types used for cross-contract calls. |

A purchase grants access via `purchaseCount`/`hasPurchased`; the marketplace does not transfer the registration NFT to the buyer. An NFT registration does not establish legal copyright or document truth.

## Fixed-price purchase sequence

1. The seller registers content and lists the token with price and royalty recipients.
2. The buyer approves the payment-token allowance to the marketplace.
3. `buyAsset` verifies listing state, sale type, buyer/seller distinction and current seller ownership.
4. The contract closes the listing, clears its token mapping and updates purchase entitlement before external token calls.
5. Tokens move to the royalty splitter and proceeds are distributed. A transfer or distribution failure reverts the transaction's state changes too.
6. The success event/receipt and contract state support verification by the frontend/backend.

Backend quote expiry is an application guard: `buyAsset` does not take the quote ID or its expiry. There is no on-chain quote reservation. A failed included transaction may still consume POL gas.

## Auctions and refunds

`createAuction` records a positive reserve, seller and timestamps, requires the caller to own the token, and requires end time after start time. The frontend additionally limits duration to 2 minutes through 720 hours; the source contract does not impose that UI range.

`placeBid` accepts bids only during the auction window. The first must meet reserve and later bids must exceed the highest bid. Each bid transfers the full amount into escrow. The former highest amount is credited to `pendingRefunds`; it is not automatically sent back during the new bid.

`withdrawRefund` transfers an outbid bidder's refund credit. `endAuction` must be called after expiry: with a winner it records entitlement and distributes the winning escrow; with no bids it closes without payment. The contract has no general `cancelAuction` function. Finalization is a transaction, not a scheduled automatic job. Pausing affects finalization, while refund withdrawal and fixed-listing cancellation remain available.

## Fee arithmetic

For a price P in base units:

```text
platform fee = floor(P * platformFeeBps / 10000)
royalty_i = floor((P - platform fee) * recipientShareBps_i / 10000)
seller net = P - platform fee - sum(royalties)
```

At the recorded 500-bps platform rate and no royalties, a 0.01 USDC purchase sends 0.0005 to the treasury and 0.0095 to the seller. The buyer transfers the asset price and pays POL gas separately. Read the deployed splitter rate when quoting; example values are not a substitute for contract reads.

## Tooling and essential operational files

| File | Purpose |
| --- | --- |
| [hardhat.config.ts](hardhat.config.ts) | Hardhat 3 with Mocha/ethers toolbox; Solidity 0.8.37, optimizer 200, Shanghai target and Amoy network configuration. |
| [package.json](package.json), [package-lock.json](package-lock.json) | Node dependencies and locked installation. `npm test` is a placeholder; use the Hardhat command below. |
| [cents-deployment.json](cents-deployment.json) | Recorded successor deployment addresses, receipts and preserved legacy state. Use when reconciling frontend/backend settings. |
| [scripts/deploy-cents.mjs](scripts/deploy-cents.mjs) | Performs the successor/market/splitter transition. This sends transactions and is not a startup step. |
| [scripts/verify-deployment.ts](scripts/verify-deployment.ts) | Verifies configured deployed wiring. |
| [scripts/check-balance.ts](scripts/check-balance.ts) | Reads the configured signer's native gas balance; this is distinct from its ERC-20 balance. |
| [scripts/checkAsset.ts](scripts/checkAsset.ts), [scripts/checkCode.ts](scripts/checkCode.ts) | Asset state and deployed-code diagnostics. |
| [scripts/decode-error.ts](scripts/decode-error.ts) | Helps interpret contract revert data. |
| [test/README.md](test/README.md) | Reference for contract behavior, boundary, security and compatibility tests. |
| [AGENTS.md](AGENTS.md) | Contract-work instructions. |

Historical deployment scripts and Ignition examples are retained for reference; review their network and target before running them.

## Install, compile and test

From this directory, using a Node version compatible with the installed Hardhat version:

```powershell
npm ci
npx hardhat compile
npx hardhat test
npx tsc --noEmit
```

The recorded validation has 131 passing contract tests. Local tests establish covered behavior in the test environment; they do not prove every public-network transaction was completed. See [../TEST_EVIDENCE.md](../TEST_EVIDENCE.md).

## Deployed state and configuration

Private `contracts/.env` provides `ALCHEMY_AMOY_URL` and the signer `PRIVATE_KEY` for network operations. Keep those values local. Compilation alone does not deploy or upgrade any public contract.

The recorded current deployment is:

| Component | Amoy address |
| --- | --- |
| Successor registry | `0xCA6f1E6C08Dddda08e4288B8eFE07bF54f67AeD7` |
| Marketplace | `0xc1cfA63fDA41cD1Ee76B24F1D1B2b993661a67A5` |
| Royalty splitter | `0x36CAa5b59825a378664E75b5EFB30988F71901c0` |
| Mock payment token | `0x0bd22C54F90E7309dd5e7e73270Ac72d4cD74719` |

The mock token has six decimals and symbol `USDC`. It has no real-dollar redemption in this demo. Fund test POL separately for gas; test-token minting does not create POL.

Legacy markets still hold their historical listings and entitlements. Old actions must target those original markets. The successor's preserved prefix is bounded, so token identity includes chain, registry and token ID. Never discard old entitlement lookups or change app addresses solely because new code compiled successfully.

## Safe interpretation of results

The registry stores references; full encrypted files live off-chain and keys remain with the backend. Successful settlement cannot reconstruct deleted database/key records or unavailable pinned content. The contracts are a tested prototype without an independent production audit. Research simulator results are separate from contract execution.
