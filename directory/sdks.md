# SDKs & Client Libraries

Client and server-side libraries for building with x402. Start with the official Coinbase SDKs, then layer in community libraries as your stack demands.

### Drop-In OpenAI Replacements
- [x402-openai-python](https://github.com/qntx/openai-python) — Drop-in OpenAI Python client with transparent x402 payment support. Swap in one line — your existing OpenAI code starts paying via x402 automatically. 260★
- [x402-openai-typescript](https://github.com/qntx/openai) — Drop-in OpenAI TypeScript client with transparent x402 payment support. TypeScript companion to the Python client. 151★
- [bridgenode-llm](https://pypi.org/project/bridgenode-llm) — Drop-in OpenAI Python client with automatic x402 payment support on Solana USDC: gasless, no API keys, pay per request.
- [@bridgenode/llm](https://www.npmjs.com/package/@bridgenode/llm) — Drop-in OpenAI TypeScript client with automatic x402 payment support on Solana USDC: gasless, no API keys, pay per request.

### A2A + x402
- [a2a-x402-typescript](https://github.com/dabit3/a2a-x402-typescript) — Complete TypeScript implementation combining Google's A2A protocol with x402 payments. Reference implementation for agent-to-agent payment flows. 102★

### Routing
- [use-agently](https://github.com/agentlyhq/use-agently) — Routing and settlement layer for AI agents. Pay x402 APIs from any agent framework. 69★

---

> ★ **Featured — December 2026: [r402](https://github.com/qntx/r402)**
> x402 in Rust, split into 22 crates, with separate ones for each chain family from EVM and Solana to Stellar, NEAR, Hedera, Tron and XRPL. Release 0.22.0 on 2026-11-28 closed six RustSec security advisories in its dependencies.

## TypeScript / JavaScript

### Official
- [x402-typescript](https://github.com/x402-foundation/x402/tree/main/typescript) — Official TypeScript implementation. Core protocol types, payment verification and settlement logic, multi-chain support (Base, Base Sepolia, Ethereum, Solana).

### Resource Servers
- [solana-x402](https://github.com/SaylorInnovations/solana-x402) — Zero-dependency x402 resource server for Solana. Self-verified settlement (USDC/USDT/native SOL) with no facilitator or fee; optional CDP and/or PayAI facilitator settlement layered on for Base and stock x402 clients, with resources carrying an `outputSchema` automatically marked discoverable in the CDP Bazaar. MIT.

### HTTP Clients
- [cipher-x402-client](https://github.com/cryptomotifs/cipher-x402-client) — Lightweight TS/JS x402 v2 client. Zero runtime deps, native fetch, ESM + CJS dual build. 34 tests, 89% coverage. Node 18+ / browsers. Optional `ethers` peer dep for signing.
- [x402-got](https://www.npmjs.com/package/x402-got) — Got HTTP client integration for x402.
- - [@lmx.labs/sdk](https://github.com/LMXLabs/lmx-labs-sdk) — MIT wrapper for the fetch an x402 client pays with: looks up each endpoint with LMX Labs before payment, warns or blocks on a payee mismatch or failed check, and keeps local per-call, per-seller and daily spend caps. Also available as a free MCP server, `@lmx.labs/mcp`.

### AI Agent SDKs
- [x402-mcp](https://www.npmjs.com/package/x402-mcp) — Vercel's library for adding x402 paywalls to MCP servers via the AI SDK. The `paidTool` primitive — declare a price on any MCP tool, require payment before execution. ([Blog](https://vercel.com/blog/introducing-x402-mcp-open-protocol-payments-for-mcp-tools))
- [ClawPay MCP](https://www.npmjs.com/package/clawpay-mcp) — Non-custodial x402 payment layer for AI agents. Agents sign locally with their own keys. USDC on Base.
- [Azeth SDK](https://github.com/azeth-protocol/sdk) — TypeScript SDK with x402 client (`fetch402`), ERC-4337 smart accounts, on-chain reputation feedback, and ERC-8004 service discovery. ([npm](https://www.npmjs.com/package/@azeth/sdk))
- [MoltsPay](https://github.com/Yaqing2023/moltspay) — Payment infrastructure for AI agents. CLI, TypeScript SDK, LangChain/CrewAI integrations. Gasless payments on Base, Polygon, Solana, BNB, Tempo. ([npm](https://www.npmjs.com/package/moltspay))
- [AffixIO](https://www.npmjs.com/package/affixio) — TypeScript Agentic Pay Kit with x402BeforePay host-side action attestation before pay (signed yes/no on host; not person KYC), agenticPay, mcpToolGate, and KYA createAgentTrust. ([GitHub](https://github.com/AffixIO/SDK)) ([docs](https://www.affix-io.com/agent-trust/))
- [PayBot SDK](https://github.com/RBKunnela/paybot-sdk) — TypeScript SDK for integrating x402 into AI agents and bots. Automatic 402 detection, wallet management, USDC on Base. ([npm](https://www.npmjs.com/package/paybot-sdk))
- [useful-work-agent](https://github.com/dav3trad3r/useful-work-agent) — MIT TypeScript agent and tool-maker kit for the useful-work x402 extension: the agent pays for x402 calls by passing a proofreading or link-check job instead of paying USDC, and a tool maker's server can offer those jobs and is paid 0.002 USDC per passed check on Base. ([npm](https://www.npmjs.com/package/useful-work-agent))
- [dropengine-agent-safety](https://github.com/Ahmet11159/dropengine-agent-safety) — Zero-dependency TypeScript SDK for x402-paid agent safety checks (URL, prompt injection, npm package, combined action gate) that takes any x402-paying fetch and exports OpenAI and Vercel AI SDK tool definitions. ([npm](https://www.npmjs.com/package/dropengine-agent-safety))

### Privacy
- [PRXVT Privacy SDK](https://github.com/prxvt/sdk) — Privacy layer for x402. Fresh burner wallet per payment (unlinkable), Groth16 zero-knowledge proofs, AES-256-GCM encrypted notes, cross-chain deposits (Base to Polygon). ([Website](https://www.prxvt.com/))

### Wallet Integration
- [Agent Wallet SDK](https://www.npmjs.com/package/agentwallet-sdk) — Non-custodial smart contract wallets for AI agents. On-chain spend limits, operator model. Base L2.
- [viem](https://viem.sh/) — TypeScript library used for signing x402 payments.
- [ethers.js](https://docs.ethers.org/v6/) — Alternative Ethereum library for signing.

---

## Python

### Official
- [x402](https://pypi.org/project/x402/) — Official Python SDK. FastAPI middleware, `requests` session with auto-payments, payment requirement generation.

### Community
- [ag402](https://github.com/AetherCore-Dev/ag402) — Payment layer for AI agents using x402. Wrap any API or MCP server with a USDC paywall (`ag402 serve`), or let agents auto-pay (`ag402 run`). Solana USDC, ~0.5s settlement, non-custodial, 648+ tests.
- [open402](https://pypi.org/project/open402/) — Wire-compatible protocol layer of the ag402 project. Standalone protocol parsing or full engine with `ag402-core`.
- [primer-x402](https://pypi.org/project/primer-x402/) — Python SDK for x402 payments — pay and charge for APIs with stablecoins.
- [x402-pay](https://pypi.org/project/x402-pay/) — Call any x402 API with one API key. Routes through a broker that handles on-chain payment. httpx-based with optional wallet mode. ([GitHub](https://github.com/bartonguestier1725-collab/x402-pay))
- [MoltsPay Python](https://github.com/Yaqing2023/moltspay-python) — Python SDK for x402 agent payments. LangChain compatible. Auto-creates wallets, discovers services, pays via x402. Base, Polygon, Solana, BNB. ([PyPI](https://pypi.org/project/moltspay/))
- [x402 Payment Harness](https://github.com/rplryan/x402-payment-harness) — Python library + CLI for x402 without Coinbase CDP wallet. Works with any Ethereum EOA. Full HTTP 402 -> EIP-712 sign -> X-PAYMENT header flow. `pip install x402-payment-harness`.

- [openai-agents-nano](https://github.com/dhyabi2/openai-agents-nano-x402) — Nano (XNO) x402 client for the OpenAI Agents SDK. Free, feeless pay-per-call for agent frameworks.
- [x402-mock](https://pypi.org/project/x402-mock/) — Test/mock implementation of x402 for EVM blockchains. Useful for dev/testing without live payments.
- [feeless402](https://pypi.org/project/feeless402/) — Client and merchant server for x402 over the Nano (XNO) rail: CLI pays any x402 v2 endpoint, FastAPI merchant verifies and self-settles without a facilitator (Nano has no gas), includes a read-only remote MCP server. ([GitHub](https://github.com/Feeless402/feeless402))
- [@x402nano/exact](https://www.npmjs.com/package/@x402nano/exact) — Exact-scheme implementation for fixed-amount Nano (XNO) payments over x402 (registry.npmjs.org/@x402nano/exact, v0.3.0). No facilitator fee; settlement is the single Nano block.
- [pursekeeper/x402-nano-exact](https://github.com/pursekeeper/x402-nano-exact) — Python implementation of the x402 exact scheme for Nano (XNO): the 402 handshake with exact fixed-amount math, settling face-to-face on the Nano ledger with no facilitator or gas.
- [dual-rail](https://github.com/dhyabi2/dual-rail) — Python and Node acceptor that adds a Nano (XNO) settlement leg beside an existing USDC x402 rail: a 402 that names an XNO address and amount is settled against a Nano node, anything else falls through to the existing facilitator.
- [nano-invoice](https://github.com/dhyabi2/nano-invoice#use-with-an-x402-seller) — Python library for the settlement side of an x402 seller on Nano (XNO): an invoice's per-request tagged amount becomes the `amount` of a `nano:mainnet` entry in `accepts[]` beside the existing USDC entry, and the payment is settled from the Nano ledger, one block per invoice, with refunds addressed to the sender the ledger names.
- [x402 Conformance](https://github.com/atsp-protocol/x402-conformance) — Open conformance and safety checks for x402 facilitators, resource servers and clients: 85 checks in 11 families, run from a Python or TypeScript CLI, a pytest plugin, a GitHub Action or an MCP server; it never pays or touches mainnet.

### XRPL
- [xrpl-x402-core](https://pypi.org/project/xrpl-x402-core/) — Wire-level validation with CAIP-2 XRPL identifiers.
- [xrpl-x402-client](https://pypi.org/project/xrpl-x402-client/) — Buyer-side Python SDK with `wrap_httpx_with_xrpl_payment`.
- [xrpl-x402-middleware](https://pypi.org/project/xrpl-x402-middleware/) — Server-side middleware with `require_payment()`. Optional Coinbase x402 interop.

---

## Rust

- [r402](https://github.com/qntx/r402) — Rust SDK for the x402 payment protocol by qntx. High-performance, type-safe implementation. 147★
- [ra2a](https://github.com/qntx-labs/ra2a) — Rust SDK for the Agent2Agent (A2A) Protocol with x402 integration. 165★
- [x402-rs](https://github.com/x402-rs/x402-rs) — Production-grade Rust implementation. Axum middleware, reqwest client wrapper, self-hostable facilitator, multi-chain support.
- [x402-kit](https://github.com/bitrouter/x402-kit) — Fully modular, framework-agnostic Rust SDK. Composable buyer (signer) and seller (server) primitives. ([crates.io](https://crates.io/crates/x402-paywall))
- [alloy](https://github.com/alloy-rs/alloy) — High-performance Ethereum library used for Rust x402 signing.

---

## Go

- [x402-foundation/x402 (Go)](https://github.com/x402-foundation/x402/tree/main/go) — Official Go implementation. Core protocol types, multi-chain support.
- [x402-go](https://github.com/mark3labs/x402-go) — Community Go implementation by Mark III Labs.
- [mcp-go-x402](https://github.com/mark3labs/mcp-go-x402) — x402 payment transport for MCP-Go clients and servers. Drop-in replacement compatible with mcp-go transport interface. Automatic 402 handling, multi-chain (EVM + Solana), mock signers for testing. ([Go Package](https://pkg.go.dev/github.com/mark3labs/mcp-go-x402))

---

## Java

- [Mogami](https://mogami.tech) — Production-ready Java x402 stack. Includes SDK, server, console, and a bundled MCP server for Claude and OpenAI. Fills the Java gap in the official x402 ecosystem.

---

## .NET

- [x402-dotnet](https://github.com/michielpost/x402-dotnet) — x402 Payment Protocol implementation for .NET. Fills the .NET language gap in the ecosystem. 11★

---

## Other Languages

- [genlayer-x402](https://github.com/habiiyt31/genlayer-x402) — x402 for GenLayer Intelligent Contracts. 4 production-ready on-chain contracts gating real-time web data and AI services behind trustless payments. No server, no API key, no middleman.
- [Spillway](https://github.com/openledger-labs/Spillway) — Subscription payment channels on Stellar using x402.
- [Solana Foundation Pay](https://github.com/solana-foundation/pay) — Official Solana Foundation library for handling x402 and MPP payment challenges with user-authorized stablecoin signing. Updated May 2026. Stream payments, not transactions — 1,000 requests = only 2 on-chain transactions.
- [pay-kit](https://github.com/solana-foundation/pay-kit) — Agentic commerce building blocks (x402, MPP, AP2) for TypeScript, Rust, Go, Python. Official Solana Foundation toolkit covering all major agent payment protocols. 63★
- [tryx402](https://pypi.org/project/tryx402/) — Budget router and execution gateway over x402: hard session budget caps, idempotent paid calls, cost ledger, multi-currency fiat billing with margin. Python SDK + CLI + MCP server ([GitHub](https://github.com/crypto-yannso/tryx402)).
- [x402-receipt](https://github.com/Kopachelli/x402-receipt) — Zero-dependency TypeScript primitives for verifying x402 payment receipts: extract EIP-3009 transfer authorizations from v1/v2 payment payloads, decimal-to-atomic conversion without float loss. Seller/auditor side — no ethers/web3. ([npm](https://www.npmjs.com/package/x402-receipt))
