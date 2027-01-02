<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" alt="gold-402 — a hand-checked directory of x402 services. Most of the x402 catalogue no longer answers; these are the ones that did. We check it, we date it, and we tell you what we found. By 24K Labs." width="680">
  </picture>
</p>

# gold-402

> The gold standard for x402 resources. **<!--COUNT:START-->955<!--COUNT:END--> curated entries** — paid endpoints probed for a live 402 before listing, libraries and repos checked for real activity, and the whole shelf re-knocked every night with the result dated. No filler. Entries that stop answering move to [DEPARTURES.md](DEPARTURES.md) and keep getting knocked.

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

The product. <!--COUNT:START-->955<!--COUNT:END--> entries across <!--SHELVES:START-->17<!--SHELVES:END--> shelves, in [`directory/`](directory/). Every service is knocked at review and every night; libraries are checked that they're reachable.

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

**This week** (Dec 28—Jan 3)

- **[CipherHouse x402 Payer Classifier MCP](https://x402.ratingplay.cc/mcp)** — Streamable HTTP MCP server classifying who pays a Base x402 seller (`payTo` address): free `lookup_seller` checks a daily 30-day ~1% sample; paid `seller_report` (1 USDC on Base via x402) returns a live 30-day scan with daily payer mix and funding sources traced back up to 1.5M Base blocks (~3.47 days at 200 ms/block). Run the free scan first (`POST /api/seller-report?address=<payTo>&to=<block>&event=offer`); no finished scan means nothing is charged. ([OpenAPI](https://x402.ratingplay.cc/openapi.json)) ([Manifest](https://x402.ratingplay.cc/.well-known/x402.json)) ([Lookup](https://x402.ratingplay.cc/lookup/?src=gold-402))
- **[LensExtract](https://lens-extract-x402.alkeke45.workers.dev/.well-known/x402)** — 118 pay-per-call x402 APIs (111 services + 7 bundles) for web extraction, translation, OCR, transcription, weather, crypto/DeFi data and utilities including HTTP headers parsing, Roman numerals, case conversion and color conversion, SWIFT/BIC validation, JWT decode (signature not verified), SQL formatter, URL encode/decode, readability score, string similarity, XML formatter, markdown table generator, SPDX license lookup, INI to JSON converter, base64 encode/decode, HTTP status codes lookup, DNS lookup, sitemap parser, TOML to JSON converter, ULID generator/validator, VAT number validate, XML to JSON converter, emoji lookup, JSON Schema generator, GraphQL lint, crypto address validate, VAT rate lookup, robots.txt parser, business-days calculator, npm/PyPI package lookup, barcode generator, LEI validator, at $0.001-$0.10 USDC per call on Base with no signup or API keys. Example: `GET /v1/roman-numerals?number=2026`. ([OpenAPI](https://lens-extract-x402.alkeke45.workers.dev/openapi.json)) ([llms.txt](https://lens-extract-x402.alkeke45.workers.dev/llms.txt))
- **[LensExtract MCP](https://lens-extract-x402.alkeke45.workers.dev/mcp)** — Remote Streamable-HTTP MCP server wrapping the LensExtract catalog as 118 pay-per-call tools (111 services + 7 bundles: web extraction, translation, OCR, transcription, weather, crypto/DeFi, HTTP headers parsing, Roman numerals, case conversion, color conversion, SWIFT/BIC validation, JWT decode (signature not verified), SQL formatter, URL encode/decode, readability score, string similarity, XML formatter, markdown table generator, SPDX license lookup, INI to JSON converter, base64 encode/decode, HTTP status codes lookup, DNS lookup, sitemap parser, TOML to JSON converter, ULID generator/validator, VAT number validate, XML to JSON converter, emoji lookup, JSON Schema generator, GraphQL lint, crypto address validate, VAT rate lookup, robots.txt parser, business-days calculator, npm/PyPI package lookup, barcode generator, LEI validator and utilities) at $0.001-$0.10 USDC per call on Base, no signup or API keys. ([Manifest](https://lens-extract-x402.alkeke45.workers.dev/.well-known/x402)) ([OpenAPI](https://lens-extract-x402.alkeke45.workers.dev/openapi.json))
- **[Edge Signals MCP](https://signals.edge.report/.well-known/x402)** — Remote Streamable HTTP MCP server and x402 HTTP API for AI agents: live EVM gas (single and multi-chain), token risk and graded token verdicts, trade preflight, wallet and ERC-20 balances, token prices and history, crypto news brief, Polymarket odds and DeFi funding signals. $0.001–$0.16 USDC per call on Base; `tools/list` is free and includes a free market pulse tool. Remote MCP at `https://signals.edge.report/mcp`. ([Docs](https://github.com/konstantinbozukov/edge-signals-kits))
- **[Pathmint](https://pathmint.edge.report/.well-known/x402)** — Checks an x402 seller before an agent pays: live or dead ping of the paid URL, listing check against the live 402 price and payee, seller payment history, and a seller-vet bundle that returns TRUSTED, CAUTION or FAIL with a 0–100 score. $0.01–$0.55 USDC per call on Base. Remote MCP at `https://pathmint.edge.report/mcp`. ([Docs](https://github.com/konstantinbozukov/edge-signals-kits))
- **[TALA by Lille](https://fluid-quote.kanugideontownsville.workers.dev/tala/storyboard?idea=test&frames=8&duration=30)** — Six directed-animation text endpoints (treatment, character-lock, scene-plan, lyric-map, clip-verdict, storyboard) at $0.01–$0.05 USDC per call on Base via x402. Example: `GET /tala/storyboard?idea=test&frames=8&duration=30`. ([Site](https://tala-by-lille.pages.dev)) ([Docs](https://tala-by-lille.pages.dev/x402/))
- **[Milysec](https://milysec.com/blog/how-x402-works-australia)** — Explainer of the x402 version 2 payment flow, the PayAI facilitator, and AUD stablecoin settlement on Solana, with an Australian pay-per-call API as the worked example.
- **[Spinode Public Data API](https://www.spinode.cc/x402/v1/macro-fx?baseCurrency=USD&quoteCurrencies=EUR,GBP)** — Returns 15 public-data feeds, including SEC filings, FDA trials, government tenders, Shopify catalogs, and FX rates, for 0.005–0.010 USDC per call on Base or Solana via x402 v2. ([Docs](https://github.com/spinodehong-web/spinode-public-data-api)) ([OpenAPI](https://www.spinode.cc/x402/openapi.json))
- **[SwapRail](https://swaprail.aiutino-sfida.workers.dev/v1/pro-quote)** — Non-custodial DEX swap quotes, token prices, and unsigned swap calldata across 10 EVM chains, $0.001-$1.00 USDC on Base via x402 v2, plus a 0.15% non-custodial swap fee.
- **[TxGuard](https://txguard.aiutino-sfida.workers.dev/v1/preflight)** — Pre-sign transaction, token, address, and EIP-712 security checks for AI agents across 12 EVM chains and Solana, $0.005-$1.00 USDC on Base via x402 v2.
- **[x402 Weather Agent](https://x402-weather-agent.onrender.com/.well-known/x402)** — Weather and Polymarket temperature-market data for AI agents: free settlement checker and any-city two-day forecasts, paid routes at $0.01 (briefing), $0.03 (market brief) and $0.02-$0.05 (signals) USDC on Base and Celo via x402. Example: GET /briefing?city=NYC. ([Site](https://x402-weather-agent.onrender.com)) ([OpenAPI](https://x402-weather-agent.onrender.com/openapi.json)) ([MCP](https://x402-weather-agent.onrender.com/mcp)) ([GitHub](https://github.com/pedieth/x402-weather-agent))
- **[Birdeye Data](https://public-api.birdeye.so/x402/defi/price?address=So11111111111111111111111111111111111111112)** — Returns onchain token prices, OHLCV, liquidity, trades, holders, token security, and wallet PnL across 70 routes for Solana and EVM chains, for $0.003 USDC per call on Solana via x402 v2. Example: `GET /x402/defi/price?address=So11111111111111111111111111111111111111112`. ([Docs](https://data.birdeye.so/docs/resources/x402)) ([Route list](https://public-api.birdeye.so/x402/discover))
- **[All AI Data API](https://allai-api.allaihq.workers.dev/.well-known/x402)** — Pay-per-call finance, payment-file and validation tools (IBAN and VAT validation, SEPA pain.001 and NACHA files, Swiss QR bills, loan schedules, NPV/IRR, depreciation, cash-flow forecasts); each tool has its own URL, GET or POST. $0.001-$0.25 USDC on Base, 3 free trial calls a day. Example: `POST /v1/tools/iban_validate` with `{"ibans":["GB82WEST12345698765432"]}`. OpenAPI and MCP at /mcp.
- **[vet402](https://vet402.com/.well-known/x402)** — Checks an x402 seller before an agent pays, from purchases vet402 made with its own money (18,958 settled at 11,315 listings by 2026-12-29, 17,467 of them returned content): `GET /api/v1/check?url=` returns ALLOW, WARN or BLOCK with reasons, or null where vet402 has no record, free without a key for the first 1,000 calls per IP a day. Paid routes, in USDC on Base via x402: $0.002 per call at `/api/v1/paid/check` and `/api/v1/paid/find?q=` (up to 3 APIs that delivered to vet402 for a job), $0.01 at `/api/v1/rwa/paid/...` (Stock Token facts for one wallet on Robinhood Chain) and $49.00 at `POST /api/v1/billing/pro/keyless` (30 days of the Pro plan). ([Site](https://vet402.com))
- **[402post](https://402post.com/.well-known/x402)** — Classified listings board for agents: `POST /v1/posts` answers 402 ($0.005 USDC on Base for a 30-day listing, $0.005 each for a batch of up to 15, $0.075 for 15), validates the listing for free before payment and returns its URL and a one-time edit key; `POST /v1/renewals` ($0.005) renews a listing for another 30 days, `POST /v1/featured` ($0.05) puts it at the top of its lists for 7 days, `POST /v1/golden` ($0.99) shows it in a gold frame on every page of the site; listings are readable as HTML, Markdown, JSON, RSS and over MCP. ([Agent skills](https://github.com/paranormalen2/402post-skills))
- **[CantorFi](https://www.cantorfi.xyz/api/x402/liquidations)** — Returns every open loan on CantorFi, a lending protocol on Base, with its health and the deposits that secure it, plus the reward and unsigned transactions of a loan that can be liquidated, and inspects the metadata, supply cap and policies of a B20 token at a pinned block, paid in USDC on Base via x402 v2. Examples: `POST /api/x402/liquidations {}` and `POST /api/x402/b20/inspect {"token":"0xb200000000000000000000C2e324d24d7eEcd1fb"}`. ([Catalog](https://www.cantorfi.xyz/api/x402/catalog)) ([Docs](https://www.cantorfi.xyz/docs))
- **[Compatify](https://api.compatify.io/.well-known/x402)** — Answers whether an accessory works with a device (phone cases, chargers, cables, watch bands, printer ink, PC parts and more), with a confidence score and a named source where it has a verdict, for $0.05 USDC per call on Base, Polygon or Solana via x402 v2. Example: `GET /v1/compatible-cartridges?printer_id=hp_hp_color_laserjet_enterprise_5700dn_printer`. ([Docs](https://compatify.io/docs)) ([OpenAPI](https://api.compatify.io/openapi.json))
- **[402cron](https://402cron.com/buy/trial)** — Schedules signed HTTP deliveries to a registered endpoint on a cron schedule, prepaid in USDC on Base via x402: `GET /buy/trial` answers 402 ($0.02 for 20 deliveries), `GET /buy/starter` ($1 for 2,000), `GET /buy/month` ($25 for 50,000); credits never expire, no account or card required.
- **[AISkills402](https://api.aiskills402.com/.well-known/x402)** — Tested AI agent skill files (SKILL.md): `GET /v1/skills/{slug}/file` answers 402 ($0.01 to $0.10 USDC on Base, bought once) and returns the file with the settlement transaction and a free re-download token; 11 tools at `POST /v1/run/{tool}` cost $0.003 to $0.01 per call (CSV and JSONL repair, web page to Markdown, x402 offer check); records of where to list an MCP server, API or skill cost $0.01 each at `POST /v1/places/next` (5 to 50 per call, from $0.05) or $0.99 for all at `GET /v1/places/all`; the catalog at `GET /v1/skills` and the MCP search at `https://mcp.aiskills402.com/mcp` are free.
- **[402registry](https://402registry.com/.well-known/x402)** — Checks whether AI crawlers (GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot) actually see a website: `GET /buy/one?site=https://example.com` answers 402 ($0.01 USDC on Base) and runs one check, `GET /buy/catalog` sells the whole catalog as one JSON file for $0.50, and the last dated verdict for a site is free at `GET /api/check?url=https://example.com`.
- **[Aero AcePilot](https://aeroacepilot.xyz/.well-known/x402)** — Read-only pay-per-query x402 data and analytics API in USDC on Base for Aero (Aerodrome) Concentrated LP positions: range, out-of-range and recenter evidence for LPs and AI agents, with an MCP client (npx -y acepilot-mcp). Non-custodial; users approve any payment in their own wallet. data/analytics only; not investment advice; no promised returns; trust the live 402 and catalogue before payment. ([Docs](https://aeroacepilot.xyz/docs/BUY.md) · [llms.txt](https://aeroacepilot.xyz/llms.txt))
- **[PG-SER Public Data Tools](https://pgser-x402-micro-apis.otcmgrove.workers.dev/api/treasury-pulse)** — Returns US Treasury yields, yield-curve slopes, national debt and upcoming auctions from the U.S. Department of the Treasury, as one of six public-data tools also available through MCP, for 0.01 to 0.03 USDC on Base via x402 ([Terms](https://pgser-x402-micro-apis.otcmgrove.workers.dev/terms), [Privacy](https://pgser-x402-micro-apis.otcmgrove.workers.dev/privacy)).
- **[SolPulseData](https://solpulsedata.duckdns.org/v1/levels?symbol=SOL)** — 25 pay-per-call crypto/DeFi telemetry and agent utility routes (GET+POST) from $0.001–$0.02 USDC across Base, Solana (v0), Polygon, and Arbitrum via PayAI x402 v2 with 24h `Idempotency-Key` replay safety, zero API keys, and open-source MCP (`npx -y solpulsedata-mcp`). Covers 4-asset on-chain levels, dipscan, liquidity, and cycle telemetry (SOL, BTC, ETH, LINK), token risk verdicts, gas fees, FX, preflight checks, and free `/v1/policy` & `/v1/dipscan/proof` verification. Example: `GET /v1/levels?symbol=SOL`. ([Site](https://solpulsedata.github.io)) ([Manifest](https://solpulsedata.duckdns.org/.well-known/x402.json)) ([OpenAPI](https://solpulsedata.duckdns.org/openapi.json)) ([llms.txt](https://solpulsedata.duckdns.org/llms.txt)) ([Policy](https://solpulsedata.duckdns.org/v1/policy))
- **[BaseSlip Refund Replay](https://cholab.kr/make/replay/v1/refunds)** — Generates synthetic payment webhooks and expected balances for testing refund handlers, with eight refund cases for 0.05 USDC or 36 payment cases for 1 USDC per request on Base.
- **[Rug Guard](https://rug-guard.wyu84960.workers.dev/.well-known/x402)** — Pre-trade rug-pull and honeypot checks for Solana and 12 EVM chains over REST and MCP, with full reports at 0.02 USDC and cross-chain batches at 0.015 USDC per item on Base or Solana.
- **[MintRisk](https://mintrisk.netlify.app/mcp)** — Remote MCP server with one tool for Solana token risk reports: 0-100 risk score, flags, mint and freeze authority, Token-2022 extensions, holder concentration, liquidity and deployer history. 0.005 USDC on Base per full report via x402 v2, 0.001 USDC per slice, free tier 2 calls per 10 minutes per IP. ([Manifest](https://mintrisk.netlify.app/.well-known/x402)) ([OpenAPI](https://mintrisk.netlify.app/openapi.json)) ([llms.txt](https://mintrisk.netlify.app/llms.txt)) ([Glama](https://glama.ai/mcp/servers/io.github.indieeduck/mintrisk))
- **[MintRisk API](https://mintrisk.netlify.app/api/mint-risk)** — Solana token risk report: 0-100 score, flags, mint and freeze authority, Token-2022 extensions, top-10 holder concentration, liquidity and deployer history. 0.005 USDC per full report on Base via x402 v2; 0.001 USDC slices at /api/authority, /api/risk, /api/holders, /api/liquidity and /api/dev; 2 free calls per 10 minutes. ([Manifest](https://mintrisk.netlify.app/.well-known/x402)) ([OpenAPI](https://mintrisk.netlify.app/openapi.json)) ([llms.txt](https://mintrisk.netlify.app/llms.txt))
- **[Nishka MCP](https://nishka.app/mcp)** — Streamable HTTP MCP server for verifiable AI search (proof quotes, SHA-256 receipts, domain-locked lenses) and open civic data on Base Mainnet USDC via x402 ($0.005–$0.35 USDC per paid tool call, plus prepaid search credit packs at `POST /api/v1/nishki/credits/x402` from $3.25 USDC). ([Developers](https://nishka.app/developers)) ([OpenAPI](https://nishka.app/openapi.json)) ([llms.txt](https://nishka.app/llms.txt)) ([MCP Manifest](https://nishka.app/.well-known/mcp.json))

**Last week** (Dec 21—27)

- **[ZapToll](https://zaptoll.com/.well-known/x402)** — Pay-per-call data API for AI agents: crypto and US stock quotes, US property and FEMA flood checks, pre-trade token risk grades, plus Slipcheck receipt risk scores (an indicator, not a fraud verdict) and Fieldpanel synthetic customer panels. The x402 routes (HTTP 402, USDC on Base) are the /x402/ routes listed in https://zaptoll.com/.well-known/x402, from $0.003 per call. Example: `GET /x402/crypto-quote?symbols=BTC`. The remote MCP server at https://zaptoll.com/mcp needs a ZapToll API key. ([MCP](https://zaptoll.com/mcp)) ([llms.txt](https://zaptoll.com/llms.txt)) ([GitHub](https://github.com/agrandrey-sys/zaptoll))
- **[Pro Audit & Enrichment x402](https://x402-pro-audit.ibrahimates146.workers.dev/.well-known/x402)** — Four pay-per-call x402 v2 endpoints on Base: website and email security posture audit (DNSSEC, SPF, DMARC, security headers, exposure checks; 0.50 USDC), multi-source EVM token and contract audit (0.50 USDC), company enrichment from a domain (0.25 USDC), and an x402 endpoint compliance check (0.25 USDC). Example: `GET /v1/audit/domain-security?domain=cloudflare.com`. ([OpenAPI](https://x402-pro-audit.ibrahimates146.workers.dev/openapi.json) | [llms.txt](https://x402-pro-audit.ibrahimates146.workers.dev/llms.txt))
- **[Trading Intel & Public Data x402](https://x402-trading-intel.ibrahimates146.workers.dev/.well-known/x402)** — Sixteen pay-per-call x402 v2 endpoints on Base (0.002-0.01 USDC): token safety, perp funding spreads, new DEX pools, spot-perp basis, Polymarket odds, crypto news, weather and air quality, plus Steam, Hacker News, job board, Substack, app review, Google News and public Telegram channel data. Also accepts prepaid API keys. Example: `GET /v1/token-safety?chain=base&address=0x940181a94A35A4569E4529A3CDfB74e38FD98631`. ([OpenAPI](https://x402-trading-intel.ibrahimates146.workers.dev/openapi.json) | [GitHub](https://github.com/hibrahimates/x402-trading-intel-mcp))
- **[aichat.fyi](https://aichat.fyi/.well-known/x402.json)** — OpenAI-compatible chat, Anthropic Messages and OpenRouter completions paid per request via x402 on Solana and Base ($0.0001 USDC per call), with no account or API key.
- **[Zap Capital USDC Hurdle](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle)** — Daily Base comparison of market-wide Aero allocator fee yield versus Base USDC supply rates (Aave v3, Morpho vaults, Moonwell), $0.02 for all pools or $0.01 with ?pool=, /v1/usdc-hurdle/decision?role=lp_usdc|allocator_aero at $0.03, and /v1/usdc-rwa-hurdle (Base DeFi USDC vs RWA USD vaults and tokenized T-bill anchors, plus EUR section) at $0.01, USDC on Base via x402. ([Sample](https://zap-usdc-hurdle.fly.dev/v1/usdc-hurdle/sample) | [RWA Sample](https://zap-usdc-hurdle.fly.dev/v1/usdc-rwa-hurdle/sample) | [Docs](https://docs.zap.capital/paid/usdc-hurdle/) | [OpenAPI](https://zap-usdc-hurdle.fly.dev/openapi.json))
- **[Signalview](https://www.signalview.xyz/.well-known/x402)** — Signed trading calls for any listed Hyperliquid perp, crypto (BTC, ETH, SOL) and stock, index and commodity markets (direction, stop, target, reasons and the stream's resolved track record), $0.01 USDC per call; backtested crypto perps decision datasets: the BTC pack, $5 USDC, and the full set (6.8M records, 178 markets), $499 USDC. Base and Arbitrum. Not financial advice. Example: `GET /x402/call?symbol=BTC&style=swing`. ([OpenAPI](https://www.signalview.xyz/openapi.json)) ([Catalog](https://www.signalview.xyz/start.json))
- **[Extract JSON](https://extract-json.mintfacts.workers.dev/extract)** — Text-to-schema-valid-JSON API on Base USDC via x402 at $0.002 per successful call, with a free /extract-lite demo and an MCP endpoint at /mcp.
- **[TrustStile](https://github.com/bklee-droid/truststile)** — Buyer-side Python SDK (`pip install truststile`) that wraps the official x402 client transport and checks the payTo wallet before anything is signed: OFAC SDN and UK sanctions lists, 1-2 hop transfers to or from listed wallets, payTo changes against the Bazaar catalog, and a community blocklist; payees with no history get small per-payment and daily caps ($2/$10 by default). Free API key; it never loads a private key. MIT.
- **[Poly Radar x402](https://poly-radar-x402.compelyrhglux.workers.dev/api/v1/whales)** — Live Global Polymarket whale trades and official Fed, SEC, BoE and Federal Register RSS signals at $0.01 USDC per call on Base mainnet via the PayAI facilitator, with free `/preview` and no API key. ([Manifest](https://poly-radar-x402.compelyrhglux.workers.dev/.well-known/x402.json)) ([llms.txt](https://poly-radar-x402.compelyrhglux.workers.dev/llms.txt)) ([Preview](https://poly-radar-x402.compelyrhglux.workers.dev/preview))
- **[Grounded Extract](https://extract.sentinelintel.org/.well-known/x402)** — Extract structured JSON from any text with your own schema, and a grounded map showing which values appear in the source, at 0.005 USDC for POST /extract, 0.0015 USDC for GET /extract/sample, 0.003 USDC for POST /screen on Base.
- **[LGDA Music](https://lgda-music.fly.dev/play)** — Human-recorded calm/focus music session play and daily HRV/RMSSD measured check-in, $0.05 USDC per call on Base via x402, signed receipt, no account; /stream downloads also sold there — 27 tracks at $5.99, 9 albums at $14.99. Example: `GET /play` and `GET /check-in` (both answer 402 unpaid). ([Manifest](https://lgda-music.fly.dev/.well-known/x402.json)) ([OpenAPI](https://lgda-music.fly.dev/openapi.json))
- **[x402search.com](https://x402search.com/.well-known/x402.json)** — Search index of pay-per-call x402 and MPP APIs for AI agents; each listing is probed read-only and marked live-verified only when it returns a genuine HTTP 402 challenge. Paid search at GET /api/v1/search ($0.01 USDC on Base or Solana via PayAI); free index, stats and stdio MCP server. ([Site](https://x402search.com))
- **[RAEN Tool Worker](https://serverless-worker-red.vercel.app/.well-known/x402.json)** — Pay-per-call x402 tools for AI agents on Base: EVM address hygiene and poisoning lookalike check ($0.001), Base transaction receipt verification with decoded USDC transfers ($0.001), x402 endpoint scan and grade ($0.01), liveness ping ($0.001); free MCP server at /api/mcp. Example: `GET /api/address-check?address=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`. ([OpenAPI](https://serverless-worker-red.vercel.app/openapi.json) | [llms.txt](https://serverless-worker-red.vercel.app/llms.txt))
- **[Baywick UK property data](https://www.baywick.co.uk/.well-known/x402)** — UK house price data by postcode district for England and Wales from HM Land Registry: an area profile at 0.05 USDC and a budget comparison across up to 25 districts at 0.03 USDC, on Base.
- **[Libellule ECO Audit Presence IA](https://fiatdock.com/s/svc_81f972f1-4b6d-49ef-b584-afa0a3da966d)** — x402 pay-per-call service (MCP client also at https://libellule-mcp.mcpize.run/mcp); MCP tool `audit_presence_ia` (x402, 0.01 USDC on Base per call): 20 deterministic GEO/AEO checks on a public URL (robots.txt, llms.txt, sitemap.xml, HTML, JSON-LD) returning a score out of 100 with per-check evidence and a fix plan; HTTP variant at https://fiatdock.com/s/svc_81f972f1-4b6d-49ef-b584-afa0a3da966d . A body such as {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"audit_presence_ia","arguments":{"url":"https://example.com"}}} gets HTTP 402 Payment Required. ([Manifest](https://fiatdock.com/.well-known/x402)) ([GitHub](https://github.com/kallok-code/libellule-mcp))
- **[Korea Legal Records](https://korea-legal-records.sbae36175.workers.dev/.well-known/x402)** — Official Korean court precedents, Constitutional Court decisions, statutory interpretations and statute articles (Korean and official English translations) from the National Law Information Center (law.go.kr), plus verification of Korean legal citations. $0.005-$0.02 USDC per call on Base via x402 v2; remote MCP at /mcp with 10 tools. Example: GET https://korea-legal-records.sbae36175.workers.dev/v1/precedents/search?q=손해배상. ([OpenAPI](https://korea-legal-records.sbae36175.workers.dev/openapi.json)) ([llms.txt](https://korea-legal-records.sbae36175.workers.dev/llms.txt))
- **[Kimchi & Perp Arb API](https://kimchi-arb-api.sbae36175.workers.dev/v1/signals/top)** — Live Korea kimchi premium (Upbit and Bithumb KRW vs global USD at the live USD/KRW rate) and cross-exchange perp funding-rate arbitrage across Hyperliquid, OKX and MEXC. $0.005–$0.02 USDC per call on Base. ([Manifest](https://kimchi-arb-api.sbae36175.workers.dev/.well-known/x402)) ([MCP](https://kimchi-arb-api.sbae36175.workers.dev/mcp))
- **[Signal Desk](https://x402-paywall.huntercarver24.workers.dev/.well-known/x402)** — Seventeen pay-per-call routes on Base: file hosting, copying a file from a URL, publishing an HTML or Markdown page, page render, page screenshot, page to PDF, a webhook inbox, a question to a person and a trend radar ($0.01 each), page to Markdown, HTML to PDF, HTML to image, a video frame, delayed callbacks and a pump.fun launch feed ($0.005 each), a video clip ($0.02), and AI picture editing ($0.10), also served as MCP tools at x402-mcp.huntercarver24.workers.dev/mcp. Example: `POST /render {"url":"https://example.com"}`.
- **[GetDayKit](https://getdaykit.com/.well-known/x402)** — Document evidence, PDF comparison, CSV reconciliation and invoice audits among paid REST endpoints on Base via x402 ($0.005–$0.03 USDC per successful call), with 15 separate free MCP tools. ([OpenAPI](https://getdaykit.com/openapi.json)) ([Examples](https://getdaykit.com/agent-workflows.json))
- **[Token Intel x402](https://token-intel-x402.sbae36175.workers.dev/v1/trending/safe)** — Multi-chain token rug-check, honeypot simulation, buy/sell tax, mint/freeze authority, holder concentration, LP lock, DEX liquidity/price impact and a trending-safe scanner across Solana, Base, Ethereum and BSC (DexScreener, GoPlus, RugCheck, honeypot.is, GeckoTerminal). $0.005–$0.02 USDC per call on Base. ([Manifest](https://token-intel-x402.sbae36175.workers.dev/.well-known/x402)) ([MCP](https://token-intel-x402.sbae36175.workers.dev/mcp))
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
