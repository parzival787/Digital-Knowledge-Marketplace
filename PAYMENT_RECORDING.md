# Optional payment receipt recording

The current marketplace purchase is already recorded by its on-chain transaction
and contract state. The optional receipt registry is a separate audit feature and
does not grant download access.

## Evidence boundary

Only a confirmed, canonical marketplace purchase should be eligible for an audit
record. A signed transaction hash alone is not confirmation. Do not record wallet
funding, a quote, a failed purchase, or an off-chain statement as a completed
marketplace sale. Keep private keys, card/bank details, identity data, and document
contents out of public chain events.

## Configuration boundary

Receipt recording is optional and remains gated by its deployment/configuration
state. It requires a dedicated recorder role and signer. Do not enable workers or
change contract addresses without reviewing the deployed registry and signer setup.

The registry is an audit trail; marketplace entitlement remains based on the
purchase/auction state of the marketplace contract. See SECURITY_NOTES.md and
DEMO_RUNBOOK.md for current boundaries.
