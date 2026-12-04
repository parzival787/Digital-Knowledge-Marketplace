# Local DKM demo runbook

This runbook describes the current wallet-based college demo. It uses Polygon Amoy
(chain ID 80002), the deployed DKM marketplace and its configured test MockUSDC.
Test POL is used only for network gas. No fiat checkout or currency conversion is
part of this demo.

## Before starting

1. Start PostgreSQL and the backend using the repository's local setup instructions.
2. Start the frontend and open the local DKM URL.
3. In MetaMask, select Polygon Amoy and confirm the connected account.
4. Use test accounts and test tokens only. Never share a seed phrase or private key.

## Demo flow

1. Create an account or sign in.
2. Connect the seller wallet and upload a harmless sample document.
3. Review the assessment, mint the knowledge asset, and confirm the transaction.
4. List the asset at a test MockUSDC price.
5. Switch to a separate buyer wallet. Confirm it has enough MockUSDC for the price
   and enough test POL for gas and any token approval.
6. Review the purchase total and seller proceeds, then approve and purchase.
7. Confirm the marketplace transaction and entitlement. The buyer should be able to
   download the protected file; an unrelated wallet should not.
8. For an auction, create a separate asset/auction, place bids from separate
   accounts, and finalize or withdraw refunds only when the contract allows it.
9. Capture public transaction links and sanitized screenshots. Do not include
   wallet secrets, local credentials, or private document contents in screenshots.

A wallet balance of POL does not pay the asset price. Buyers need the exact
MockUSDC token configured for the active marketplace, plus POL for gas. A quote or
wallet-funding step does not reserve a listing or grant access. Only the confirmed
marketplace purchase/auction state grants the corresponding entitlement.

## Evidence

Record each step as PASS, FAIL, or NOT RUN. Include the account label, asset ID,
and public transaction hash where applicable. Do not report a flow as complete
until it has been observed with a signed transaction on the configured testnet.
