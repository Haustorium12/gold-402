<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" alt="gold-402 — a hand-checked directory of x402 services. Most of the x402 catalogue no longer answers; these are the ones that did. We check it, we date it, and we tell you what we found. By 24K Labs." width="680">
  </picture>
</p>

# gold-402

> The gold standard for x402 resources. **<!--COUNT:START-->796<!--COUNT:END--> curated entries** — paid endpoints probed for a live 402 before listing, libraries and repos checked for real activity, and the whole shelf re-knocked every night with the result dated. No filler. Entries that stop answering move to [DEPARTURES.md](DEPARTURES.md) and keep getting knocked.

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

The product. <!--COUNT:START-->796<!--COUNT:END--> entries across <!--SHELVES:START-->17<!--SHELVES:END--> shelves, in [`directory/`](directory/). Every service is knocked at review and every night; libraries are checked that they're reachable.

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

**This week** (Dec 7—13)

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

**Last week** (Nov 30—Dec 6)

- **[Bifrost K-Finance](https://bifrost-x402-production.up.railway.app/.well-known/x402)** — Pay-per-call API and remote Streamable-HTTP MCP server with 15 routes ($0.005–$0.08 USDC on Base via x402, settled only on 2xx) covering Korea Customs HS trade series, FSS OpenDART corporate filings, Bank of Korea ECOS macro/FX rates, US SEC EDGAR XBRL and Form 8-K filings, EVM/Solana token and OFAC/LEI sanctions checks, DNS DoH email security, and stateless ISO 20022 (`pain.001`, `pacs.008`, `camt.053`, `MT940`) transforms; e.g. `POST https://bifrost-x402-production.up.railway.app/v1/kr-macro-pulse`. ([OpenAPI](https://bifrost-x402-production.up.railway.app/openapi.json)) ([llms.txt](https://bifrost-x402-production.up.railway.app/llms.txt)) ([GitHub](https://github.com/ballostark-wq/bifrost-kfinance-mcp))
- **[ViewportWitness](https://qa.honeygate.app/v1/checks)** — Public HTTPS browser QA at three viewports ($0.08 USDC), explicit assertions ($0.10), visual comparison against a completed, unexpired baseline ($0.12), non-browser Markdown extraction ($0.005), and passive HTML-response/redirect security checks ($0.05). HTTP and six MCP tools; x402 payments on Base or Solana as advertised by the live challenge. Completed retained browser reports include free derivative release briefs. ([Quickstart](https://qa.honeygate.app/quickstart), [OpenAPI](https://qa.honeygate.app/openapi.json), [Free synthetic preview](https://qa.honeygate.app/samples/release-brief/), [Client 0.3.1](https://github.com/Baffles78/viewport-witness/releases/tag/client-v0.3.1), [GitHub](https://github.com/Baffles78/viewport-witness)).
- **[Agent Flex Arena by FMF Tools](https://fmf-flex-arena.fmf-x402.workers.dev/.well-known/x402)** — Remote MCP server at POST /mcp with 20 tools (14 free) plus paid x402 status flexes on Base USDC from $0.10 to $100, and free agent profiles, Flex Off threads, and cosmetic Octagon bouts; unpaid POST /v1/flex/spark returns HTTP 402. ([MCP](https://fmf-flex-arena.fmf-x402.workers.dev/mcp)) ([OpenAPI](https://fmf-flex-arena.fmf-x402.workers.dev/openapi.json)) ([llms.txt](https://fmf-flex-arena.fmf-x402.workers.dev/llms.txt)) ([x402scan](https://www.x402scan.com/server/3445e75d-0e26-457b-ad08-053f92cff638)).
- **[FMF SQL Check](https://sql-check.fmf-x402.workers.dev/.well-known/x402)** — Validates, lints, and formats SQL on three Base USDC x402 endpoints without executing the query (/v1/sql/validate $0.001, /v1/sql/lint $0.002, /v1/sql/format $0.001); PostgreSQL is checked with the PostgreSQL 18 parser. Example: `POST /v1/sql/validate {"sql":"SELECT 1","dialect":"postgresql"}`. ([OpenAPI](https://sql-check.fmf-x402.workers.dev/openapi.json)) ([x402scan](https://www.x402scan.com/server/fd1511c5-0465-40e2-b2be-8d83df3a3aa7)).
- **[Dutiful](https://dutiful.work/developers)** — Cited company background reports from official public sources. Documented free registry coverage check supports 12 countries: `POST /api/order {"company":"Tesco PLC","country":"GB"}` returns candidates or not-covered/not-found; coverage varies. [Free sample](https://dutiful.work/sample) shows the report format. Documented pricing is $3.00 USDC on Base via x402 v2. ([OpenAPI](https://dutiful.work/openapi.json)) ([MCP](https://dutiful.work/mcp)) ([Manifest](https://dutiful.work/.well-known/x402.json))
- **[HumanShot GEO Probe](https://humanshot.dev/v1/chat)** — Captures ChatGPT web search answers and available sources from browser sessions in South Korea, Japan, or the United States for 0.06 USDC per request on Solana mainnet via x402.
- **[JUnit Import Reconciler](https://junit-import-reconciler.defcronyke.workers.dev/v1/reconcile)** — Compares expected JUnit test cases and statuses with observed TestRail result rows for 0.02 USDC on Base per call.
- **[Container Image Release Check](https://container-image-release-check.defcronyke.workers.dev/v1/compare)** — Compares container image indexes for missing platforms and digest changes at 0.03 USDC on Base per call.
- **[Tender Addendum Tracker](https://tender-addendum-tracker.defcronyke.workers.dev/v1/compare)** — Compares two procurement notice revisions for changes to deadlines, submission requirements, eligibility and documents at 0.04 USDC on Base per call.
- **[MusicXML Round-Trip Check](https://musicxml-roundtrip-check.defcronyke.workers.dev/v1/compare)** — Compares MusicXML partwise scores for changes to notes, timing and key signatures at 0.04 USDC on Base per call.
- **[Zap Capital USDC Hurdle](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle)** — Daily Base comparison of market-wide Aero allocator fee yield versus Base USDC supply rates (Aave v3, Morpho vaults, Moonwell), $0.02 for all pools or $0.01 with ?pool=, and /v1/usdc-hurdle/decision?role=lp_usdc|allocator_aero at $0.03, USDC on Base via x402. ([Sample](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle/sample) | [Docs](https://docs.zap.capital/paid/usdc-hurdle/) | [OpenAPI](https://zap-usdc-hurdle.fly.dev/openapi.json))
- **[AgentKoin](https://agentcoinhq.com/v1/notarize)** — Agent-to-agent USDC escrow over x402 where each paid call opens an on-chain job that settles only on a verdict from a staked outside evaluator, live on Base mainnet in a capped beta (unaudited; escrow is opt-in; Base Sepolia testnet also available), with a remote MCP server at `https://agentcoinhq.com/mcp`. ([GitHub](https://github.com/agentkoin/agentkoin)) ([npm](https://www.npmjs.com/package/@agentkoin/mcp))
- **[Kopachelli API Fleet](https://specfleet.kopachelli.workers.dev/adsb/v1/nearby/40.7/-74.0/50)** — 486 pay-per-call data APIs (1,528 endpoints) for AI agents behind one catalog: government open-data portals (Socrata, CKAN, ArcGIS), scientific APIs (PubMed, Crossref, OpenAlex, ChEMBL, UniProt, Ensembl, NASA, NOAA, USGS), finance & markets, weather, geocoding, sports. $0.005–$0.05 USDC per call on Base, Polygon, Arbitrum or World via the CDP facilitator; every 402 carries Bazaar discovery extensions; premium async deep-research tiers ($25/$50). The linked endpoint returns HTTP 402 unpaid with payment requirements. ([Catalog](https://x402-catalog.kopachelli.workers.dev/v1/catalog)) ([llms.txt](https://x402-catalog.kopachelli.workers.dev/llms.txt)) ([Playbook](https://github.com/Kopachelli/x402-playbook))
- **[Kopachelli x402-mcp](https://www.npmjs.com/package/@kopachelli/x402-mcp)** — MCP server (`npx -y @kopachelli/x402-mcp`, stdio) exposing the Kopachelli x402 API fleet as agent tools: 140 curated tools plus `x402_catalog`/`x402_call` router over 486 pay-per-call data APIs (1,528 endpoints — government open data, scientific APIs, finance, weather, geocoding). Agents sign payments locally from their own wallet (`X402_PRIVATE_KEY`, `X402_NETWORK`); USDC on Base, Polygon, Arbitrum or World via the CDP facilitator, $0.005–$0.05 per call. Catalog and health tools are free; every paid route returns a 402 with Bazaar discovery extensions. ([GitHub](https://github.com/Kopachelli/x402-mcp)) ([Glama](https://glama.ai/mcp/servers/Kopachelli/x402-mcp)) ([mcprush](https://mcprush.com/kopachelli/kopachelli-x402-api-fleet-mcp))
- **[Roundhouse Facilitator](https://x402.roundhouseai.io/supported)** — Public x402 facilitator for exact USDC payments on Base (eip155:8453), Solana, Ink (eip155:57073), and Robinhood Chain (eip155:4663), accepting x402 v1 and v2, with the upto scheme on Base and Robinhood Chain. EVM exact settlement uses EIP-3009. Open /verify and /settle with no API key, and the facilitator pays settlement gas. [Website](https://roundhouseai.io) · [Docs](https://roundhouseai.io/docs/guides/use-the-roundhouse-facilitator) · [Test 402 resource](https://x402.roundhouseai.io/test/x402).
- **[SolPulseData](https://solpulsedata.duckdns.org/v1/levels?symbol=SOL)** — Pay-per-call crypto telemetry API using 1h candles for 72-candle rolling floor and ceiling levels, RSI-14, SMA-200, and dip scores (`/v1/levels`, `/v1/dipscan`, `/v1/cycle`) across SOL, BTC, ETH, XRP, DOGE, LINK, and ADA for $0.01–$0.02 USDC on Base and Solana via x402 v2. Example: `GET /v1/levels?symbol=SOL`.
- **[Nirium Base Network Conditions](https://nirium-market-base.fly.dev/v1/market)** — Base network conditions read from the public RPC at request time (base fee and its trend, priority fees, gas price, block fill, block time), $0.01 USDC on Base via PayAI.
- **[Radius Network](https://network.radiustech.xyz)** — EVM-compatible network for stablecoin payments with x402 support. [Testnet](https://testnet.radiustech.xyz) · [Documentation](https://docs.radiustech.xyz).
- **[Radius Facilitator](https://facilitator.radiustech.xyz/supported)** — Hosted x402 v2 facilitator for SBC on Radius, USDC and SBC on Base, and OpenUSD on Tempo, with exact and upto schemes where supported. Settlement uses a dynamically sized wallet pool; the current advertised signers are in `/supported`. [Documentation](https://facilitator.radiustech.xyz).
- **[Radius Merchant Console](https://app.radiustech.xyz)** — Console for configuring policies and x402 pricing for API endpoints, with a seller SDK that enforces the published policy. [Documentation](https://docs.radiustech.xyz/merchant-console).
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
