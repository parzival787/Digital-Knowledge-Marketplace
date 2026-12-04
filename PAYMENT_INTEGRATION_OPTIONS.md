# Future payment options — research only

The current DKM demo uses direct wallet transactions on Polygon Amoy with the
marketplace's configured MockUSDC. It does not collect fiat or convert currencies.
This file describes future design considerations only; it does not indicate that
any external payment integration is enabled.

## Possible routes

| Goal | Possible route | Requirements |
|---|---|---|
| INR UPI or cards | An approved payment gateway | Merchant approval, supported methods, backend credentials, signed events, refunds, reconciliation, and legal review |
| Fiat payment with seller receiving crypto | An approved on-ramp or a funded settlement model | Country and token eligibility, actual crypto delivery or treasury inventory, signer protection, gas, and canonical purchase verification |
| Other cryptocurrencies | A supported swap/bridge route followed by a marketplace purchase | Supported chains/tokens, liquidity, reviewed quotes, slippage, approvals, and source/destination gas |
| Seller receives fiat | A separate off-ramp or payout route | Seller onboarding, supported country/currency, conversion fees, payout verification, and refund handling |

A payment gateway's fiat settlement is not itself a fiat-to-crypto conversion.
Provider or bridge success must not be treated as a marketplace purchase or access
entitlement. A fiat transaction recorded on-chain would be an attestation of an
off-chain payment, not proof produced by the blockchain payment rails.

## Requirements before implementing any route

1. Decide supported countries, buyer payment methods, seller payout currency, and
   accepted blockchain token/network.
2. Obtain written approval for this marketplace use case and exact flow.
3. Show a fresh quote with asset price, all external fees/taxes, total payer cost,
   seller proceeds, expiry, and refund terms.
4. Bind the order to the verified user, wallet, asset, amount, and destination.
5. Verify delivery and settlement independently; handle retries, duplicate events,
   failures, refunds, chargebacks, and concurrency.
6. Keep sensitive payment and identity information off-chain. Record only the
   minimum non-sensitive references needed for audit.
7. Validate with sandbox and controlled end-to-end tests before any production use.

For the present demo, test POL covers gas and the configured MockUSDC covers the
asset price. A lower asset price does not reduce gas in the same proportion.
