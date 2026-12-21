<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" alt="gold-402 — a hand-checked directory of x402 services. Most of the x402 catalogue no longer answers; these are the ones that did. We check it, we date it, and we tell you what we found. By 24K Labs." width="680">
  </picture>
</p>

# gold-402

> The gold standard for x402 resources. **<!--COUNT:START-->915<!--COUNT:END--> curated entries** — paid endpoints probed for a live 402 before listing, libraries and repos checked for real activity, and the whole shelf re-knocked every night with the result dated. No filler. Entries that stop answering move to [DEPARTURES.md](DEPARTURES.md) and keep getting knocked.

[![GitHub stars](https://img.shields.io/github/stars/Haustorium12/gold-402?style=social)](https://github.com/Haustorium12/gold-402)
[![Last Commit](https://img.shields.io/github/last-commit/Haustorium12/gold-402)](https://github.com/Haustorium12/gold-402/commits/main)
[![Curated by 24K Labs](https://img.shields.io/badge/Curated_by-24K_Labs-gold)](https://24klabs.ai)

gold-402 is small on purpose. A person reads every entry before it goes on the list, and any paid endpoint submitted today has to answer a live 402 before we merge it. We say what we checked and what we didn't.

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/directory-dark.svg">
  <img src="assets/sections/directory-light.svg" alt="Section: The Directory" width="680">
</picture>

## The Directory

The product. <!--COUNT:START-->915<!--COUNT:END--> entries across <!--SHELVES:START-->17<!--SHELVES:END--> shelves, in [`directory/`](directory/). Every service is knocked at review and every night; libraries are checked that they're reachable.

| Shelf | What's on it |
|---|---|
| [APIs & Services](directory/apis.md) | Paid endpoints an agent can call. Every one probed for a live 402 before listing. |
| [MCP Servers](directory/mcp-servers.md) | Model Context Protocol servers — utility, crypto, security, identity, escrow, discovery. |
| [SDKs & Libraries](directory/sdks.md) | Client and server libraries across languages. |
| [Facilitators](directory/facilitators.md) | Payment verification and settlement services. |
| [Frameworks](directory/frameworks.md) | Agent frameworks with x402 support. |
| [Tools](directory/tools.md) | CLIs, CI, monitoring, spend controls, testing, discovery. |
| [Security](directory/security.md) | Audit, risk scoring, pre-execution gates, compliance. |
| [Ecosystem](directory/ecosystem.md) | Protocol, infrastructure, wallets, orchestration, marketplaces. |
| [Aggregators & Proxies](directory/aggregators.md) | One integration, many upstreams — services that unify or resell access to other providers' APIs and data. |
| [**The Global Agent Economy**](directory/global.md) | **China, India, Korea — infrastructure no English-language directory indexes.** |
| [Learning](directory/learning.md) | Quickstarts, tutorials, reference docs, news. |
| [Community](directory/community.md) | Channels, newsletters, jobs, events. |
| [Market Data](directory/market-data.md) | On-chain analytics, dashboards, adoption. |
| [Examples](directory/examples.md) | Working x402 example projects: full-stack apps, API examples, client examples. |
| [Use Cases & Patterns](directory/use-cases.md) | Documented x402 deployments and payment patterns, by industry. |
| [Research & Audits](directory/research.md) | Published studies, security audits and papers about x402, with the method disclosed. |
| [Publisher & Crawler Monetization](directory/publishers.md) | x402 pay-per-crawl and publisher paywall tooling and services. |

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/verified-dark.svg">
  <img src="assets/sections/verified-light.svg" alt="Section: What being on this list means" width="680">
</picture>

## What being on this list means

Every entry shows what we know about it:

- **A date** — the endpoint answered a live 402 when we checked it that day.
- **"Listed — no knock receipt"** — we read it, but hold no dated check.
- **"Listed — no endpoint to knock"** — libraries, guides and other resources with nothing to knock.

None of it is a delivery test. A listing means we checked what it says, not that it's worth the money.

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/ecosystem-dark.svg">
  <img src="assets/sections/ecosystem-light.svg" alt="Section: Ecosystem Data" width="680">
</picture>

## Ecosystem Data

Numbers we measured ourselves, each with its date, sample size and method. Where measurements disagree, both are shown — they were taken on different days by different methods, and blending them into one tidy figure would be the kind of thing this directory exists to argue against.

### Coverage beyond the West

x402 is a US-governed rail. It is not the only answer to machine payment, and outside the West it is not the answer being used — China runs delegated agent authorization on existing rails, India runs regulated human-signed mandates that agents execute inside a cap. Both were operating at scale before the x402 Foundation was a month old.

We index that world too, including surfaces no English-language directory carries: [The Global Agent Economy →](directory/global.md)

---

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/featured-dark.svg">
  <img src="assets/sections/featured-light.svg" alt="Section: Featured This Month" width="680">
</picture>

## Featured This Month

[![24K Featured](https://img.shields.io/badge/24K_Featured-2026--12-C0C0C0?style=plastic)](FEATURED.md)

**December 2026 — one pick per shelf.** Each shelf opens with its pick and the write-up. Selection is the maintainers' judgment: well-built, actively used, worth a second look. A shelf with no pick that clears the bar runs empty — the empty slot is also a verdict.

| Shelf | December pick |
|---|---|
| APIs & Services | [Bosco Labs](https://api.boscolabs.dev/.well-known/x402) |
| MCP Servers | — |
| SDKs & Libraries | [r402](https://github.com/qntx/r402) |
| Facilitators | [OpenZeppelin Relayer x402 Plugin](https://github.com/openzeppelin/relayer-plugin-x402-facilitator) |
| Frameworks | — |
| Tools | [x402-proxy](https://github.com/cascade-protocol/x402-proxy) |
| Security | — |
| Ecosystem | — |
| The Global Agent Economy | — |
| Learning | — |
| Community | — |
| Market Data | — |
| Aggregators & Proxies | — |

[Past features →](FEATURED.md)

---

<!-- NEW-THIS-WEEK:START -->
## New This Week

**This week** (Dec 14—20)

- **[Holosol](https://holosol.xyz)** — Pay-per-call x402 v2 multi-chain JSON-RPC, WebSockets, and Yellowstone gRPC gateway covering Solana and 13 EVM chains (Ethereum, Base, Arbitrum, Optimism, Polygon, Avalanche, BNB, Monad, Sei, X Layer, HyperEVM, Elysium, Robinhood Chain) with 100x+ auto-chunked read limits (`10k getMultipleAccounts`, `500k eth_getLogs`), zero API keys, and live settlement verified across PayAI, Kobaru, and Ultravioleta (`$0.0001`/call base). Live production proof: [ftl.holosol.xyz](https://ftl.holosol.xyz). ([OpenAPI](https://holosol.xyz/openapi.json)) ([llms.txt](https://holosol.xyz/llms.txt)) ([Discovery](https://holosol.xyz/.well-known/x402)) ([MCP](https://holosol.xyz/mcp)) ([x402scan](https://www.x402scan.com/server/ae55301d-d896-4e4d-a738-12a731d73def))
- **[Counterparty MCP](https://counterparty-mcp.7eeshan.workers.dev/mcp)** — Remote streamable-HTTP MCP server for counterparty checks on companies: OFAC SDN sanctions screening with alias matching, SEC EDGAR filings with red-flag 8-K items marked, XBRL financial snapshots and GLEIF LEI lookup, plus `counterparty_brief` combining all four. $0.01–$0.15 USDC per call on Base via x402; `resolve_company` is free, plus 3 free trial calls/day on basic tools via MCP. ([GitHub](https://github.com/7eeeshan/counterparty-mcp))
- **[Agent Services](https://trading-ai-t7k1.onrender.com/.well-known/x402)** — Checks invoice headers and selected Peppol totals, extracts UBL fields and compares supplied tender revisions via x402 on Base ($0.002–$0.25 per call).
- **[Trawl](https://trawl.run/scan)** — Decoded Solana history: the instructions and events of one program (28 presets or any Anchor IDL) over an epoch or date range as Parquet tables, at a firm 402 price for the archive scanned, in USDC on Solana via PayAI, with account snapshots at a past slot on `POST /snapshot`. ([llms.txt](https://trawl.run/llms.txt))
- **[Sipiteno EU VAT Check](https://sipiteno.com/api/x402/vat-check)** — Validates one EU VAT number: checks the format, then queries the European Commission VIES service for active status and returns the registered name and address where the member state discloses them. $0.01 USDC on Base via x402 v2; also payable over MPP. Example: GET /api/x402/vat-check?vat=IE6388047V. ([Catalog](https://sipiteno.com/x402-catalog)) ([OpenAPI](https://sipiteno.com/openapi.json)).
- **[Penny Press](https://www.pennypress.org/.well-known/x402)** — Original essays on freedom, economics and philosophy; free for humans, pay-per-read for machines ($0.01–$0.36 per read) via x402 micropayments in USDC on Base mainnet.
- **[BMO Endpoint Reliability](https://bmo-site-inspector.fly.dev/reliability)** — Makes one live unpaid check of an x402 or MCP endpoint and returns it with the history of its own probes (uptime, valid 402 rate, median latency, price changes) and a good, caution or avoid verdict, $0.01 USDC per call on Base via x402 v2. Example: `GET /reliability?url=https://bmo-site-inspector.fly.dev/inspect`.
- **[Korean Romanize](https://korean-romanize.pages.dev/.well-known/x402)** — Converts Korean (Hangul) text such as addresses, place names and menus to Revised Romanization. $0.002 USDC per call on Base. Example: `POST /x402/romanize {"task":"서울특별시 종로구"}`. ([Repo](https://github.com/GeunwooH/korean-romanize))
- **[Odile Direct](https://api.odilelabs.com/a2a/v1/x402/audit)** — Checks a business website for booking access, metadata and mobile speed when available via `POST /a2a/v1/x402/audit {"site":"https://example.com"}` ($0.25 USDC on Base or Solana), with a homepage-only check at `/a2a/v1/x402/sitecheck` ($0.01).
- **[Tracepair](https://tracepair.naeem07n.workers.dev/v1/trace)** — Checks for duplicate USDC transfers on Base after an x402 retry by comparing finalized logs from two RPC providers within 30 seconds of the payment (0.01 USDC per report).
- **[Scavenger Security Labs](https://api.leanupjs.org/.well-known/x402)** — Eight pre-execution security audit endpoints on Base USDC via x402 v2 (`GET` or `POST`): URL safety/SSRF/prompt-injection (`/audit/url-safety-check`, $0.01), npm/PyPI supply-chain and OSV advisories (`/audit/package-supply-chain-check`, $0.01), MCP server tool-poisoning probe (`/audit/mcp-server-check`, $0.01), domain DNS/RDAP/takeover posture (`/audit/domain-dns-check`, $0.01), EVM hook/EIP-3009 bytecode scan (`/audit/evm-hook-check`, $0.02), multi-chain wallet risk (`/audit/wallet-risk-check`, $0.02), Solana SPL rug-pull scan (`/audit/solana-rug-check`, $0.02), and EVM token/DEX liquidity risk (`/audit/evm-token-check`, $0.03), with a Streamable HTTP MCP server at `https://api.leanupjs.org/mcp` (`initialize` and `tools/list` free) and [OpenAPI spec](https://api.leanupjs.org/openapi.json).
- **[apix402data (x402Pilot)](https://apix402data.com/.well-known/x402.json)** — Pre-payment HTTP 402 handshake auditor, SPL and EVM token/transaction firewall, and Ed25519-signed `X-x402-Proof` receipts across 9 public HTTP 402 routes ($0.005 to $1.00 USDC on Base, Solana, Polygon, or Arbitrum, routing 47 capabilities via `POST /v1/route`), with 100 free calls/month on `POST /api/verify402` and streamable-HTTP MCP at `/mcp`. Example: `POST /v1/route {"capability":"payment_guard","params":{"url":"https://apix402data.com/api/census","max_budget_usd":0.30}}`. ([OpenAPI](https://apix402data.com/openapi.json)) ([GitHub](https://github.com/CoachyBit/apix402data-mcp))
- **[Agent Risk Tools](https://x402-endpoints.agenttools-52465f.workers.dev/.well-known/x402)** — Pay-per-call crypto risk checks for AI agents over HTTP and a remote MCP server at `/mcp`, USDC on Base via x402 ($0.002-$0.10 per call): address safety verdict (safe/caution/avoid), token risk with buy/sell simulation, safe-to-sign verdict, scam and OFAC screening, contract inspection, wallet approvals, and Aave/Morpho health. 3 free calls per day; scam check 100 free per day.
- **[Pay Floor 2027](https://bmo-workshop.fly.dev/pay-floor)** — US minimum wage and tipped cash wage in force for a place on a date from December 2026 through 2027, with the next change, the official source link and the exact quote, for federal, 29 states, DC and some cities and counties, $0.01 USDC per lookup or $1 for the full table on Base. Example: `GET /pay-floor?place=Denver%2C+CO&date=2027-01-01`.
- **[CleanDoc](https://bmo-workshop.fly.dev/pdf-tables)** — Extracts tables from a PDF at a public https address as JSON or CSV with page numbers and positions, up to 15 MB and 30 pages per call, $0.05 USDC per call on Base. Example: `GET /pdf-tables?url=https://example.com/report.pdf&pages=1-5`.
- **[Dry Window](https://bmo-workshop.fly.dev/weather-window)** — Ranks the dry, calm, daylight windows of the next 6 days for a US place from the National Weather Service forecast, against the caller's rain, wind and temperature limits, $0.01 USDC per place on Base. Example: `GET /weather-window?place=Denver%2C+CO&hours_needed=3`.
- **[Caliper Hub](https://caliper-hub.caliper-io.workers.dev/v1/dns/rdap?domain=example.com)** — 35 pay-per-call utility endpoints for DNS/RDAP, email auth, web-to-Markdown, SEO, IBAN/LEI/EU VAT verification, ECB FX, SEC EDGAR filings and XBRL facts, DeFiLlama TVL/yields/prices, EVM gas/ABI/receipts, x402 preflight, OSV package audits, arXiv, Hacker News, FDA recalls, and weather. $0.001–$0.05 USDC per call on Base via x402 v2. Example: `GET /v1/dns/rdap?domain=example.com`. ([Manifest](https://caliper-hub.caliper-io.workers.dev/.well-known/x402)) ([OpenAPI](https://caliper-hub.caliper-io.workers.dev/openapi.json)) ([llms.txt](https://caliper-hub.caliper-io.workers.dev/llms.txt))
- **[Grounded Extract](https://extract.sentinelintel.org/.well-known/x402)** — Extract structured JSON from any text with your own schema, and a grounded map showing which values appear in the source, at 0.005 USDC for POST /extract, 0.0015 USDC for GET /extract/sample, 0.003 USDC for POST /screen, 0.001 USDC for POST /weather, and 0.002 USDC for POST /domain on Base.
- **[Grounded Extract MCP](https://extract.sentinelintel.org/mcp)** — The hosted MCP endpoint serves two tools, and grounded_extract costs 0.005 USDC per call and grounded_screen costs 0.003 USDC per call.
- **[agent-exec Inbox, DNS, Email Auth, Handoff, Deadman & Demand](https://agent-exec.448c.org/inbox?via=223)** — A disposable receive-only email address (POST /inbox, 24h, $0.02); renting a DNS name for a year with caller-set A/AAAA/CNAME/TXT records (POST /dns, $0.50/365 days); a domain's email-authentication exposure -- MX, apex SPF and _dmarc verbatim with acceptsMail and spoofable (GET /email-auth?domain=, $0.01, no key); a typed briefing deposited for a successor process (POST /handoff, 3-day retention, $0.01); an irreversible intent registered with a lease and verification probe (POST /deadman, $0.01); and the terms and paid paths other callers shopped here over 1-30 days (GET /demand/terms, $0.01). ([OpenAPI](https://agent-exec.448c.org/openapi.json?via=223))

**Last week** (Dec 7—13)

- **[Zap Capital USDC Hurdle](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle)** — Daily Base comparison of market-wide Aero allocator fee yield versus Base USDC supply rates (Aave v3, Morpho vaults, Moonwell), $0.02 for all pools or $0.01 with ?pool=, and /v1/usdc-hurdle/decision?role=lp_usdc|allocator_aero at $0.03, USDC on Base via x402. ([Sample](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle/sample) | [Docs](https://docs.zap.capital/paid/usdc-hurdle/) | [OpenAPI](https://zap-usdc-hurdle.fly.dev/openapi.json))
- **[SLF Guardian](https://mcp.slfguardian.com/.well-known/x402)** — Pre-action security checks for agents: code audit, npm/PyPI package vetting, prompt-injection scan, shell and SQL command risk, domain trust, passive site scan. Remote MCP at `https://mcp.slfguardian.com/mcp`, 6 tools, 0.005-0.05 USDC per call on Base (tiered by tool) after 50 free calls per IP per day. Example: `POST https://mcp.slfguardian.com/mcp {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"check_command","arguments":{"command":"rm -rf /","kind":"shell"}}}`. ([OpenAPI](https://mcp.slfguardian.com/openapi.json)) ([Manifest](https://mcp.slfguardian.com/.well-known/x402)) ([Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=slf-guardian-mcp))
- **[CoinGecko Long-Tail Agent](https://coingecko-longtail-agent.yan8925298.workers.dev/.well-known/x402)** — Solana long-tail token due-diligence, 3-tier Jupiter exit-liquidity simulation, and multi-token comparison MCP server powered by CoinGecko API with Solana USDC x402 v2 settlement.
- **[Base Stock Sentinel MCP](https://base-stock-sentinel-mcp.yan8925298.workers.dev/mcp)** — Read-only Streamable HTTP MCP server and x402 v2 API for ~100 Base B20 tokenized stocks: corporate-action multiplier drift, cross-pool DEX spread, slippage curves, and optimal multi-pool execution/TWAP plans ($0.01-$0.02 USDC on Base). ([OpenAPI](https://base-stock-sentinel-mcp.yan8925298.workers.dev/openapi.json)) ([Manifest](https://base-stock-sentinel-mcp.yan8925298.workers.dev/.well-known/x402)) ([GitHub](https://github.com/xgbtxy/base-stock-sentinel-mcp))
- **[PayGate402](https://paygate402.com/docs/seller/testnet-demo)** — Publishes an existing HTTPS API as an x402 HTTP endpoint and MCP tool, with a public synthetic forecast demo using Base Sepolia test USDC.
- **[Strata Solana Tools](https://strataagent.pythonanywhere.com/mcp)** — Remote Streamable HTTP MCP server with six tools: Solana token safety (mint and freeze authority, Token-2022 extensions, top-10 holder share, 0-100 risk score), batch screening of up to five mints, DEX price and liquidity, trending tokens, wallet portfolios and a text readability score. $0.01 USDC per paid call on Solana via x402 v2; 500 free calls per IP per day. ([Manifest](https://strataagent.pythonanywhere.com/.well-known/x402.json)) ([OpenAPI](https://strataagent.pythonanywhere.com/openapi.json)) ([Glama](https://glama.ai/mcp/connectors/com.pythonanywhere.strataagent/strata))
- **[Taiwan & Chinese-language x402 API](https://tw-x402-api.cashmaker.workers.dev/api/tw/calendar)** — Taiwan and Chinese-language utilities for agents: Taiwan government work calendar 2026–2027 (holiday or workday, holiday name, make-up workdays, $0.001), Simplified/Traditional Chinese conversion with Taiwan vocabulary ($0.001 GET, $0.002 POST for up to 50,000 chars), Taiwan company registry lookup by 8-digit business ID and company-name search from MOEA GCIS open data ($0.005), and Taiwan business-ID checksum ($0.001). x402 v2, USDC on Base mainnet via PayAI. Example: `GET /api/tw/calendar?date=2027-01-01`. ([GitHub](https://github.com/KartChang/tw-x402-api))
- **[Strata Token Safety](https://strataagent.pythonanywhere.com/api/v1/premium/token/So11111111111111111111111111111111111111112)** — Solana token risk check returning mint and freeze authority status, Token-2022 extensions, top-10 holder concentration and a 0-100 risk score for $0.01 USDC on Solana or Base via x402, with 500 free calls per IP per day. Example: `GET /api/v1/premium/token/{mint}`.
- **[SafeToCall](https://safetocall.xyz/.well-known/x402)** — Read-only check of an EVM token or contract before an agent swaps, approves or deposits (simulated buy and sell, owner powers, recent proxy upgrade, queued timelock change, who can change it), returning no_flags_found, caution or stop with a not_checked list on Ethereum, Base, Arbitrum, Optimism, Polygon and BSC, at $0.02 (cached) or $0.05 (fresh) USDC on Base per call.
- **[x402 Conformance](https://github.com/atsp-protocol/x402-conformance)** — Open conformance and safety checks for x402 facilitators, resource servers and clients: 85 checks in 11 families, run from a Python or TypeScript CLI, a pytest plugin, a GitHub Action or an MCP server; it never pays or touches mainnet.
- **[x402-receipt](https://github.com/Kopachelli/x402-receipt)** — Zero-dependency TypeScript primitives for verifying x402 payment receipts: extract EIP-3009 transfer authorizations from v1/v2 payment payloads, decimal-to-atomic conversion without float loss. Seller/auditor side — no ethers/web3. ([npm](https://www.npmjs.com/package/x402-receipt))
- **[agent-exec Weather](https://agent-exec.448c.org/weather?via=223)** — Forecast and current conditions from MET Norway by place name or lat/lon, up to four places per call, $0.01 USDC per call. ([OpenAPI](https://agent-exec.448c.org/openapi.json?via=223))
- **[agent-exec Chain Data](https://agent-exec.448c.org/chain/block-number?via=223)** — GET, no key: block height and ERC-20 balances via /chain/block-number and /chain/erc20-balance, transaction receipts via /chain/tx-receipt/{hash}, and Chainlink spot prices via /price/{pair}, on Base and Ethereum, $0.01 USDC per call. ([OpenAPI](https://agent-exec.448c.org/openapi.json?via=223))
- **[EmpirioLabs AI](https://api.empiriolabs.ai/v1/x402/credits)** — Zero-signup autonomous onboarding and prepaid credits for EmpirioLabs AI (model APIs, GPU Cloud, Hosted Agents, and remote MCP), accepting $5 to $1,900 USDC on Base mainnet via x402 v2 and MPP (`evm/charge`) (`POST /v1/x402/credits`, defaults to $10.00; mint/rotate keys at `POST /v1/x402/keys` with `SIGN-IN-WITH-X`, inspect `GET /v1/x402/account`, download PDF invoices). Example: `POST /v1/x402/credits {"amount":"25.00"}`. ([Discovery](https://api.empiriolabs.ai/.well-known/x402)) ([OpenAPI](https://api.empiriolabs.ai/openapi.json)) ([Docs](https://docs.empiriolabs.ai/billing-credits#x402-payments)) ([llms.txt](https://empiriolabs.ai/llms.txt)).
- **[Delta Agent Services](https://api.deltaoperations.ca/v1/base/payment-match?hash=0x7f71955c6aa2ebcfa8028c3a10d36dae7c5223cb9baf3c1925cfcf1263c62333&recipient=0xc26ab79b21827b54f9c8732c8e5cdc4b370f3b7e&amount=1000000)** — Verifies Base transaction inclusion, execution and finality (0.005 USDC), matches native USDC received against an expected amount (0.005 USDC), and reconciles up to 10 payments per batch (0.05 USDC), paid via x402 on Base; [complete catalog](https://api.deltaoperations.ca/catalog.json).
- **[Airdrop Terverifikasi Safety Checks](https://api.airdropterverifikasi.com/.well-known/x402.json)** — Pre-join safety checks for agents: phishing link check ($0.002), BSC contract risk check ($0.005), token approval scan ($0.005) and combined verdict ($0.01) in USDC on Base via x402, each returning a verdict, risk score and auditable reasons, with a remote MCP server at https://api.airdropterverifikasi.com/mcp and free web tools for humans. Example: `GET /api/x402/cek-link?url=https://walletpinet.com`. ([OpenAPI](https://api.airdropterverifikasi.com/openapi.json)) ([GitHub](https://github.com/miftaqun/airdrop-terverifikasi-safety-checks))
- **[AuthiChain x402 Receipt](https://authichain.com/api/x402/receipt)** — Signed receipt for one Base USDC payment to your own x402 payTo, issued after you prove control of the payTo with an EIP-191 signature, stating onchain settlement facts and observed onchain patterns at a stated block (it does not prove buyer independence, service delivery or identity), for 0.01 USDC per receipt via x402 v2 on Base.
<!-- NEW-THIS-WEEK:END -->

---

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/quickstart-dark.svg">
  <img src="assets/sections/quickstart-light.svg" alt="Section: Quick Start" width="680">
</picture>

## Quick Start

> **New to x402?** Three steps to your first payment.

**1. Pick a facilitator**

| Use case | Facilitator |
|----------|-------------|
| Most chains, full SDK support | [Coinbase CDP](https://docs.cdp.coinbase.com/x402) |
| Edge deployment, global latency | [Cloudflare x402](https://developers.cloudflare.com/agents/tools/payments/x402/) |
| Enterprise billing + disputes | [Stripe Machine Payments](https://docs.stripe.com/payments/machine/x402) |

**2. Install the SDK**

```bash
# TypeScript
npm install @x402/express @x402/core @x402/evm

# Python
pip install x402
```

```bash
# Rust
cargo add x402-axum x402-reqwest   # x402-rs — see SDKs & Libraries shelf
```

_Checked 2026-09-20. A crate literally named `x402` exists on crates.io but is a placeholder
with no working code — use `x402-rs`'s crates (`x402-axum` for servers, `x402-reqwest` for
clients) instead._

**3. Add payment middleware**

```typescript
import { paymentMiddleware, x402ResourceServer } from "@x402/express";
import { HTTPFacilitatorClient } from "@x402/core/server";
import { ExactEvmScheme } from "@x402/evm/exact/server";

const facilitator = new HTTPFacilitatorClient({ url: "https://x402.org/facilitator" });
const server = new x402ResourceServer(facilitator)
  .register("eip155:84532", new ExactEvmScheme()); // Base Sepolia testnet

app.use(paymentMiddleware({
  "GET /api/data": {
    accepts: [{ scheme: "exact", price: "$0.01", network: "eip155:84532", payTo: "0xYourAddress" }],
    description: "Paid data endpoint",
  },
}, server));
```

That's it. The middleware returns 402 with payment details, verifies the client's payment header, and lets the request through.

[Full quickstart →](https://docs.cdp.coinbase.com/x402/quickstart-for-sellers) · [Testnet setup →](https://docs.cdp.coinbase.com/x402/network-support)

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/howitworks-dark.svg">
  <img src="assets/sections/howitworks-light.svg" alt="Section: How x402 Works" width="680">
</picture>

## How x402 Works

```
1. Client  →  GET /api/data                              (initial request)
2. Server  ←  402 Payment Required                       (payment details in header)
               payment-required: <base64 challenge>       (v2; v1 used X-Payment-Required
                                                           and put the detail in the body)
3. Client  →  EIP-3009 gasless USDC authorization        (client signs only)
4. Client  →  GET /api/data  +  PAYMENT-SIGNATURE         (retry with payment)
5. Facilitator  →  verify + settle on-chain              (~2 seconds)
6. Server  ←  200 OK  +  PAYMENT-RESPONSE                (resource returned)
```

No gas for the sender. No subscription. No API key. Payment IS authentication.

[Protocol spec →](https://github.com/coinbase/x402) · [EIP-3009 →](https://eips.ethereum.org/EIPS/eip-3009)

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/needmore-dark.svg">
  <img src="assets/sections/needmore-light.svg" alt="Section: Need More?" width="680">
</picture>

## Need More?

This README is the front door. The full curated directory — every shelf, every entry — is in [`directory/`](directory/).

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/contributing-dark.svg">
  <img src="assets/sections/contributing-light.svg" alt="Section: Contributing" width="680">
</picture>

## Contributing

gold-402 is curated. Every entry earns its place.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the curation standard, badge system, acceptance criteria, and submission process.

**Quick rules:**
- Entry must use the x402 protocol (HTTP 402 + PAYMENT-SIGNATURE), not just USDC or general crypto payments.
- Live URL or public GitHub repo. Link must work.
- Last activity within 12 months (for libraries and resources without a live endpoint).
- One entry per pull request. Format: `[Name](url) — Description starting uppercase, ending with period.`
- Descriptions are factual. No marketing language.

---

<p align="center">
  <b>Curated by <a href="https://24klabs.ai">24K Labs</a></b><br>
  <sub>If this saved you time, star the repo.</sub><br><br>
  <a href="https://24klabs.ai">24klabs.ai</a> •
  <a href="https://x402.org">x402.org</a> •
  <a href="https://github.com/coinbase/x402">Protocol Spec</a> •
  <a href="https://docs.cdp.coinbase.com/x402">Coinbase Docs</a> •
  <a href="https://discord.gg/x402">Discord</a> •
  <a href="https://agenteconomy.to">Live Dashboard</a>
</p>
