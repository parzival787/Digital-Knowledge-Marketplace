# DKM frontend

This Next.js 14 / React / TypeScript application presents the knowledge marketplace and coordinates backend requests with MetaMask transactions. Backend APIs enforce account/download authorization, while contracts enforce token settlement and access records.

## Run and configure

From `frontend/`:

```powershell
npm ci
npm run dev
```

Open http://localhost:3000 with the backend available on port 8000. Use the existing `.env.local` for public configuration and keep it consistent with the backend deployment. `NEXT_PUBLIC_BACKEND_URL` selects the API endpoint; `NEXT_PUBLIC_WC_PROJECT_ID` configures WalletConnect. Anything prefixed `NEXT_PUBLIC_` can reach the browser: never put private keys, Pinata JWTs or the content master key there.

For a production preview:

```powershell
npm run build
npm run start
```

Stop the previous preview before restarting. `next start` serves a built version; editing source alone does not update it. Rebuild/restart, then refresh the browser.

## Essential pages

| Route / source | What the user does |
| --- | --- |
| `/` - [app/page.tsx](app/page.tsx) | Welcome and entry to signup/login. |
| `/signup`, `/login` - [app/signup/page.tsx](app/signup/page.tsx), [app/login/page.tsx](app/login/page.tsx) | Create an account or log in; Google availability depends on backend configuration. |
| `/account` - [app/account/page.tsx](app/account/page.tsx) | Manage account/session and verify ownership of the connected wallet. |
| `/dashboard` - [app/dashboard/page.tsx](app/dashboard/page.tsx) | View account uploads and activity, resume drafts and recover completed mints. |
| `/mint` - [app/mint/page.tsx](app/mint/page.tsx) | Analyze, review, upload, sign registration and link the confirmed token. |
| `/marketplace` - [app/marketplace/page.tsx](app/marketplace/page.tsx) | Browse assets, list/cancel, review a quote, purchase access and download authorized content. |
| `/search` - [app/search/page.tsx](app/search/page.tsx) | Search published assets by meaning and filters, then open the selected asset. |
| `/auctions` - [app/auctions/page.tsx](app/auctions/page.tsx) | Browse auctions, bid, finalize and withdraw outbid refunds. |
| `/research` - [app/research/page.tsx](app/research/page.tsx) | Read retained QAOA/VQC benchmark results and limitations. |
| `/status` - [app/status/page.tsx](app/status/page.tsx) | Inspect service readiness and available capabilities. |

`/funding` currently redirects to the marketplace. Diagnostic pages and retained provider components are not the primary customer flow.

## Essential components and integration files

| File | Responsibility |
| --- | --- |
| [app/layout.tsx](app/layout.tsx) | Root layout and provider composition. |
| [components/layout/AppShell.tsx](components/layout/AppShell.tsx) | Controls the authenticated application shell and entry flow. |
| [components/layout/Navbar.tsx](components/layout/Navbar.tsx) | Navigation to application features. |
| [providers/AuthProvider.tsx](providers/AuthProvider.tsx) | Loads session/account state and exposes wallet-verification state to components. |
| [providers/Web3Provider.tsx](providers/Web3Provider.tsx) | Wallet and chain providers used by wagmi/RainbowKit. |
| [components/auth/AuthForm.tsx](components/auth/AuthForm.tsx) | Shared login/signup form and authentication feedback. |
| [components/wallet/WalletButton.tsx](components/wallet/WalletButton.tsx) | Wallet connection control. Connecting alone does not verify account ownership. |
| [components/marketplace/AssetCard.tsx](components/marketplace/AssetCard.tsx) | Main asset actions: listing, cancellation, quote review, purchase, access check and download. |
| [components/marketplace/AuctionPanel.tsx](components/marketplace/AuctionPanel.tsx) | Auction creation, token approval/bidding, countdown, finalization and refund withdrawal. |
| [components/marketplace/LegacyListing.tsx](components/marketplace/LegacyListing.tsx) | Keeps old-listing actions directed to the original marketplace. |
| [lib/api/client.ts](lib/api/client.ts) | Shared backend request handling and session-aware calls. |
| [lib/api/backend.ts](lib/api/backend.ts) | Document/search API types and helpers, including protected download handling. |
| [lib/api/quotes.ts](lib/api/quotes.ts) | Obtains/accepts purchase terms and validates buyer, network, token, listing and amount. |
| [lib/api/capabilities.ts](lib/api/capabilities.ts) | Reads verified market/payment capabilities and gates unavailable routes. |
| [lib/blockchain/contracts.ts](lib/blockchain/contracts.ts) | Contract instances and current/legacy market selection. |
| [lib/blockchain/paymentToken.ts](lib/blockchain/paymentToken.ts) | Payment-token profile, decimal parsing and display. Uses integer base units for settlement. |
| [lib/blockchain/purchaseSafety.ts](lib/blockchain/purchaseSafety.ts) | Listing preflight, gas preparation and receipt verification with two confirmations. |
| [lib/blockchain/amoyFees.ts](lib/blockchain/amoyFees.ts) | Amoy fee estimation and the observed minimum priority-fee floor. |
| [lib/blockchain/auctionDuration.ts](lib/blockchain/auctionDuration.ts) | Converts whole minutes/hours into seconds; validates 2 minutes through 720 hours. |
| [lib/blockchain/useKnowledgeAssets.ts](lib/blockchain/useKnowledgeAssets.ts), [lib/blockchain/useMarketplace.ts](lib/blockchain/useMarketplace.ts) | Reusable registry/market reads and wallet actions. |

Contract ABI and address data live in [contracts](contracts/abi/README.md). Reusable visual primitives live in `components/ui`; they do not enforce payment or access policy.

## Buyer flow and transaction states

1. Log in, connect MetaMask on Amoy (80002), and complete the wallet-signature challenge.
2. Open an active listing and review its five-minute purchase quote. It does not reserve the asset.
3. Hold enough MockUSDC for the price and test POL for gas. POL's displayed dollar estimate does not pay a USDC listing.
4. Approve the marketplace to spend the required token amount if allowance is insufficient. Approval alone is not a purchase.
5. Submit the purchase. The shared helper verifies a successful receipt and canonical block information after two confirmations.
6. Check access and request the protected download. The backend independently verifies authorization and content integrity.

A rejected wallet prompt, a submitted hash, an included successful transaction and a verified download are different states. After a timeout, inspect the existing transaction/access before sending another payment.

## Seller and auction behavior

Upload and mint are separate operations. A saved draft can be resumed after wallet rejection or interrupted confirmation; an advanced token link must match its creator and CIDs.

Auction creation accepts integer minutes or hours between 2 minutes and 720 hours (30 days). The initial value remains 24 hours. For a two-minute demo, enter `2` and select `Minutes`. Wallet delays consume part of a short auction's window because timestamps come from the chain.

Bids move tokens into the marketplace. Outbid refunds require withdrawal; elapsed time does not automatically finalize an auction. The winning buyer receives access entitlement. Existing registration NFT ownership is retained.

## Scope and verification

The current UI uses direct wallet payments on Polygon Amoy. Buyers pay with the configured test MockUSDC and use test POL for gas. Fiat checkout and seller payouts are not active. Production search uses MiniLM/cosine/MMR; the research page displays separate simulator results.

```powershell
node --test tests/*.test.mjs
npx tsc --noEmit
npm run build
```

[tests/README.md](tests/README.md) describes the regression files. Focused coverage includes purchase safety, exact token amounts, legacy markets, mint recovery, wallet fees and duration boundaries. See [../TEST_EVIDENCE.md](../TEST_EVIDENCE.md) for the dated run; these checks do not replace a complete browser/MetaMask demonstration.

## Common problems

| Symptom | Action |
| --- | --- |
| Old duration form or stale UI | Rebuild/restart a production preview and refresh. |
| Insufficient USDC despite POL balance | Fund the configured Amoy mock payment token; keep POL separately for gas. |
| Gas tip below minimum | Use the shared Amoy fee preparation and a functioning RPC; do not lower the tip below the node's requirement. |
| Download fails after access is verified | Check backend/gateway response and saved key records; do not purchase again. |
| Old listing cancellation fails | Confirm the action targets its original market and the connected seller wallet. |
