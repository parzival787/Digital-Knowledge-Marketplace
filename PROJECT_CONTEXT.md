# DKM project context

## Current payment and deployment scope

The current college demo is wallet-based on Polygon Amoy (chain ID 80002). MetaMask
signs direct marketplace transactions. The active marketplace's configured
MockUSDC pays asset prices; test POL pays network gas. Fiat checkout, on-ramp
conversion, seller fiat payout, and universal cryptocurrency routing are outside
the current demo.

Do not deploy or repoint contracts as part of ordinary frontend/backend work.
Preserve the deployed KnowledgeAsset and marketplace addresses, NFT ownership,
existing listings, auction state, and buyer entitlements. Local source or compiler
changes do not update deployed bytecode.

## Main application flow

1. A user creates an account or signs in, then connects a wallet.
2. A creator uploads a knowledge asset. The backend extracts text, assesses it,
   encrypts the file, stores the encrypted object through IPFS/Pinata, and records
   metadata needed for later access.
3. The creator mints/registers the asset on-chain and may list it at a chosen price.
4. Search uses semantic representations and ranking to find relevant assets.
5. A buyer approves the accepted MockUSDC when required and signs a marketplace
   purchase, or participates in an auction.
6. The contract records the transaction and purchase entitlement. The backend
   checks authorization before decrypting and returning a protected download.

## Technology areas

- Frontend: Next.js/React application with wallet connectivity and marketplace UI.
- Backend: FastAPI services, PostgreSQL with pgvector, authentication, upload,
  indexing, search, and entitlement-gated download.
- Smart contracts: Solidity contracts built and tested with Hardhat/viem tooling.
  The deployed Amoy contracts remain authoritative for current transactions.
- Content protection: AES-GCM encryption, per-file content keys wrapped by the
  configured backend master key, and BLAKE3 integrity/deduplication checks.
- Storage: IPFS content addressing with Pinata as the configured pinning service.
- Assessment/search: Ollama-based rubric assessment and MiniLM semantic embeddings;
  QAOA/VQC are separate offline simulator experiments, not live search or payment
  components.

## Testing and evidence

TEST_EVIDENCE.md records dated automated and read-only checks. Those records are
historical unless their date and exact command are stated; they are not proof of a
fresh run. DEMO_RUNBOOK.md describes the manual wallet-based acceptance flow.
Do not claim a live wallet transaction or download unless it has been observed.

## Working rules

Read AGENTS.md and contracts/AGENTS.md before relevant changes. Use a feature branch
for GitHub changes, keep unrelated local edits out of the PR, do not expose secrets,
and do not merge without approval.
