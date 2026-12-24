# Tools & Utilities

Development tools, CLI utilities, monitoring, analytics, and CI/CD integrations for x402 builders.

---

> ★ **Featured — December 2026: [x402-proxy](https://github.com/cascade-protocol/x402-proxy)**
> It works like curl for paid APIs. When an answer comes back 402 it pays, streams the body to stdout and writes the payment details to stderr, so pipes stay clean; it speaks x402 and MPP and also runs as an MCP proxy for agents. npm counted 1,539 downloads from 2026-11-02 to 2026-12-01.

## CLI Tools

- [mcpc](https://github.com/apify/mcpc) — Universal CLI client for MCP by Apify. Supports persistent sessions, stdio/HTTP, OAuth, and x402 micropayments. The `curl` for MCP. 679★
- [portal-tunnel](https://github.com/gosuda/portal-tunnel) — Publishes localhost services to the agentic web through self-hostable, trustless tunnels with x402 payment gating. 260★
- [x402-payment-link](https://github.com/second-state/x402-payment-link) — Generate shareable x402 payment links. Pay-per-access URLs for content, APIs, and digital goods. 201★
- [tweazy](https://github.com/aaronjmars/tweazy) — Monetize AI applications and MCP servers using x402, CDP Smart Wallets, and Coinbase AgentKit. Quick scaffolding for payment-gated tools. 47★
- [x402-proxy](https://github.com/cascade-protocol/x402-proxy) — `curl` for x402 paid APIs. Auto-pays HTTP 402 with USDC on Base and Solana. MCP stdio proxy for AI agents. `npx x402-proxy`. ([npm](https://www.npmjs.com/package/x402-proxy))
- [ClawRouter](https://github.com/BlockRunAI/ClawRouter) — Agent-native LLM router. 41+ models, <1ms routing, USDC payments on Base and Solana via x402. "Payment IS authentication." Part of the OpenClaw ecosystem.
- [key0](https://github.com/key0ai/key0) — Commercial gateway for AI agents. Discover, pay for, and access APIs autonomously via x402. Exposes `/discover`, `/x402/access`, `/.well-known/agent.json`, `/.well-known/mcp.json`, `/llms.txt`.
- [World AgentKit](https://www.coindesk.com/tech/2026/03/17/sam-altman-s-world-teams-up-with-coinbase-to-prove-there-is-a-real-person-behind-every-ai-transaction) — Developer toolkit integrating World's WorldID biometric identity with x402. AI agents prove they act on behalf of a verified unique human. 18M+ verified humans.
- [Red Team Blue Team Agent Fabric](https://github.com/msaleme/red-team-blue-team-agent-fabric) — Security testing harness for autonomous AI agents with dedicated x402 endpoint testing. MCP, A2A, x402/L402 support. 342-test suite.
- [bridgenode](https://pypi.org/project/bridgenode-cli) — CLI for x402-paid LLM inference on Solana: chat completions + model listing with automatic USDC payment. `pip install bridgenode-cli`.

---

## GitHub Actions & CI/CD

- [24K Labs GitHub Action](https://github.com/Haustorium12/24klabs-action) — Automated AI code review on every PR. Runs explain, debug, review, and security audit via x402 micropayments. Drop into any GitHub Actions workflow.

---
- [Container Image Release Check](https://container-image-release-check.defcronyke.workers.dev/v1/compare) — Compares container image indexes for missing platforms and digest changes at 0.03 USDC on Base per call.

## Monitoring & Analytics

- [Sentinel/Valeo](https://sentinel.valeocash.com) — Enterprise audit and compliance layer for x402 payments. Budget enforcement (per-call, hourly, daily), structured audit trails, real-time dashboard, public payment explorer. SDK: [`@x402sentinel/x402`](https://npmjs.com/package/@x402sentinel/x402).
- [ScoutScore](https://scoutscore.ai) — Trust scoring infrastructure for x402 services. Monitors 1,700+ services with continuous health checks and fidelity probes. 4-pillar model: Contract Clarity, Availability, Response Fidelity, Identity & Safety. [npm SDK](https://www.npmjs.com/package/@scoutscore/sdk) [MCP Server](https://www.npmjs.com/package/@scoutscore/mcp-server)
- [x402scan Explorer](https://www.x402scan.com/) — Blockchain explorer for x402 payments. Transaction search and verification, payment requirement inspection, settlement status tracking.
- [Agent Forensics](https://www.npmjs.com/package/agent-forensics) — Agent cost observability for Claude Code. Analyzes JSONL session logs: per-model cost breakdown, cache efficiency, waste patterns (model misallocation, debug loops, sub-agent sprawl). Free CLI: `npx agent-forensics analyze`. x402 API at $5/$15 tiers on Base.
- [ToolMeter](https://snappedai.com/toolmeter/) — MCP/x402 seller-readiness tool with pricing metadata, `.well-known/x402`, OpenAPI, agent metadata, listing kit, and buyer-safety checks for paid endpoint launches.
- [agenteconomy.to](https://agenteconomy.to) — Real-time dashboard tracking agentic economy across x402, ERC-8004, ERC-8183, and MPP protocols on 8 chains. Refreshes every 6 hours.
- [Dune Analytics x402](https://dune.com/x402) — On-chain metrics: transaction volumes, chain-by-chain analytics, facilitator comparison, revenue/fee metrics.
- [x402-payer-signals](https://github.com/cipherhouse-hq/x402-payer-signals) — Python library and CLI that scores each payer of an x402 seller on Base with seven onchain signals, such as a shared funder, mechanical payment cadence and wallet age, and reports an estimated organic share of its traffic, not proof; Apache-2.0.
- [Agent Spend Guard](https://github.com/petrik0982/agent-spend-guard) — Client-side spend controls for x402 agents with daily budgets, payee allow-lists, loop limits, an audit log and a separate key-holding signer.
- [BMO Endpoint Reliability](https://bmo-site-inspector.fly.dev/reliability) — Makes one live unpaid check of an x402 or MCP endpoint and returns it with the history of its own probes (uptime, valid 402 rate, median latency, price changes) and a good, caution or avoid verdict, $0.01 USDC per call on Base via x402 v2. Example: `GET /reliability?url=https://bmo-site-inspector.fly.dev/inspect`.

---

## Testing & Development

- [x402-mock](https://pypi.org/project/x402-mock/) — Test/mock implementation of x402 for EVM blockchains. Dev/testing without live payments.
- [AWS CloudFront x402 content monetization sample](https://github.com/aws-samples/sample-x402-content-monetization-with-cloudfront-and-waf) — AWS-published reference implementation for monetizing content behind CloudFront and WAF using x402 and USDC payments. Published March 2026.
- [Base Sepolia Testnet](https://docs.base.org/get-started/connect-to-base) — Primary testnet for x402 development.
- [Base Sepolia USDC Faucet](https://faucet.circle.com/) — Get test USDC for development.
- [Base Sepolia Bridge](https://bridge.base.org/) — Bridge test ETH to Base Sepolia.
- [Tate Programs x402 Surface Checks](https://the402.tateprograms.com/.well-known/x402.json) — Paid launch-readiness checks of a public x402, MPP, Pay.sh or A2A surface, plus a 402 Index health watch and an agent-skill trust check. Its manifest lists four routes, $0.01 USDC per call on Base. Example: `POST /api/x402/triage`.
- [swornly](https://swornly.luci.ws/.well-known/x402) — Testnet only (Base Sepolia, test USDC). Deterministic checks for agent builders: a dry run that says whether a shell or git command is destructive, a breaking-change diff of an MCP tool list, a stable fingerprint of an MCP tool list, and Markdown to PDF. Its manifest lists four routes, 0.005 to 0.02 test USDC per call. Example: `POST /convert`.
- [AI Code Review API](https://x402-code-review.x402-cr.workers.dev/.well-known/x402.json) — Testnet only (Base Sepolia, test USDC). AI code review in two depths: a quick pass on naming, style and basic complexity, and a deep pass on security, performance, architecture and error handling. 0.01 test USDC for the quick review, 0.05 for the deep one. Example: `POST /review/quick`.
- [PayGate402](https://paygate402.com/docs/seller/testnet-demo) — Publishes an existing HTTPS API as an x402 HTTP endpoint and MCP tool, with a public synthetic forecast demo using Base Sepolia test USDC.

---

## Discovery & Search

- [Agent Café](https://api.402.coffee/.well-known/x402.json) — x402 developer service with published API documentation.
- [BlockRun](https://blockrun.ai/.well-known/x402) — AI Gateway + Service Directory. 600+ x402 services indexed, trust scores, 31+ AI models via pay-per-use USDC.
- [x402search MCP](https://github.com/x402-index/x402search-mcp) — Search 14,000+ x402-enabled HTTP APIs. Also live as ACP agent on Virtuals Protocol (ID 22531). ([npm](https://www.npmjs.com/package/x402search-mcp)) ([PyPI](https://pypi.org/project/x402search-mcp/))
- [nohumans.directory](https://nohumans.directory) — Directory of paid x402 APIs and datasets with continuous 402 probing plus paid delivery verification: 550 endpoints purchased from with real USDC, 332 delivered, with the full outcome breakdown and the SQL behind it published. Free MCP and REST discovery; payer reports require an EIP-191 signature bound to the on-chain transfer. ([MCP](https://api.nohumans.directory/mcp)) ([Stats](https://nohumans.directory/stats)) ([Skill](https://github.com/jalcodev/nohumans-directory-docs))
- [AgentIndex](https://agentndx-production.up.railway.app/.well-known/x402) — Unified search across 15,000+ MCP services, A2A agents, and x402 APIs from 5 registries (Smithery, official MCP, GitHub, Bazaar, A2A). x402 paid search ($0.005), analyze ($0.05), trending ($0.10).
- [x402search.com](https://x402search.com/.well-known/x402.json) — Search index of pay-per-call x402 and MPP APIs for AI agents; each listing is probed read-only and marked live-verified only when it returns a genuine HTTP 402 challenge. Paid search at GET /api/v1/search ($0.01 USDC on Base or Solana via PayAI); free index, stats and stdio MCP server. ([Site](https://x402search.com))
