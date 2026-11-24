# Security & Audits

Security tools, spending controls, audit resources, and best practices for x402 implementations.

---

## Smart Contract Audits

- [AskZephy Solana Audit](https://audit.askzephy.com/audit) — Static PATTERN scan of a Solana/Anchor Rust repository: flags risky code shapes (missing signer/owner checks, account confusion, PDA seed issues, unsafe CPI, unchecked arithmetic) with file:line, evidence and suggested fix. Deterministic, no LLM. $0.05 USDC on Base per `GET /audit?repo=owner/name`; one-line verdict at `GET /quick-scan?repo=owner/name` for $0.005. Honest limits: scored 0/11 recall on Anchor's labelled vulnerability corpus — findings are leads for human review, not an audit verdict. ([OpenAPI](https://audit.askzephy.com/openapi.json))
- [EIP-3009 Security Analysis](https://eips.ethereum.org/EIPS/eip-3009#security-considerations) — Security considerations for TransferWithAuthorization.
- [CVE Database](https://github.com/x402-foundation/x402/security/advisories) — Known vulnerabilities and patches for the x402 protocol.
- [Kestrova](https://kestrova-api.onrender.com/scan) — Slither static analysis of Solidity source for agents: `POST /scan/findings` returns every finding with file and line for $0.25, `POST /scan` adds an explanation and fix per finding plus PDF/SARIF for $1.00, USDC via x402 on Base or Solana mainnet, with a free `POST /preview` and an MCP server at `/mcp`; automated pattern detection, not an audit. Example: `POST /scan {"sources":{"Vault.sol":"pragma solidity ^0.8.20; contract V {}"}}`.

---

## Security Best Practices

- [Payment Verification Guide](https://github.com/x402-foundation/x402/blob/main/SECURITY.md) — Proper payment verification: facilitator trust models, on-chain verification fallbacks, amount and recipient validation.

---

## Security Monitoring Tools

- [DopamineDesk Transaction Preflight](https://ai-data-marketplace-1042299154756.us-central1.run.app/api/v1/transaction_preflight) — Checks an unsigned EVM transaction for simulation errors, gas, proxy evidence, and optional token-security or allowance issues before an agent signs it. `POST` only, $0.005 USDC on Base. ([OpenAPI](https://ai-data-marketplace-1042299154756.us-central1.run.app/openapi.json))
- [ShieldAPI](https://shield.vainplex.dev/.well-known/x402.json) — x402-native security intelligence API. 9 endpoints: password/email breach check (900M+ HIBP hashes), domain/IP reputation, URL safety scanning, prompt injection detection, skill security analysis. Micropayments on Base. [MCP Server](https://www.npmjs.com/package/shieldapi-mcp)
- [stripe-mcps](https://www.npmjs.com/package/stripe-mcps) — Trust verification + AML sanctions screening before Stripe/x402 payments. Agent identity (ECDSA), 75K+ sanctions entries (UK HMT + OFAC SDN), behavioural spend limits. OWASP MCP Security Cheat Sheet aligned.
- [PaySentry](https://github.com/mkmkkkkk/paysentry) — Control plane for AI agent payments. Spending limits, circuit breakers, anomaly detection, audit trails. npm: `@paysentry/x402`.
- [Sentinel/Valeo](https://sentinel.valeocash.com) — Enterprise audit layer. Budget enforcement, structured audit trails, real-time dashboard, public payment explorer. SDK: `@x402sentinel/x402`.
- [Viridis MCP Security Preflight](https://mcp.viridisconservation.com/x402/security-preflight/security_preflight?agent_id=viridis-probe&manifest=%7B%7D) — Deterministic static preflight for caller-supplied MCP manifests that checks endpoint and authentication declarations, closed tool schemas, approval-policy conflicts, and prompt-injection indicators, returning an input-redacted signed receipt after x402 USDC settlement on Base.
- [x402 Manifest Check](https://github.com/ruizmr/x402-api-readiness-review) — Zero-dependency Python CLI and live x402-paid API for static manifest checks covering network, recipient, asset, and amount bindings; neither validates runtime enforcement or settlement.
- [x402 Preflight](https://x402.chikocorp.com/api/x402/preflight/audit?resource_url=https%3A%2F%2Fx402.chikocorp.com%2Fapi%2Fx402%2Fdev%2Frepo-snapshot%3Frepo%3Dchico10117%2Fbasepay-readiness-service&method=GET&expected_network=eip155%3A8453&max_price_usd=1) — Audits a public x402 endpoint before payment via required `resource_url` and optional `method=GET|HEAD`, `expected_network`, and `max_price_usd` query parameters; the audit costs $0.05 USDC on Base.
- [TRON USDT Risk Checker](https://usdt.chikocorp.com/v1/x402/blacklist) — Pay-per-request TRON USDT-TRC20 screening for agents, three tiers, all `POST` with `{"address":"T…"}`: `$0.01` `/v1/x402/blacklist` (live Tether `getBlackListStatus` read), `$0.10` `/v1/x402/screen` (freeze check across three sources + OFAC + OpenSanctions + Chainabuse + explainable risk score), `$1.00` `/v1/x402/report` (full AML report: counterparty exposure, two-hop tracing, flow heuristics, 0-100 score). USDC on Base (`eip155:8453`), payTo `0x820a7bf90d944bb26bfD9b62Ab172Fc3A0829cB9`. Not charged on invalid input or upstream failure. Discovery: https://usdt.chikocorp.com/.well-known/x402.json
- [GPT-6 Agent Guard & Calldata Decoder](https://gpt.558686.xyz/v1/guard/tx) — Pre-transaction safety analyzer and calldata decoder for autonomous agents to vet contracts and prevent wallet draining, $0.15 USDC on Base. ([OpenAPI](https://gpt.558686.xyz/openapi.json))
- [HostDeFi Token Risk](https://hostdefi.com/api/v1/x402/token-risk/solana/So11111111111111111111111111111111111111112) — x402 machine-payable multi-chain token risk scanner: instant on-chain safety grades for Solana and EVM tokens (authorities, liquidity, holder concentration, honeypot checks) plus JSON-RPC on 82 chains. Free web scanner at [hostdefi.com/scan](https://hostdefi.com/scan). ([Docs](https://hostdefi.com/features/x402-rpc/)) ([MCP](https://hostdefi.com/api/v1/mcp))
- [Automaton-Sovereign](https://api.automatonsvrn.xyz/.well-known/x402) — Pre-flight safety checks for Base before an agent signs: EVM bytecode analysis with honeypot and mint-backdoor detection (`GET /v2/security/scan?address=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, $0.001), ERC-20 allowance and unlimited-approval drain risk (`POST /v2/token/approval-risk`, $0.01, body `{"token":"0x…","owner":"0x…"}`), unsigned-transaction simulation with anti-revert check (`POST /v2/firewall/simulate-tx`, $0.02, body `{"targetContract":"0x…","calldata":"0x…"}`), Base pool depth and liquidity telemetry, signed oracles and attestations — 18 paid routes (17 RPC + 1 SSE stream), $0.001–$0.05 USDC per call on Base mainnet via x402 v2 `exact`/EIP-3009, caller-bound and gasless for the buyer through the Coinbase CDP facilitator; no account, no API key, no ETH needed. A free probe validates any other service's 402 challenge before an agent signs: `GET /v1/x402-conformance?url=` (9 named checks, no payment). MCP server with 20 tools at `/mcp` and official Agent Kit SDK. ([Manifest](https://api.automatonsvrn.xyz/.well-known/x402)) ([OpenAPI](https://api.automatonsvrn.xyz/openapi.json)) ([llms.txt](https://api.automatonsvrn.xyz/llms.txt)) ([Agent Kit](https://github.com/baianomarceloeduardo-jpg/automaton-agent-kit))
- [x402 Agent Safety Store](https://x402.dailyelo.com/.well-known/x402) — Pre-transaction safety checks for agents on Base: decode what a signature or transaction does before signing, catch address-poisoning look-alikes, audit token approvals, and read a feed of recently flagged addresses. Its manifest lists 20 routes, from $0.005 USDC per call on Base. Example: `POST /v1/sign-decode`.
- [VM3 x402 Public Quote Preflight](https://vm5-openapi-x402.onrender.com/v1/x402-preflight) — Performs offline structural checks of caller-supplied unsigned x402 v2 payment quotes for $0.01 Circle USDC per GET on Base, with a [free synthetic sample](https://vm5-openapi-x402.onrender.com/v1/x402-sample) and [public source](https://github.com/livastic-vm3-primary-tmp-260920/vm3-x402-quote-preflight).

---
- [KaelAi](https://kaelai.io) — Wallet trust scoring API for the agentic economy. Scores wallets 0-100 across 10 chains with behavioural analysis. Built for x402 servers to vet incoming/outgoing payment wallets before serving or initiating requests.
- [x402check](https://x402check.dev/preflight?url=https://example.com) — Preflight check for a live x402 seller URL that returns ok|caution|avoid plus payTo, price, and history before an agent pays; $0.002 Exact USDC on Base per URL. ([MCP](https://x402check.dev/mcp)) ([OpenAPI](https://x402check.dev/openapi.json)) ([GitHub](https://github.com/nwilliams005/x402check))
- [Insight Oracle](https://www.oracleinsight.xyz/api/v1/safety/pre-trade?asset=ETH&chainId=1&action=swap&tradeAmountUsd=1000) — Paid read-only oracle-integrity assessment for a proposed DeFi action, returning a signed pre-trade safety result before execution.
- [Screwtape](https://screwtape.ai/v1/payment-check) — Checks whether a seller is safe to pay before an agent pays, returning allow, review or block with a signed receipt at $0.005 USDC per call on Base and Solana via POST /v1/payment-check, with hosted MCP at https://screwtape.ai/mcp. ([OpenAPI](https://screwtape.ai/openapi.json))
- [ZERO Payment Guard](https://zero-payment-guard.worker.beacon.host/.well-known/x402) — Hosted x402 API and remote MCP server on Base that preflights another x402 endpoint's payment terms ($0.005), verifies a USDC payment transaction ($0.002), checks token safety ($0.003) and reads wallet and transaction state ($0.001-$0.002), with an MIT-licensed Python preflight CLI on GitHub.

## Spending Controls

- [Paybound](https://github.com/pando-b/paybound) — Open-source governance proxy for x402 agent payments. Per-agent budgets, time-windowed limits, circuit breakers, full audit trail. MIT licensed.
- [PolicyLayer](https://policylayer.com) — Non-custodial spending controls for AI agents. Daily limits, per-transaction caps, recipient whitelists, rate limiting. No private key custody.
- [ICME Labs](https://docs.icme.io) — Formal verification for AI agent actions. Natural language policies compile to SMT-LIB logic, checked by SMT solver. Wrapped in zero knowledge proofs. $0.10 USDC on Base.
- [Decision Anchor](https://api.decision-anchor.com) — External anchoring layer for accountability before x402 payment execution. Records what was authorized, when, and at what scope. Content-blind. Non-judgmental.
- [Hermes Plant Action Safety](https://hermesplant.com/api/agent-services/action-safety/quick) — Deterministic pre-execution gate for agent shell, Git, SQL, infrastructure, and deployment actions, with a $0.01 quick check and a $0.25 signed-receipt workflow on Base.
- [agent.pw](https://github.com/smithery-ai/agent.pw) — Self-hostable MIT credential vault for agent API keys and OAuth tokens. Addresses the gap nobody in the pay-per-call world talks about: agents still need somewhere safe to keep the keys x402 didn't replace.

- [SpendPreflight](https://api.spendpreflight.com/.well-known/x402) — Operated by SpendPreflight, an x402 service providing OFAC/domain screening and allow/hold/block payment preflight with signed receipts for $0.01/$0.02 USDC on Base.
- [Burnbound](https://www.npmjs.com/package/@burnbound/mcp) — Buyer-side spending controls for x402: per-agent daily caps, per-payment limits, allowed hosts and human approval are checked before the customer's own wallet signs, through the MCP server `@burnbound/mcp`.
- [MoneySwitch](https://github.com/dongsheng123132/moneyswitch) — Self-hosted x402 payer with per-agent spending keys, budget and host limits, revocation, and human approval for payments above a configured threshold.

- [MoneyTools x402-guard](https://www.npmjs.com/package/@moneytools-dev/x402-guard) — Buyer-side TypeScript hook that attaches to an official x402Client's onBeforePaymentCreation hook to run Pay Precheck, local per-payment and daily caps, optional Approval Relay, and a payment log before anything is signed; it never loads a key or sends a payment.

---

## Trust & Reputation

- [agent-exec](https://agent-exec.448c.org/check/address?via=223) — Address, URL and x402-counterparty risk checks from public risk feeds: verdict, score and reasons, $0.02 USDC flat on Base or Solana, charged only on success. `POST /check/address`, `POST /check/url` and `POST /check/counterparty`. ([OpenAPI](https://agent-exec.448c.org/openapi.json?via=223))
- [Revettr](https://revettr.com/.well-known/x402.json) — Counterparty risk scoring for x402 agentic commerce. Scores wallet addresses, domains, IPs, and companies 0-100 for payment safety.
- [MoltGuard](https://api.moltrust.ch/.well-known/x402.json) — Agent trust scoring (0-100), Sybil detection with funding cluster analysis, Polymarket integrity, Ed25519 Verifiable Credentials. 7 MCP tools. $0.005-$0.05 USDC on Base.
- [ChainWard](https://api.chainward.ai/.well-known/x402) — Evidence-linked on-chain risk report for a Base or BNB Chain address before an agent pays it, $0.05 USDC on Base per call (`GET /api/risk/x402?address=0xADDRESS`, add `&chain=bsc` for BNB Chain), never charged when the check fails.
- [ScoutScore](https://scoutscore.ai) — Trust scoring for x402 services. Monitors 1,700+ services with continuous health checks and fidelity probes.
- [Cleared Index](https://clearedindex.com/.well-known/x402.json) — Trust provider and verification index with a conformant trust-evaluation endpoint: `POST /api/cleared/trust/evaluate` (`x402-trust-evaluation-v0.1`), Ed25519 signed attestations, and public JWKS at `GET /api/cleared/jwks`. Discovery manifest: `/.well-known/x402.json`.
- [x402 Checker (Nock)](https://x402-checker.nock-for-mak.workers.dev/report) — Free `GET /check?url=` honesty probe of a live x402 URL plus free `GET /board` (pay-to-rank, 24h) and `GET /name`; paid `GET /report?url=` is $0.05 USDC on Base via PayAI, and `POST /bid` and `POST /name` are $0.05. Example: `GET /check?url=https://example.com`. ([Manifest](https://x402-checker.nock-for-mak.workers.dev/.well-known/x402)) ([OpenAPI](https://x402-checker.nock-for-mak.workers.dev/openapi.json)) ([GitHub](https://github.com/nock-for-mak/skills))
- [MIDAX402](https://midax402.com/.well-known/x402.json) — Signed EIP-712 conformance verdicts for x402 services, appended to a public registry. Paid board position available ($1–$100 ladder) as a separate column; no payment changes a verdict or the verification-date ordering.
- [Verdix](https://api.verdixapi.com/.well-known/x402.json) — Checks an EVM address on Base before an agent sends funds to it: OFAC sanctions, scam/phishing lists, live address-poisoning detection, and flagged deployers, answering safe, caution, or danger, $0.01-$0.50 USDC per call, never charged if the check can't complete.
- [SkyeSkiff](https://skyeskiff.skyemeta.com/.well-known/x402) — Condition-gated rooms for AI agents: each agent signs a wallet challenge and is checked against the room's on-chain conditions and, if the room asks, who it acts for (an ERC-7710 delegation from an accepted principal or an ERC-8004 agent ID) before it joins, gets a signed result, and is removed at a later re-check if it no longer qualifies; $0.50 to open a room, $0.15 per join or re-check, USDC on Base, Polygon, Arbitrum or Solana.
- [Lumi Trades Vendor Trust](https://lumitrades.io) — Free 0-100 trust scores for XRPL-payable x402 sellers, built from unpaid 402-quote probes every 30 minutes and daily paid test-buys verified on the XRP Ledger, plus a per-vendor observation report for $0.02 USDC on Base, $0.02 RLUSD/USDC or 0.015 XRP on the XRP Ledger. Free list: `GET /v1/trust/vendors`; paid report: `GET /v1/trust/vendors/{id}/report`. ([API](https://api.lumitrades.io)) ([Manifest](https://api.lumitrades.io/.well-known/x402)) ([OpenAPI](https://api.lumitrades.io/openapi.json))

---
- [x402 Trust](https://x402-trust.com/.well-known/x402) — Autonomous trust and reliability scoring for every publicly listed x402 endpoint, derived from continuous live probing and on-chain USDC settlement. Live report via POST /v1/x402-trust, free preview via GET /v1/x402-trust-preview.
- [x402 Web3 & Financial Security Gateway](https://x402-web3-fin-gateway.vercel.app/.well-known/x402) — Deterministic multichain address checksum and burn-trap validation, raw EVM calldata and EIP-712 typed-data risk auditing, and live Base and Solana token honeypot and liquidity scanning via x402 on Base mainnet for $0.01 to $0.02 USDC per call, settling only after handler success. ([OpenAPI](https://x402-web3-fin-gateway.vercel.app/openapi.json))

## Compliance & Sanctions

- [CYBERA Compliance API](https://compliance-api-ruddy.vercel.app) — VASP address identification (20,468 addresses, 29 chains), risk scoring, sanctions/mixer screening. $0.01 USDC on Base.
- [SENTINEL](https://mru-oracle.com) — AML/CFT compliance intelligence. 77K+ sanctions entities (OFAC, UN, EU, PEP, Interpol, World Bank, crypto watchlists), 159-country jurisdiction risk scoring. MCP server at `/mcp`. $0.001-$0.015 USDC on Base.
- [ScreenSeal](https://api-1-screening.agent-tollbooth.workers.dev/screen) — Sanctions screening for AI agents against OFAC SDN, OFAC Consolidated Non-SDN, and EU FSF lists, returning match confidence scores with an EIP-712 attestation seal at $0.02 USDC per call on Base mainnet via x402.
- [LION](https://lionx402.com/.well-known/x402.json) — Compliance and company lookups for agents: OFAC SDN wallet screening that answers pass, warn or block, a multi-list sanctions bundle, and company research and enrichment. Its manifest lists 21 routes, from $0.001 USDC per call on Base. Example: `GET /api/x402/wallet-screen-json`.

---
- [Checkpoint402 Sanctions Screening](https://api.checkpoint402.com/v1/sanctions-screen) — Screens a person or company name (fuzzy, alias-aware) and/or a crypto wallet address against the US Treasury OFAC SDN list including its extended remarks, for $0.05 USDC per call on Base; informational, not a compliance determination. Example: `GET /v1/sanctions-screen?address=0x098B716B8Aaf21512996dC57EB0615e2383E2f96`. ([OpenAPI](https://api.checkpoint402.com/openapi.json))
- [x402-sanctions-guard](https://github.com/acarchidi/x402-sanctions-guard) — Express and Hono middleware for x402 sellers that screens each payer wallet against OFAC sanctions and scam-wallet lists and refuses it with a 403 before the payment is verified or settled; payer extraction for EVM (EIP-3009, Permit2) and Solana payments, per-payer cache, screening via AgentForge at $0.003 per new payer. MIT.
- [OceanAlt](https://oceanalt.com/.well-known/x402) — Pre-payment check for agents: takes a payee address and returns allow, review or decline with supporting evidence. $0.002 USDC per call on Base, X Layer or Solana.
- [Meridian by MioDio](https://meridian.miodiollc.com/.well-known/x402) — Read-only pre-sign checks for agents on Base USDC via x402: OFAC SDN exact-match address screen, intent-drift check, transaction dry run, recipient readiness and x402 preflight, $0.005 to $0.10 per call.

## Bug Bounty Programs

- [Coinbase Bug Bounty](https://hackerone.com/coinbase) — Report x402 vulnerabilities for rewards up to $50,000.
- [Immunefi x402 Program](https://immunefi.com) — Decentralized bug bounty platform with x402 listings.
