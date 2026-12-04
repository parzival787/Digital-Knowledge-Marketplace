# Production payment boundaries

## Current demo

The current local demonstration uses direct wallet payments on Polygon Amoy. The
buyer signs a marketplace transaction from MetaMask, uses the active market's
configured MockUSDC for the asset price, and holds test POL for gas. No fiat
checkout, currency conversion, or seller bank payout is active.

## What production would require

Production payment methods must be designed around supported geography, merchant
approval, the exact asset and seller model, and a clearly defined settlement
currency. A payment gateway may collect INR or card funds and settle fiat; this
does not mean it converts the proceeds to USDC. Conversion, custody, payout, and
blockchain purchase are distinct operations with separate fees and failure modes.

Before implementation, determine:

- Approved business use case and eligible customer regions.
- Supported payment methods, limits, fees, taxes, quote expiry, and refunds.
- Exact crypto token and network, destination-wallet proof, and delivery guarantees.
- How an unavailable listing or late capture is handled.
- Whether the seller is paid in crypto or fiat and who bears conversion costs.
- Signer custody, gas, monitoring, support, audit, and legal/compliance requirements.

A future route must show the full payer total before authorization, avoid charging
the buyer DKM's existing seller-funded fee a second time, and independently verify
the resulting marketplace purchase. A payment callback alone must not grant
entitlement. Do not place card, bank, or identity information on-chain.

## Existing wallet flow

A quote is not a reservation. The buyer must recheck availability and sign the
purchase. The canonical marketplace transaction and entitlement are authoritative.
Gas is separate from the asset price. Testnet acceptance is not production
settlement, currency conversion, or a guarantee of chain finality.

## Recovery expectations

Define durable idempotency, retries, transaction replacement, reconciliation,
refund ownership, chargeback handling, and operator review before collecting real
funds. Keep signed transaction checkpoints and access history. Do not turn a
provider's "completed" state into a purchase entitlement without verifying the
on-chain purchase.
