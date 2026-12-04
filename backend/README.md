# DKM backend

The FastAPI backend connects accounts, document processing, PostgreSQL/pgvector, encrypted Pinata storage and Polygon Amoy. It verifies access before decrypting a protected document. This guide covers the essential files for understanding and operating that flow.

## Start the backend

Run these commands from `backend/` with the existing database and private configuration:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

API reference: http://localhost:8000/docs. For development, add `--reload`; otherwise restart the process after editing Python or configuration. On a fresh setup, create the virtual environment and install `requirements.txt` first. The pgvector extension, configured Ollama model and cached MiniLM model must be available.

## Essential configuration

Use `.env.example` as a reference and keep real values in the ignored `.env`. Existing installations should preserve their configuration, particularly the master key.

| Setting | Purpose |
| --- | --- |
| `DATABASE_URL` | PostgreSQL connection; required, with no hard-coded password fallback. |
| `CONTENT_MASTER_KEY` | Base64-encoded 32-byte key used to wrap per-file encryption keys. Replacing it makes existing wrapped keys unusable. |
| `PINATA_JWT` | Backend-only credential for Pinata uploads. |
| `PINATA_GATEWAY` | Optional dedicated `name.mypinata.cloud` hostname, without a URL path. Preferred for retrieval. |
| `OLLAMA_BASE_URL`, `OLLAMA_MODEL` | Model service endpoint and assessment model. |
| `BLOCKCHAIN_RPC_URL`, `BLOCKCHAIN_CHAIN_ID` | RPC endpoint and intended network; the demo uses Amoy 80002. |
| `KNOWLEDGE_ASSET_ADDRESS`, `MARKETPLACE_ADDRESS` | Deployed registry and marketplace addresses. |
| `LEGACY_KNOWLEDGE_ASSET_ADDRESS`, `LEGACY_MARKETPLACE_ADDRESSES`, `LEGACY_TOKEN_LIMIT` | Preserve the reviewed original registry/market access boundary. |
| `FRONTEND_ORIGIN` | Exact browser origin accepted by authentication checks. |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI` | Optional Google authentication configuration. |

Do not send backend credentials to the frontend or commit them. Provider workers are optional and must be configured deliberately.

## Files to read first

| File | Responsibility and connection to the rest of the app |
| --- | --- |
| [main.py](main.py) | Creates FastAPI, registers routes/services, coordinates analysis, uploads, search, mint linking/recovery and protected downloads. Start here to trace an HTTP request. |
| [services/auth.py](services/auth.py) | Scrypt password hashing, revocable cookie sessions, Google OAuth, origin checks, throttling and expiring wallet-signature challenges. Supplies authenticated users to routes. |
| [services/pgvector_client.py](services/pgvector_client.py) | Database connections, table setup, asset persistence, exact-duplicate constraints and vector queries. Connects account, content and token records. |
| [services/text_extractor.py](services/text_extractor.py) | Extracts a bounded text sample from supported document formats for analysis. The sample is not a full-document review. |
| [services/llm_enrichment.py](services/llm_enrichment.py) | Requests structured Ollama metadata and evidence-backed criterion scores. Validates quotes and calculates the overall quality score; invalid output is rejected. |
| [services/embedding.py](services/embedding.py) | Loads cached MiniLM and produces normalized 384-dimensional summary/query embeddings. |
| [services/quantum_search.py](services/quantum_search.py) | Production cosine candidate retrieval and deterministic MMR selection. Historical graph/QUBO helpers remain separate. |
| [services/quantum_hash.py](services/quantum_hash.py) | Classical BLAKE3 byte hashing and integrity comparison, despite the historical filename. |
| [services/fraud_detector.py](services/fraud_detector.py) | Exact-byte duplicate and small-file checks. It does not establish plagiarism or originality. |
| [services/content_security.py](services/content_security.py) | AES-256-GCM content encryption and per-file-key wrapping/unwrapping; digest is associated authenticated data. |
| [services/ipfs_gateway.py](services/ipfs_gateway.py) | Validates the dedicated Pinata hostname and supplies the preferred/fallback retrieval gateways. TLS remains verified. |
| [services/blockchain.py](services/blockchain.py) | Reads registration and purchase state, verifies network/configuration and preserves eligible legacy access. |
| [services/mint_recovery.py](services/mint_recovery.py) | Looks for a matching completed mint before the user retries an uploaded draft. |
| [services/payments/quotes.py](services/payments/quotes.py) | Creates five-minute buyer-bound purchase terms and rechecks price, listing and fee distribution on acceptance. |
| [services/reviews.py](services/reviews.py) | Purchaser review endpoints with account/wallet and entitlement checks. |
| [services/positions.py](services/positions.py), [services/activity.py](services/activity.py) | Wallet-specific positions and bounded activity views. Incomplete history does not represent lifetime totals. |
| [services/event_indexer.py](services/event_indexer.py) | Optional durable event indexing with checkpoints; coverage depends on worker configuration and progress. |

## Upload, purchase and download flow

1. Authentication creates a server-side session. A signed challenge links the wallet to that account.
2. Analysis extracts text, generates validated metadata and scores, and prepares a semantic representation.
3. Upload hashes the plaintext, rejects exact duplicates, encrypts content and pins ciphertext/metadata. PostgreSQL stores the catalog entry and wrapped key.
4. The browser signs the mint transaction separately. The backend validates the matching creator/CIDs before linking the token. An interrupted mint can leave a recoverable draft.
5. A buyer accepts a fresh quote and signs the wallet payment. The contract records entitlement only when token settlement succeeds.
6. Download authenticates the account and wallet, checks on-chain access and asset state, matches the registered CIDs to the stored row, retrieves ciphertext, decrypts and recomputes BLAKE3 before returning the file.

A quote is not a reservation. Provider confirmation is not access entitlement. The backend is a trusted key custodian and can decrypt files; an authorized recipient can retain downloaded plaintext.

## Database inspection and recovery

The observed local service is Docker container `dkm-postgres`, port 5432. Adjust user/database names to the actual private configuration:

```powershell
docker exec -it dkm-postgres psql -U postgres -d dkm
```

Inside psql:

```sql
\dt
SELECT id, title, token_id, price_usdc FROM knowledge_assets ORDER BY id DESC LIMIT 20;
SELECT id, username, created_at FROM app_users ORDER BY id DESC LIMIT 20;
```

`app_users` and `app_sessions` hold account/session records; `knowledge_assets` connects vectors, CIDs, wrapped keys and tokens; `purchase_quotes` holds reviewed terms. Never share credential/session/key columns or database dumps. Deleting upload records can break existing purchased downloads even though the blockchain entitlement survives. Full recovery requires the database, original master key and available pinned files.

## Operations and tests

- [acceptance.py](acceptance.py): runs the consolidated backend, frontend and contract checks and records results. Database tests use disposable schemas; inspect prerequisites before running.
- [check_demo_readiness.py](check_demo_readiness.py): checks dependencies/configuration; not a complete user-workflow test.
- [mint_test_usdc.py](mint_test_usdc.py): previews Amoy mock-token funding; `--send` signs a real testnet mint. Each send adds tokens and consumes signer gas.
- [requirements.txt](requirements.txt): backend dependencies; [requirements-research.txt](requirements-research.txt): separate experiment dependencies.
- [tests/README.md](tests/README.md): test-module reference; [test_ipfs_gateway.py](test_ipfs_gateway.py): gateway ordering and hostname validation.

```powershell
.\venv\Scripts\python.exe -m unittest tests.test_auth tests.test_payments tests.test_quotes test_ipfs_gateway
```

Run `acceptance.py` for the consolidated checks. See [../TEST_EVIDENCE.md](../TEST_EVIDENCE.md) for dated results and limits.

## Optional modules and research

[services/payments/README.md](services/payments/README.md) describes the active wallet purchase and optional audit-recording boundaries. The current demo pays the configured test MockUSDC directly from the buyer wallet; it does not perform fiat conversion.

[research/README.md](research/README.md) describes QAOA pricing and VQC representation experiments. They run on classical simulators, do not set live listing prices or replace production embeddings, and underperformed the principal classical baselines in the retained benchmark. Results are in [../research_results](../research_results/README.md).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Database connection failure | Docker/container running, required DATABASE_URL, correct credentials and pgvector extension. |
| Upload or analysis failure | Pinata credential, Ollama endpoint/model and model cache; do not substitute fabricated scores. |
| Download 503 | Matching upload/key row, chain RPC, gateway response and integrity verification. Public gateways may require browser challenges; configure your dedicated gateway. |
| Certificate failure | Network interception and approved certificate configuration; keep TLS verification enabled. |
| Purchase succeeded but download unavailable | Recheck entitlement and the storage/key path; buying again does not restore missing content. |
