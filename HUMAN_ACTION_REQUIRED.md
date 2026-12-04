# Human actions for the DKM demo

The source cleanup does not require any credentials or provider account from you.
To demonstrate the current wallet-only flow:

1. Start Docker/PostgreSQL, then start the backend and frontend using the root
   README's local setup instructions.
2. In MetaMask, select Polygon Amoy (chain ID 80002) and connect a test account.
3. Make sure the seller has test POL for gas and the buyer has both test POL and
   the exact MockUSDC used by the active marketplace.
4. Use separate seller and buyer accounts to upload/mint, list, purchase, and
   verify the protected download.
5. Test access from a third account that did not buy the asset.
6. If demonstrating auctions, use separate bidder accounts and follow the
   contract's actual bid, finalization, and refund rules.
7. Share only public transaction hashes and sanitized screenshots. Never share
   seed phrases, private keys, API secrets, or full environment files.

Before presenting, verify the network, contract addresses, token balance, and gas
estimate in the running application. Test POL is not real POL; MockUSDC is not
redeemable USDC. A wallet payment records the marketplace action on the testnet;
it does not convert fiat or represent a real-money settlement.
