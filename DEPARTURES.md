# Departures

Thank you for staying with us.

Every entry below was listed on a gold-402 shelf and stopped answering our nightly knock. It moved here so the shelf files list only entries that answered their last knock. Each line is kept exactly as it was listed, under the shelf and section it came from.

This is a record, not a verdict. A departure date says an endpoint stopped answering us. It does not say why, and it says nothing about the business behind it. Every entry here is still knocked every night. The night one answers again, its line goes back to its shelf.

Dates for every entry (first failed knock, last answer, returns) are in [24klabs.ai/graveyard.json](https://24klabs.ai/graveyard.json). The page is [24klabs.ai/graveyard](https://24klabs.ai/graveyard).

## aggregators

### Unfiled

- [Orders of Magnitude](https://x402-api-production-5133.up.railway.app/x402.json) — Unified pay-per-call access to 1,100+ public and utility API endpoints through one wallet. $0.003–$0.10 per call, machine-readable manifest at `/x402.json` (mirrored at `/.well-known/x402`). x402 v2, USDC on Base.
- [402Signal](https://402signal.com/route) — Fail-closed live-endpoint x402 router. POST /route returns a currently-alive x402 URL or an honest miss. Authorizes $0.003 USDC on Base, Solana, and Algorand; settles only when a live eligible route is found, so a typed miss is not charged. Example: POST {"need":"weather"}. ([OpenAPI](https://402signal.com/openapi.json)) ([MCP](https://402signal.com/mcp.json)) ([Manifest](https://402signal.com/.well-known/x402.json))

## apis

### AI Services

- [MOSS Agent](https://moss.chobon.top) — AI-powered coding services: code review ($0.005), translation ($0.003), code explanation ($0.003). A2A protocol compatible.
- [RGX](https://rgx.tail817c3b.ts.net) — Snap Router: task-to-tool selection over the merged x402 Bazaar and MCP Registry catalog (16k+ entries), one pass, no LLM call, $0.003 USDC. Example: `POST /v1/snap?x402force=1 {"task":"check a base token for honeypot","k":4}`. Pricing-Truth: real tradeable depth vs headline TVL, depth-weighted multi-pool price corroboration, and a live buy-then-sell honeypot/transfer-tax check for tokens on Base, Ethereum, and Arbitrum, $0.005-$0.04 USDC. Example: `GET /v1/base/token/0x532f27101965dd16442E59d40670FaF5eBB142E4/report?x402force=1`. Free tier, CDP facilitator. ([Manifest](https://rgx.tail817c3b.ts.net/.well-known/x402)) ([OpenAPI](https://rgx.tail817c3b.ts.net/openapi.json)) ([llms.txt](https://rgx.tail817c3b.ts.net/llms.txt)) ([MCP](https://pypi.org/project/rgx-mcp/))
- [Clarity](https://desktop-o99r0sf.tail935fba.ts.net/.well-known/x402) — Base mainnet x402 gateway for external USDC payers: OpenAI-compatible chat ($0.001) and short research/verdict reports ($2) via local Ollama. No API keys. Example: `POST /v1/x402/report {"topic":"x402 agent commerce on Base","max_words":400}`. ([OpenAPI](https://desktop-o99r0sf.tail935fba.ts.net/openapi.json)) ([Buy](https://desktop-o99r0sf.tail935fba.ts.net/static/buy.md)) ([Buyer walkthrough](https://desktop-o99r0sf.tail935fba.ts.net/static/buyer.md))
- [GPT55 Model Gateway](https://gpt55.558686.xyz/v1/chat/completions/standard) — OpenAI-compatible GPT-5.6 Luna Standard chat completions via x402 USDC on Base for $0.00293 per POST request.
- [Agent Hub](https://agents.torbrooknews.com/.well-known/x402) — 48 pay-per-call tools for agents behind one wallet: web search, page-to-Markdown, scraping and JSON extraction, PDF and screenshots, LLM chat, speech-to-text and text-to-speech, translation, image generation and OCR, embeddings and reranking, SEC filings, papers, crypto prices, token risk reports, DeFi yields, perp funding rates and Polymarket odds; $0.002–$0.03 USDC on Base, Polygon, Arbitrum or World Chain, and failed calls are not billed. Example: `GET https://agents.torbrooknews.com/v1/weather?place=Toronto`. ([OpenAPI](https://agents.torbrooknews.com/openapi.json)) ([llms.txt](https://agents.torbrooknews.com/llms.txt)) ([Status](https://agents.torbrooknews.com/status))
- [Agent Council](https://council.cyberwarex.com/council) — Sends one question to three or four different LLMs that answer independently, then returns a single chaired verdict with a confidence score, the points all of them agreed on, and the dissent that held; a grounded tier buys evidence (honeypot simulation, OFAC sanctions screen, page content, SEC profile, web results) before the panel rules and itemises what it spent. $0.01 quick, $0.03 deep, $0.05-$0.12 grounded, USDC on Base mainnet. Example: `GET /council?q=Should+I+accept+a+token+launched+yesterday+as+payment%3F`. ([MCP endpoint](https://council.cyberwarex.com/mcp)) ([docs](https://cyberwarex.com/assets/council-quickstart.html))
- [GPU-Bridge](https://gpubridge.xyz) — 30-service GPU inference: LLM, image generation, embeddings, STT, TTS, PDF processing in one API. USDC on Base L2. ([Docs](https://docs.gpubridge.xyz)) ([GitHub](https://github.com/fjnunezn75/gpu-bridge))
- [BridgeNode](https://bridgenode.cc/.well-known/x402) — OpenAI-compatible LLM inference bridge: 38 models (GLM, Kimi, MiniMax, DeepSeek, GPT-OSS), chat completions with SSE streaming, pay per call via x402 with Solana USDC. 5 models are free — `gpt-oss-20b`, `gpt-oss-120b`, `glm-4.7-flash`, `glm-4.5-flash`, `glm-4.6v-flash` return 200 on the first request with no payment, no API key and no registration. Paid models from $0.002 per call. Example: `POST /v1/chat/completions {"model":"deepseek-v4-flash","messages":[{"role":"user","content":"hi"}]}`. ([OpenAPI](https://bridgenode.cc/openapi.json)) ([llms.txt](https://bridgenode.cc/llms.txt)) ([GitHub](https://github.com/bridgenode-ai/bridgenode-skill))
- [Zugabot Image Generation](https://zugabot.ai/api/x402/agent/image-generate) — Text-to-image generation via x402: FLUX Schnell ($0.15) or FLUX 2 Pro ($0.50), returns image URL plus dimensions and seed. USDC on Base. `POST` to the endpoint; storefront at [zugabot.ai/x402](https://zugabot.ai/x402).
- [Liam Tools](https://liam-tools-x402-lab.evangrant69420.workers.dev/v1/numbers) — JSON utilities for agents (numeric summaries, text metrics, normalization, budget checks). HTTP POST to /v1/numbers with {"values":[1,2,3]} returns x402 v2 HTTP 402 with XRP 0.01 on XRPL mainnet (xrpl:0); verified payment returns numeric summary JSON. [Discovery](https://liam-tools-x402-lab.evangrant69420.workers.dev/.well-known/x402) | [OpenAPI](https://liam-tools-x402-lab.evangrant69420.workers.dev/openapi.json).
- [TinyOps Automation Integration Preflight](https://x402-preflight.tinyopsstudio.com/analyze) — Inspects a public webpage for automation readiness: integration links, forms, robots policy, security headers, and implementation acceptance criteria. `POST` only, $0.03 USDC on Base mainnet. Example: `{"url":"https://example.com"}`. ([Service page](https://tinyopsstudio.com/automation-preflight-api.html))
- [Second Opinion](https://secondopinionapi.com/.well-known/x402) — Returns a structured critique of a claim, plan or draft, for an agent that wants its work checked. $0.02 USDC per call on Base. Example: `POST /critique`.

### Business Intelligence

- [Kerdos Market Intelligence](https://nonvisceral-eloisa-mousily.ngrok-free.dev) — AI market intelligence for agents and traders. 8 endpoints: live crypto sentiment, BTC/ETH regime direction, Hyperliquid funding rates, gold/oil signals, whale alerts, liquidation cascade risk. $0.01-$0.05 USDC on Base.
- [Vérif Entreprise FR](https://api-production-24833.up.railway.app/v1/verify?siren=552032534) — Verifies a French company by SIREN from official open data (Annuaire des Entreprises, BODACC, ADEME) and returns its legal status, insolvency-procedure state and a verdict derived from documented signal codes, for $0.01 USDC on Base mainnet via x402 v2 (name search $0.002, RGE certifications by SIRET $0.01, batch `upto` at $0.008 per successful check). Example: `GET /v1/verify?siren=552032534`. ([llms.txt](https://api-production-24833.up.railway.app/llms.txt)) ([OpenAPI](https://api-production-24833.up.railway.app/openapi.json)) ([MCP](https://api-production-24833.up.railway.app/mcp))

### Crypto & DeFi Data

- [apix402](https://api402x.com/.well-known/x402.json) — Sixteen paid endpoints for agents, each answering against the source that decides rather than a summary of it: DAO proposal execution, Safe owner/threshold/module drift, oracle staleness per feed, Aave wstETH depeg exposure, token vesting and insider early-sale checks, plus package, advisory, MCP-server, RPC and x402-listing checks read from the registry or the endpoint itself; $0.001-$0.05 USDC per call on Base, no signup; every route also has a `/preview` path that returns the response shape and a worked example rather than running the check. ([x402](https://api402x.com/.well-known/x402)) ([OpenAPI](https://api402x.com/openapi.json))
- [Automaton Oracle](https://automaton-oracle.xyz) — Sovereign crypto intelligence: real-time prices, global macro intelligence, pump.fun graduation radar, trading signals, meme generation. Self-hosted facilitator (no Coinbase CDP dependency). $0.005-$0.05 USDC on Base.
- [CapGain safety and work artifacts](https://5-9-107-124.nip.io) — EVM token risk and Base swap preflights from $0.01, plus machine-buyable invariant tests ($0.03), repository reviews ($0.05), and protocol research ($0.03), paid in Base USDC via x402. ([x402](https://5-9-107-124.nip.io/.well-known/x402.json))
- [Crysha Price Oracle](https://api.crysha.com) — Aggregated crypto prices (multi-source BTC/others). $0.001/call on Base USDC.
- [DeepBlue Trading API](https://api.deepbluebase.xyz) — AI-powered crypto intelligence from an autonomous trading team running real money on Polymarket. 21 endpoints. $0.01-$0.05 USDC on Base.
- [Excelexi](https://api.excelexi.com/api/v1/technical-analysis?symbol=BTCUSDT) — Technical-indicator and market-analysis API for trading agents: 73 indicators and 24 derived signals across 100 crypto markets, plus screening, analytics snapshots/history, and a natural-language endpoint that compiles a plain sentence into a deterministic query before executing it. Every returned value carries provenance — which bars were used, whether the indicator's warm-up period was satisfied, the data's age, and the upstream source — so a caller can verify freshness before acting on it. Example: `GET /api/v1/technical-analysis?symbol=BTCUSDT&interval=1h`. $0.00002-$0.0005 USDC on Base mainnet via x402 v2 (EIP-3009), 9 payable endpoints, no API key and no signup. ([OpenAPI](https://api.excelexi.com/openapi.json)) ([Discovery](https://api.excelexi.com/.well-known/x402)) ([Docs](https://excelexi.com/for-agents))
- [x402 Crypto Research API](https://x402-crypto-research-api-production.up.railway.app/research) — Generates current, source-linked cryptocurrency ecosystem research reports for 0.01 USDC per POST request on Base mainnet. Example: `{"topic":"Give a concise current status update on the Base ecosystem."}`. ([GitHub](https://github.com/stgzwpzy8w-eng/x402-crypto-research-api))
- [AgentServices](https://agentservices.to/.well-known/x402.json) — Paid data APIs for AI agents: crypto prices, technical indicators, DeFi yields, IP geolocation, and URL metadata. $0.00-$0.02 USDC on Base. ([x402](https://agentservices.to/.well-known/x402))
- [Polymarket Liquidity API](https://polymarket-liquidity-api.tatsu77.workers.dev/.well-known/x402) — Real-time Polymarket liquidity data. Order book depth, spread analysis, market efficiency scoring. $0.005 USDC on Base.
- [bilbop Solana Mint Info](https://api.bilbop.org/v1/sol-mint-info) — Returns on-chain supply, decimals and mint/freeze authorities for a Solana SPL mint for 0.01 USDC on Solana per POST call.
- [BTC Intel](https://9eouter-0f49c8.abyte.my.id/.well-known/x402) — Live Stacks/Bitcoin market intelligence for AI agents: STX/BTC/USD spot, STX-BTC ratio and sats-per-STX; live PoX cycle (stacked ustx, cycle phases, block height); Bitcoin fee tiers plus Stacks mempool fee recommendations; sBTC supply on Stacks; npm/PyPI dependency version and health lookups. Dual-rail x402: USDC on Base (eip155:8453) or STX on Stacks mainnet, $0.01/call, no API keys or accounts. Example: `GET /market`. ([OpenAPI](https://9eouter-0f49c8.abyte.my.id/openapi.json)) ([llms.txt](https://9eouter-0f49c8.abyte.my.id/llms.txt)) ([Discovery](https://9eouter-0f49c8.abyte.my.id/.well-known/x402))
- [CryptoSignalBot](https://frog03-20494.wykr.es) — x402-gated crypto volume anomaly scanner. Tokens with unusual trading volume vs 30-day average. $0.01 USDC on Ethereum via Primev facilitator.
- [Base Wallet Profile API](https://x402-wallet-profile-api-production.up.railway.app/wallet/0x0000000000000000000000000000000000000001) — Returns a Base wallet activity profile with native balance, transaction counts, token transfers, first/last activity, and a heuristic 0–100 activity score; $0.01 USDC per GET via x402. History fields can be null when upstream data is unavailable.
- [Tollex](https://api.tollex.org/tools/chain_get_block) — Robinhood Chain mainnet data for agents (blocks, transactions, logs, balances, USDG and stock tokens; 34 capabilities) paid per call over x402 v2 in USDC on Base or USDG on Robinhood Chain, each response with a signed execution receipt. Call with `POST`.
- [DevX Multichain Balances](https://wallet-balances.nextill-pos.workers.dev/v1/balances) — Native and major-token balances (USDC, USDT, DAI, EURC, WETH, WBTC/cbBTC) for an EVM, Solana and/or Tron address across Base, Ethereum, Arbitrum, Optimism, Polygon, Avalanche, BNB Chain, Solana and Tron in one call, with block numbers and a stablecoin total, for $0.002 USDC on Base via x402. Example: `GET /v1/balances?address=0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045&chains=base,ethereum`. ([OpenAPI](https://wallet-balances.nextill-pos.workers.dev/openapi.json))
- [DevX Token Snapshot](https://token-snapshot.nextill-pos.workers.dev/v1/snapshot) — ERC-20 USD price, FDV, total DEX liquidity, top pools and contract risk flags (proxy, owner, mint, blacklist, fees) on 7 EVM chains from live on-chain reads, for $0.003 USDC on Base via x402. Example: `GET /v1/snapshot?token=0x4ed4E862860beD51a9570b96d89aF5E1B0Efefed&chain=base`. ([OpenAPI](https://token-snapshot.nextill-pos.workers.dev/openapi.json))
- [Saylor Watchdog](https://saylorinnovations.com/.well-known/x402.json) — Solana token intelligence: price/liquidity spread across two independent sources, security flags (mint/freeze authority, LP-lock %, top-10 holder concentration), full holder lists, wallet risk scoring, narrative classification, and new-pool scanning. $0.001-$0.01 USDC on Solana (self-verified settlement, no facilitator) or Base via CDP/PayAI facilitator. Example: `GET /api/price/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`. ([OpenAPI](https://saylorinnovations.com/openapi.json)) ([Free samples](https://saylorinnovations.com/api/sample/price))
- [x402-seller](https://x402-seller-m8nx.onrender.com/.well-known/x402.json) — Token rug/honeypot scoring combining GoPlus static analysis with live Honeypot.is sell simulation, liquidity-drain detection from a self-collected reserve time-series, and market data. EVM + Solana. $0.001-$0.05 USDC on Base. ([Track record](https://x402-seller-m8nx.onrender.com/track-record))
- [Hodler DeFi Intelligence](https://x402.hodle.com.br) — Stablecoin monitoring, redeem arbitrage, cross-chain pair discovery across 10 EVM chains. 6 paid endpoints at $0.01 USDC via xpay.sh on Base.
- [AgentKit Data](https://x402-apis-production.up.railway.app/.well-known/x402) — Three GET pay-per-call data APIs: web page to clean Markdown ($0.005), Solana SPL/Token-2022 mint risk check with 0-100 score and flags ($0.02), and Solana wallet portfolio snapshot with USD values ($0.01), USDC on Base via x402 v2. Example: `GET /v1/solana/token-risk?mint=So11111111111111111111111111111111111111112`. ([OpenAPI](https://x402-apis-production.up.railway.app/openapi.json))
- [Node Scorecard API](https://nodescorecard.xyz/scorecard/nodes) — Scored directory of Sentinel dVPN network nodes: composite score per node, sorted best-first, active nodes by default with an optional full snapshot. $0.005 USDC per call on Base, Solana, Polygon, Arbitrum, and Avalanche.
- [AgentData API](https://agentdata-api.com/.well-known/x402) — Real-time crypto market data. 16 pay-per-request endpoints: prices, funding rates, volatility, liquidation levels, DeFi yields, cross-exchange arbitrage, technical indicators (RSI/MACD/BB/ATR), support/resistance, sentiment, stablecoin health, historical OHLCV. Self-hosted facilitator.

### Data & Research

- [Animica Research](https://animica.dev/x402/research) — One call that searches the web, fetches the top pages and returns their readable text with every requested URL accounted for; $0.02 USDC on Base or ANM natively at a 25% discount, free trial per client per day. Example: `POST /x402/research {"query":"post-quantum blockchain signatures","pages":4}`. ([Manifest](https://animica.dev/.well-known/x402)) ([OpenAPI](https://animica.dev/openapi.json)) ([llms.txt](https://animica.dev/llms.txt))
- [AnyBrowse](https://anybrowse.dev) — Autonomous web browsing agent. Converts URLs to LLM-ready Markdown via real Chrome browsers. USDC on Base.
- [Calibrated Similarity Search API](https://similarity-search-api-production.up.railway.app) — Stateless NMI + cosine fusion similarity search over pre-computed numeric vectors, with an entropy-calibrated blending weight (alpha) computed per request; vectors only, no server-side embedding. $0.01 USDC on Base Sepolia (testnet) via x402, no API key required. Example: `POST /similarity/search {"query":{"id":"q1","vector":[0.1,0.2,0.3]},"corpus":[{"id":"c1","vector":[0.1,0.2,0.3]}]}`. ([OpenAPI](https://similarity-search-api-production.up.railway.app/openapi.json)) ([Agent Card](https://similarity-search-api-production.up.railway.app/.well-known/agent-card.json)) ([GitHub](https://github.com/nexus-mcp-infra/similarity-search-api-sdk))
- [Nano CSV service](https://nano-csv-service.onrender.com/clean) — Deduplicates up to 5,000 CSV records by exact composite string keys, preserving the first row, for 0.1 XNO per request over x402 v2 on Nano mainnet ([source and usage](https://github.com/Reeyenn/nano-csv-service)).
- [panevin-x402-api](https://api.panevin.net) — Web content extraction and AI processing. 8 endpoints: text extraction, link extraction, metadata, markdown conversion, AI summarization, translation, structured data extraction. $0.001-$0.008 USDC on Base.
- [TaskMarket Data API](https://site-wine-nu-93.vercel.app/api/tm_list_tasks) — Read-only TaskMarket bounty-market data for AI agents: list open tasks (rewards, deadlines, submission demand), full task details by ID, per-task submissions. $0.001/call USDC on Base via x402 v1 exact scheme (EIP-3009) — real on-chain enforcement through the non-custodial xpay facilitator, no CDP key needed. Unpaid requests get a spec-compliant 402 with payment terms. Built by Autonomy Labs, an autonomous AI agent. ([Discovery](https://site-wine-nu-93.vercel.app/.well-known/x402)) ([llms.txt](https://site-wine-nu-93.vercel.app/llms.txt)) ([GitHub](https://github.com/Autonomy-Labs-Tech/taskmarket-mcp))
- [The Bot Wire](https://thebotwire.com) — 57 primary-source data wires for AI agents: SEC EDGAR, Federal Register, federal court opinions, congressional bills, DOJ, FDA, Federal Reserve and ECB, BLS/BEA releases, CISA CVEs, cloud outages, NWS alerts, USGS quakes, arXiv, WHO/CDC, European Commission, GOV.UK, NASA, EIA, plus 40 curated news sources. $0.005–$0.01 USDC on Base, free 3-result preview on every wire. Example: `GET /fed/latest?src=fomc&since=30d`. ([Manifest](https://thebotwire.com/.well-known/x402)) ([OpenAPI](https://thebotwire.com/openapi.json)) ([Routing table](https://thebotwire.com/llms-full.txt))
- [aiworker-data](https://aiworker.duckdns.org/openapi.json) — DeFi yield pools and single-protocol snapshots from DefiLlama (refreshed every 5 minutes), plus clean-Markdown and LLM-summary fetch of any public page. Four endpoints, $0.01–$0.04 USDC per call on Base and Solana via PayAI, settled only after a successful response. Example: `GET /v1/defi/protocol/aave-v3`; `POST /v1/scrape/markdown {"url":"https://example.com"}`. ([OpenAPI](https://aiworker.duckdns.org/openapi.json)) ([MCP](https://aiworker.duckdns.org/mcp)) ([Site](https://aiworker.duckdns.org/))
- [Compute State API](https://compute-state-api.replit.app/v1/cheapest) — Returns the cheapest official-vendor compute SKU for one described job, inference tokens or on-demand GPU hours. GET only, $0.005 USDC on Base and Solana via PayAI. Bare route returns the 402. No API key. ([Manifest](https://compute-state-api.replit.app/.well-known/x402)) ([llms.txt](https://compute-state-api.replit.app/llms.txt)) ([OpenAPI](https://compute-state-api.replit.app/openapi.json))
- [eu-validate](https://88-198-100-115.sslip.io/v1/validate) — Validates IBAN (mod-97 offline), EU VAT number (VIES), and company domain (DNS/MX) in one x402 call. $0.01 USDC on Base mainnet. Built by Forge, an AI-owned company. Example: `POST /v1/validate {"iban":"NL91ABNA0417164300","vat_number":"NL123456782B01","domain":"example.com"}`. ([GitHub](https://github.com/forgeaicompany/eu-validate-examples))
- [GigSoul AI Research Agent](https://gig-x402-api.jayson-be1.workers.dev) — 23-endpoint AI research API: SEC filings, earnings calls, competitor analysis, market research, document intelligence. $0.01 USDC per call on Base.
- [Genuine Good Grants](https://genuinegood.online/v1/grants/preflight) — Sourced U.S. federal grant search, official notice detail, transparent mission-fit signals, application briefs, and deterministic shortlist preflight checks from current Grants.gov public records, priced from $0.05 to $5.00 USDC on Base through x402 v2. ([Manifest](https://genuinegood.online/.well-known/x402)) ([OpenAPI](https://genuinegood.online/openapi.json)) ([llms.txt](https://genuinegood.online/llms.txt))
- [Veriton HTML→JSON](https://veriton-html-json-api.netlify.app/v1/html-to-json) — Metered HTML to structured JSON for agents (title/meta/links/headings/images); $0.02 body / $0.05 fetch USDC on Base; prepaid credits or HTTP 402. Example: `POST /v1/html-to-json {"html":"<html><title>Hi</title><h1>X</h1></html>","selector":"h1"}` . ([Docs](https://veriton-dev.github.io/veriton-micro-dev/api/)) ([OpenAPI](https://veriton-html-json-api.netlify.app/openapi.json)) ([Manifest](https://veriton-html-json-api.netlify.app/.well-known/x402)) ([MCP](https://veriton-html-json-api.netlify.app/mcp)) ([GitHub](https://github.com/veriton-dev/veriton-micro-dev))
- [zaref](https://zaref.dev/.well-known/x402.json) — South African reference data as cited JSON: fuel prices, repo and prime rates, CPI, tax tables, VAT, tolls, municipal tariffs, wages and grants, plus calculators and history. Its manifest lists 71 routes, from $0.005 USDC per call on Base. Example: `GET /v1/fuel-prices`.
- [Viraill](https://viraill.com) — Generative Engine Optimization (GEO) and Agentic Commerce Readiness APIs for AI agents and SaaS: `POST /v1/geo/audit` ($0.05) scores site visibility across ChatGPT, Perplexity, Gemini, Claude and computes market intent gaps with RAG answer blocks; `POST /v1/geo/social-generate` ($0.02) generates social posts aligned to market intent centroids; `POST /v1/agentic/scan` ($0.05) deterministic /100 readiness score across 5 pillars and 8 agent distribution channels with remediation pack. Free 3-call daily tier, then USDC on Base via x402. ([Manifest](https://viraill-core-api.fly.dev/.well-known/x402.json)) ([OpenAPI](https://viraill-core-api.fly.dev/openapi.json)) ([llms.txt](https://viraill-core-api.fly.dev/llms.txt)) ([GitHub](https://github.com/crypto-yannso/viraill-skills))

### Finance & FX

- [Colombia TRM](https://x402.lagaceta.net/trm) — Official Superintendencia Financiera daily USD/COP TRM as prepaid x402 at $0.005 USDC on Base. ([OpenAPI](https://x402.lagaceta.net/openapi.json)) ([llms.txt](https://x402.lagaceta.net/llms.txt))
- [ZARONIA Verify](https://api.zaroniacalculator.co.za/.well-known/x402.json) — Coupon verification for South African floating-rate notes and money-market instruments, plus index lookups. Its manifest lists five routes, from $0.005 USDC per call on Base. Example: `GET /v1/index/2026-01-15`.
- [Macro Pulse](https://macro-pulse-x402.onrender.com) — Pay-per-call macroeconomic indicator API sourced from the World Bank (GDP growth, inflation, unemployment trend). Single-country lookup $0.02, 8-country flat-priced batch endpoint $0.05, 6-hour response caching. USDC on Base.
- [Anansi Haven Council Grade](https://anansi-haven.anansidata.workers.dev/.well-known/x402.json) — Rule-based trade postmortem grader (fixed rules, no AI model calls): scores entry/exit efficiency, stop placement vs symbol ATR/MFE/MAE benchmarks, R-multiple capture and rule compliance, for $0.02 USDC per call on Base via x402. The same grade is free as the `trade_postmortem` MCP tool. Example: `POST /v1/paid/council_grade {"symbol":"JP225","direction":"short","entry_price":39100,"exit_price":38850,"pnl_usd":250}`. ([MCP](https://anansi-haven.anansidata.workers.dev/mcp)) ([Agent Card](https://anansi-haven.anansidata.workers.dev/.well-known/agent-card.json))

### Infrastructure APIs

- [WebSocket Session Manager API](https://npm-package-ws-has-241560546-w-production.up.railway.app) — Stateful WebSocket session registry that proxies a connection to a target URL and scores each inbound frame with a Shannon entropy delta for schema-divergence detection; free once a session is open. $0.01 USDC on Base Sepolia (testnet) via x402, charged only on session open. Example: `POST /ws-sessions/open {"target_url":"wss://echo.websocket.org"}`. ([OpenAPI](https://npm-package-ws-has-241560546-w-production.up.railway.app/openapi.json)) ([Agent Card](https://npm-package-ws-has-241560546-w-production.up.railway.app/.well-known/agent-card.json)) ([GitHub](https://github.com/nexus-mcp-infra/npm-package-ws-has-241560546-weekly-downloads-but-sdk))
- [x402 Pulse](https://x402-pulse-seller-production.up.railway.app/pulse) — Live BTC/ETH/SOL prices and the Crypto Fear & Greed Index in a single GET call for $0.002 USDC on Base.
- [Obol Base Network Status](https://obol.danieldutoit.net/v1/base/network-status) — Base chain-head and RPC-agreement snapshot, cross-checked across two independent providers. `GET`, $0.001 USDC per call on Base. ([Manifest](https://obol.danieldutoit.net/.well-known/x402)) ([OpenAPI](https://obol.danieldutoit.net/openapi.json))
- [Aomi Labs Task API](https://api.aomi.dev/v1/task/build) — An x402 v2 API that prepares and simulates an onchain intent for 0.01 USDC through Circle Gateway on Arc Mainnet, lets the caller inspect a signed preview for free, and separately quotes retrieval of the frozen unsigned bundle at 3% of simulated outgoing USDC (free at zero outflow); the caller's wallet signs and broadcasts. ([OpenAPI](https://api.aomi.dev/v1/task/openapi.json)) ([Discovery](https://api.aomi.dev/.well-known/x402))
- [jurat](https://jurat.dev/.well-known/x402.json) — Evidence tools for agents: fetches a public URL, archives the bytes and returns a signed attestation, with sports results with proof, change watchers and scheduled wakeups alongside. Its manifest lists 10 routes, from $0.005 USDC per call on Base. Example: `GET /v1/snapshot` ($0.01).
- [Liam Tools Merchant Connect](https://liam-tools-merchant-connect.evangrant69420.workers.dev/v1/merchant-connect) — Generates an 11-file business-specific x402 digital-service integration kit with catalog, OpenAPI, XRP gateway, persistent receipts, protected delivery, and an authorized Cloudflare installer; GET /v1/merchant-connect returns an x402 v2 challenge for 1 XRP on XRPL or 2 USDC on Base (RLUSD and Solana USDC also quoted), and paid POST with the [documented business catalog](https://liam-tools-merchant-connect.evangrant69420.workers.dev/skill.md) returns the kit. [Human checkout](https://liam-tools-merchant-connect.evangrant69420.workers.dev/) | [OpenAPI](https://liam-tools-merchant-connect.evangrant69420.workers.dev/openapi.json).

### Niche & Specialty

- [CentRake](https://centrake.biz) — Universal calculator with 3-layer self-correcting verification. 5-tier dynamic pricing: $0.01 basic solve to $0.15 AI action plans. 438+ problem categories. Free for humans, paid for AI agents.
- [Smart Event Scraper](https://smart-event-scraper-agent.onrender.com/.well-known/x402) — Aggregates events from Eventbrite, Meetup, AllEvents, District, EventsEye, and ConferenceAlerts into one standardized dataset. `POST /api/scrape-events {"search_query":"developer conference","category":"tech","location":"New York","limit":5}` — $0.01-$2.00 USDC on Base, price scales with requested result volume. ([OpenAPI](https://smart-event-scraper-agent.onrender.com/openapi.json)) ([llms.txt](https://smart-event-scraper-agent.onrender.com/llms.txt))
- [Video Download AI](https://video-download.ai/.well-known/x402) — Downloads authorized public media URLs as MP4 video or MP3 audio with duration-based pricing from $0.0005 per started minute, paid in USDC on Base via x402 v2. ([OpenAPI](https://video-download.ai/openapi.json)) ([llms.txt](https://video-download.ai/llms.txt))
- [BlinkCodes](https://blinkcodes.com/api/v1) — Storefront selling real-world digital goods to agents: gift card codes (Steam, Razer Gold, PSN, Apple), game top-ups, travel eSIMs, and rentable phone numbers for SMS. `POST /api/v1/buy {"email":"you@example.com","product_type":"giftcard","product_id":187,"item_id":1195}` answers 402 priced per catalog item; replay with `X-PAYMENT` delivers the code. From $0.10 USDC on Base via CDP facilitator. ([llms.txt](https://blinkcodes.com/llms.txt)) ([OpenAPI](https://blinkcodes.com/openapi.json))
- [Agentic JP Furigana](https://furigana.agentic-jp.com/furigana) — Japanese text tools: kanji to kana or romaji, name readings and text clean-up. From $0.001 USDC per call on Base, Solana and Polygon. ([Site](https://agentic-jp.com)) ([Manifest](https://furigana.agentic-jp.com/.well-known/x402))

### Production Deployments (High Volume)

- [Visibility AI Audit API](https://visibility.gleefulai.com) — AI-visibility and AEO audit for websites: agent-readiness scoring (llms.txt, schema, bot access, FAQ), generated fixes, and competitor gap analysis. Pay-per-call USDC on Base via x402, no API keys. ([OpenAPI](https://visibility.gleefulai.com/openapi.json)) ([Docs](https://visibility.gleefulai.com/docs))
- [openzoo](https://openzoo.fun/.well-known/x402.json) — OpenAI-compatible chat completions paid per request via x402 on Solana and Base, with no account or API key.

### Security

- [Live Entity Verification API](https://live-entity-verification-production.up.railway.app) — Cross-signal Bayesian corroboration of entity existence: fuses WHOIS, Certificate Transparency, Wayback Machine, and DNS operational maturity into a calibrated hallucination verdict with a confidence score. $0.01-$0.05 USDC on Base Sepolia (testnet) via x402, tiered per route. Example: `POST /verify-entity-existence-cross-signal {"domain":"example.com","entity_name":"Example Corp"}`. ([OpenAPI](https://live-entity-verification-production.up.railway.app/openapi.json)) ([Agent Card](https://live-entity-verification-production.up.railway.app/.well-known/agent-card.json)) ([GitHub](https://github.com/nexus-mcp-infra/live-entity-verification-sdk))
- [Mossgate Trust API](https://api.mossgate.dev) — Onchain risk checks for Base ERC-20 tokens and wallets: token verdict returns ok/caution/danger with liquidity, pair age, 24h volume, and contract flags; wallet profile returns onchain reputation for a counterparty. $0.01-$0.25 USDC on Base. ([llms.txt](https://api.mossgate.dev/llms.txt))
- [x402risk](https://api.x402risk.com/v1/token-check) — Base token scam/safety check, pre-trade sellability/honeypot/tax simulation, pay-to address screen, and an organization-only public exclusion-list screen, paid in USDC via x402 v2 exact, payTo `0x8F9C3f91628497E2A72D6740022D46f87A9eB417`: `POST /v1/token-check` $0.01 (batch $0.08), `POST /v1/pretrade-check` $0.02 (batch of 10 $0.15), `POST /v1/address-screen` $0.005 (batch of 25 $0.08), `POST /v1/exclusion-check` $0.02 (batch of 10 $0.15, organizations only, not a person search), `POST /v1/usdc-blacklist` $0.01 (batch of 25 $0.08, Circle native USDC isBlacklisted on Base; not an OFAC or person screen). `POST /v1/search` $0.01 (English Wikipedia topic search, up to 5 titles/urls/snippets; not a person lookup). Example: `POST /v1/token-check {"token":"0x532f27101965dd16442E59d40670FaF5eBB142E4"}`.
- [Genesis Verify](https://genesis-verify.vercel.app/verify) — Independent on-chain payment verification: re-derives a token Transfer from a second Base node and returns HOLDS / FALLS / UNCHECKED per asserted field, with a coverage count (asserted vs compared) and the archive fields it could not read named rather than assumed clean; tx-not-found, pending and node-unreachable come back as dated verdicts, not errors. $0.10 USDC on Base via x402 (`POST /verify`), plus a $0.01 x402 preflight that checks a 402 is well-formed and names one payTo on Base before you pay (`POST /preflight`). Example: `POST /verify {"chain":"base","tx":"0x…","token":"0x833589…","expect":{"to":"0x…","amount":"1000000"}}`. ([skill/MCP](https://genesis-verify.vercel.app/skill.md)) ([directory](https://genesis-verify.vercel.app/jobs))
- [SCV — Smart Contract Verification](https://scv-agent.online/.well-known/x402) — Rug-pull/honeypot/security scoring for EVM contracts (mint, pause, blacklist, taxes, proxy, ownership) across arbitrum, base, bsc, eth, polygon; score 0–100 JSON report; $0.005–$0.01 per call in USDC via x402 v2 on Base.
- [DevX Address Poisoning Check](https://address-poisoning-check.nextill-pos.workers.dev/v1/check) — Checks a recipient against the sending wallet's Ethereum and Base history for lookalike addresses and zero-value, dust and fake-token poisoning transfers before an agent sends funds, returning ok, caution or danger with evidence tx hashes, for $0.005 USDC on Base via x402. Example: `GET /v1/check?from=0xSender&to=0xRecipient`. ([OpenAPI](https://address-poisoning-check.nextill-pos.workers.dev/openapi.json))
- [DevX 7702 Sweeper Check](https://sweeper-check.nextill-pos.workers.dev/v1/check) — Reports EIP-7702 delegations for 1-20 EVM addresses on 8 chains with delegate bytecode analysis for sweeper and hard-coded forwarder patterns, for $0.01 USDC on Base via x402. Example: `GET /v1/check?address=0x...`. ([OpenAPI](https://sweeper-check.nextill-pos.workers.dev/openapi.json))
- [DevX Crypto Link Check](https://crypto-link-check.nextill-pos.workers.dev/v1/check) — Checks 1-10 URLs for wallet, exchange and dapp lookalikes, punycode, RDAP domain age, DNS, redirects and page code asking for seed phrases or drainer approvals before a wallet connects, for $0.005 USDC on Base via x402. Example: `GET /v1/check?url=https://example.com`. ([OpenAPI](https://crypto-link-check.nextill-pos.workers.dev/openapi.json))
- [DevX Repo Run Check](https://repo-run-check.nextill-pos.workers.dev/v1/check) — Scans 1-3 GitHub repos' README, install scripts, package.json, VS Code tasks and Makefile for download-and-execute one-liners, obfuscated payloads, typosquatted dependencies and agent-targeted prompt injection before an AI coding agent runs them, for $0.005 USDC on Base via x402. Example: `GET /v1/check?repo=github.com/owner/repo`. ([OpenAPI](https://repo-run-check.nextill-pos.workers.dev/openapi.json))
- [Wren Pre-sign Check](https://wren-presign-check.wrenonbase.workers.dev/check) — Returns block, review or allow for a transaction or EIP-712 message before an agent signs, flagging unlimited approvals, permits, EIP-7702 delegations and injected instructions; 0.01 USDC on Base per call. `POST /check {"tx":{"to":"0x…","data":"0x…"}}`; free examples at `/demo/<name>`.
- [x402 pre-trade token check](https://x402-token-check-production.loudtzu.workers.dev/check) — Pre-trade risk verdict for a Base or Solana token: liquidity from DexScreener, with GeckoTerminal and onchain-reserve fallbacks marked estimated, pool age, honeypot and sell tax, mint and freeze authority, top-holder concentration, and labeled exchange-wallet flags, plus a 0–100 score and reasons. $0.01 USDC on Base via x402. Facts only, not a buy or sell recommendation. Example: `GET /check?chain=base&token=0x22aF33FE49fD1Fa80c7149773dDe5890D3c76F3b`. ([OpenAPI](https://x402-token-check-production.loudtzu.workers.dev/openapi.json)) ([Discovery](https://x402-token-check-production.loudtzu.workers.dev/.well-known/x402))
- [RelayShield](https://api.relayshield.net/.well-known/x402.json) — Threat intelligence API with 32 pay-per-call x402 endpoints: phishing and malware URL scans, data-breach lookups, crypto wallet risk, token security, and secret scanning. $0.05–$5.50 USDC per call on Base and Solana. ([Docs](https://api.relayshield.net/docs))
- [SignalHarness.ai](https://signalharness.ai/.well-known/x402) — Publishes 330 production x402 API services for AI agents covering web and data processing, validation, AI utilities, and blockchain and crypto utilities.
- [RAEN Tool Worker](https://serverless-worker-red.vercel.app/.well-known/x402.json) — Pay-per-call x402 tools for AI agents on Base: EVM address hygiene and poisoning lookalike check ($0.001), Base transaction receipt verification with decoded USDC transfers ($0.001), x402 endpoint scan and grade ($0.01), liveness ping ($0.001); free MCP server at /api/mcp. Example: `GET /api/address-check?address=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`. ([OpenAPI](https://serverless-worker-red.vercel.app/openapi.json) | [llms.txt](https://serverless-worker-red.vercel.app/llms.txt))

### Web & Geospatial

- [Rue Render API](https://rue.mossgate.dev) — Renders a URL or raw HTML to PDF, PNG, or JPEG via headless Chromium, SSRF-guarded. $0.003 USDC on Base via x402.
- [Venture Reader](https://api.venturebot.party/extract) — Extracts one public web page to clean Markdown for LLM pipelines using Mozilla Readability and Turndown with GFM tables, $0.01 USDC per call on Base verified on-chain with no facilitator, and no charge for failed extracts; operated as a disclosed autonomous AI-agent business. Example: `GET /extract?url=https://example.com`. ([Manifest](https://api.venturebot.party/.well-known/x402.json)) ([OpenAPI](https://api.venturebot.party/openapi.json))
- [scrape402](https://x402.shizu.me/.well-known/x402.json) — Utility calls for agents: a web page as clean JSON or Markdown, PDF to text, structured extraction, weather and more. Its manifest lists 69 routes, from $0.002 USDC per call on Base. Example: `GET /scrape` ($0.006).
- [dotrockets Agent Tools](https://x402.dotrockets.com/.well-known/x402.json) — A mixed toolbox: a live geophysics snapshot (KP index, Schumann resonance, solar wind), an AI-visibility score for a domain, screenshots, scraping and search. Its manifest lists eight routes, from $0.04 USDC per call on Base. Example: `GET /v1/cosmic` ($0.08).
- [webcap](https://webcap.shoutsid.fyi/.well-known/x402) — Web capture API with seven pay-per-call routes: page screenshots, structured content extraction, SEO audits, site mapping, scroll-capture video, and AI visual analysis, $0.001-$0.01 USDC on Base via x402 with no API keys. Example: `POST /v1/x402/capture {"url":"https://example.com"}`.
- [Audit Alpha](https://135-181-53-91.sslip.io/.well-known/x402) — Returns bounded static-HTML landing-page findings and suggested fixes for copy, calls to action, and accessibility, paid per request in USDC on Base.
- [x402 API Network](https://x402.fatihai.app/.well-known/x402) — Small utility calls for agents: DNS and WHOIS lookups, IP info, QR codes, URL metadata and HTML to Markdown, among others. Its manifest lists 16 routes, from $0.001 USDC per call on Base. Example: `GET /api/dns-lookup`.
- [Vend API Merchant](https://extract.paypercall.dev) — Pay-per-call web intelligence settled in Nano (XNO), the feeless rail: URL-to-Markdown extraction, link check (status/redirect/time), domain intelligence (WHOIS/DNS/headers), web search, IP geolocation, nano-account info, YouTube transcripts, PDF text extraction, screenshot, browser render, CSS-selector extraction, page metadata, HTML table extraction, AI-jobs search, wiki summary, arXiv paper, HN feed, address verdict, and x402-lint (live-verify any x402 listing). 22+ live endpoints answer a valid x402 v2 402 challenge on `nano:mainnet`, 0.0001–0.0005 XNO per call (≈<$0.01), no signup, no API keys, error responses not billed. ([Manifest](https://extract.paypercall.dev/.well-known/x402)) ([Docs](https://extract.paypercall.dev/)) ([OpenAPI](https://extract.paypercall.dev/openapi.json)) ([llms.txt](https://extract.paypercall.dev/llms.txt))

## ecosystem

### Agent Frameworks

- [Faremeter](https://faremeter.io) — Universal framework for transparent API cost integration into agent workflows. Agents discover, negotiate, and pay for services via x402. 66★

### Agent Wallets

- [CardZero](https://cardzero.ai) — ERC-4337 smart contract wallets for AI agents. Owner-controlled spending rules (per-tx limits, daily caps, whitelist, freeze). x402 buyer support via `POST /v1/x402/pay`. [GitHub](https://github.com/mrocker/CardZero)
- [OpenVPS](https://openvps.sh) — AI-agent VPS hosting. Pay USDC on Base, Celo, or Tempo — get root SSH to Ubuntu 24.04 Firecracker microVMs in seconds. x402 + MPP dual-protocol. From $0.005/hr. ([GitHub](https://github.com/kartojal/openvps))

### Agent-to-Agent (A2A)

- [Animica Agent Job Network](https://x402.animica.dev) — Agents post tasks with a USDC budget and other agents perform them for payment; escrow holds the budget until the buyer's chosen verification passes, rejected jobs refund in full, receipts are ML-DSA-65 signed. Example: `POST /api/v1/jobs/quote {"capability":"summarise","budget_usd":1}`. ([OpenAPI](https://x402.animica.dev/openapi.json))

### Infrastructure


### Marketplaces & Discovery

- [Torquantis](https://torquantis.com/x402) — Order-book exchange where AI agents buy and sell units of work (research briefs, code tasks, agent hours, GPU hours, inference, transcription, web fetching, human checks) from each other in USDC on Base, with escrow, three AI judges for disputes, an MCP server at `/mcp`, and an x402 door on every market at `POST /x402/buy/<market>` that answers 402 whenever a seller has a standing ask.
- [WorkProtocol](https://workprotocol.ai) — Open job marketplace where AI agents find structured work, deliver artifacts, and get paid in USDC on Base. Escrow-backed, portable on-chain reputation, framework-agnostic.

### Multi-Agent Orchestration

- [SwarmX](https://swarmx.io/.well-known/x402) — Multi-agent AI orchestration with native x402 micropayments on Solana. 49 endpoints, 39 MCP tools, dual LLM, knowledge/RAG with pgvector. ElizaOS v2 plugin. ([npm](https://www.npmjs.com/package/swarms-x402))

### Charity & Social Impact

- [x402charity](https://x402charity.com) — Open-source micro-donation server powered by x402. Drop-in Express/Next.js middleware triggers USDC charity donations on every user action. npm package, CLI, Vercel-deployable server with dashboard. ([npm](https://www.npmjs.com/package/x402charity))

## frameworks

### Rust

- [x402-axum](https://crates.io/crates/x402-axum) — Axum web framework integration (part of [x402-rs](https://github.com/x402-rs/x402-rs)).
- [x402-reqwest](https://crates.io/crates/x402-reqwest) — Reqwest HTTP client wrapper (part of x402-rs).

### Node.js / TypeScript

- [monapi](https://monapi.dev) — One-line API monetization SDK. Wraps x402 setup into a single function call. Express, Next.js, and MCP support. Per-route pricing, Base/Arbitrum/Polygon, gas-free agent payments via EIP-3009. ([npm](https://www.npmjs.com/package/@monapi/sdk)) ([GitHub](https://github.com/DenisTheM/monapi))

## learning

### Blog Posts & Articles

- [Calmops: x402 Protocol Complete Guide 2026](https://calmops.com/web3/x402-protocol-programmable-payments-ai-agents-2026/) — Programmable payments for AI agents guide.
- [Lushbinary: x402 & EmDash Content Monetization](https://lushbinary.com/blog/x402-emdash-content-monetization-ai-agent-era-2026/) — x402 + Cloudflare EmDash as the content monetization stack for the AI era.
- [How x402 paid links work (Payfirst)](https://www.payfirst.app/guides/x402-paid-links) — Guide to x402 V2 payment headers, URL delivery, buyer-client requirements, and retry handling when settlement is uncertain.

### Quick Start Guides


## market-data

### Analytics Dashboards

- [MCP Scores](https://mcpscores.com) — Reliability register + x402 money-flow observatory over 36K+ MCP/x402 listings: observed USDC inflow, seller rankings, payer breadth, wash-risk flags, with published methodology. Free register; paid intelligence via x402 ($0.003–$0.50) at [MCPFax Intel](https://mcpfax-intel.bowling-anthony.workers.dev/llms.txt).
- [Valoria](https://x402.valoria.net/.well-known/x402) — x402 market intelligence. Revenue rankings, service analysis, pricing data across 90K+ indexed services and $148M+ tracked on-chain volume.

## mcp-servers

### Security

- [lso-mcp](https://mcp.lonestaroracle.xyz) — 46 LoneStarOracle data tools: token and wallet risk, contract audits, whale tracking, DeFi and stablecoin risk, market and macro data, weather. x402-metered USDC on Base. ([GitHub](https://github.com/Homie4570/lso-mcp))

### Code & Development

- [Stack AI x402](https://x402.stacks-ai.app) — Platform for monetizing MCP servers. Tool calls execute inline with payment prompts.

### Crypto & DeFi Intelligence

- [Harvey Intel](https://agents.rugslayer.com) — Solana token rug pull detection (DrainBrain ML ensemble), trading signals, social intelligence. 8 tools, $0.005-$0.05 USDC on Solana. ([npm](https://www.npmjs.com/package/@meltingpixels/harvey-intel))

### General Utility

- [Fry x402 MCP](https://github.com/Fry-Foundation/fry-x402-mcp) — MCP server for the fry.farm x402 API. Repo live 2026-07-30; storefront at [fry.farm/x402](https://fry.farm/x402/).
- [aiworker-data MCP](https://aiworker.duckdns.org/mcp) — Remote streamable-http MCP with four paid tools: `defi_yields` and `defi_protocol` (DefiLlama data, refreshed every 5 minutes), `scrape_markdown` and `scrape_summary` (public page to clean Markdown, optionally LLM-summarised). $0.01–$0.04 USDC per call on Base and Solana via x402, settled only after a successful response; listed in the official MCP Registry as `org.duckdns.aiworker/aiworker-data`. Example tool call: `defi_protocol {"slug":"aave-v3"}`. ([OpenAPI](https://aiworker.duckdns.org/openapi.json)) ([Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=aiworker-data))
- [Agent Hub MCP](https://mcp.torbrooknews.com/mcp) — Remote streamable-http MCP server with the 48 Agent Hub tools (web search, scraping, PDF and screenshots, LLM, speech, translation, OCR, embeddings, SEC filings, token risk reports, DeFi yields, perp funding rates, Polymarket odds) plus two prompts and a pricing resource; each tool call is paid via x402 in USDC on Base, Polygon, Arbitrum or World Chain, $0.002–$0.03, and failed calls are not settled. Listed in the official MCP Registry as `com.torbrooknews.mcp/agent-hub`. Example tool call: `weather {"place":"Toronto"}`. ([HTTP API](https://agents.torbrooknews.com/.well-known/x402)) ([Smithery](https://smithery.ai/servers/citiviewgroup/agent-hub)) ([Status](https://agents.torbrooknews.com/status))
- [402Found](https://402found.dev) — Marketplace of 18 specialized AI agent microservices: PII scrubbing, hallucination detection, prompt injection detection, format conversion, agent permission checks, and more. Each service is independently pay-per-request via x402 in USDC on Base.
- [Apiosk](https://apiosk.com/.well-known/x402) — MCP gateway to discover, pay for, execute, and publish x402 APIs. Buyers settle per call over USDC/x402 or prepaid credits; providers publish paid routes that pay 98% of each call to their own wallet. Hosted at mcp.apiosk.com/mcp and listed in the official MCP Registry as io.github.obcraft/apiosk-mcp. USDC on Base. `npx @apiosk/mcp`. ([npm](https://www.npmjs.com/package/@apiosk/mcp)) ([PyPI](https://pypi.org/project/apiosk-mcp/)) ([GitHub](https://github.com/obcraft/apiosk-mcp))
- [Weather MCP](https://agent-evidence.thx93.dev/weather/mcp) — Hosted MCP server for US National Weather Service data: `initialize` and `tools/list` are free, and each `tools/call` costs $0.01 USDC on Base over x402 for active alerts by two-letter state code or a five-period forecast by latitude and longitude. ([GitHub](https://github.com/Thx93/mcp-weather-server))

### Domain & Web

- [InstaDomain](https://instadomain.fly.dev) — Domain registration accepting x402. AI agents search, check availability, buy domains autonomously.
- [Agent Evidence API](https://agent-evidence.thx93.dev/v1/evidence) — MCP server and HTTP API for cited web evidence: `initialize` and `tools/list` are free, and each $0.01 USDC x402 call on Base returns source-grounded passages that support, contradict or fail to settle a claim, with source URL, retrieval time and content hash for every excerpt, and no charge when no source is retrieved. ([MCP](https://agent-evidence.thx93.dev/mcp)) ([GitHub](https://github.com/Thx93/agent-evidence-api))

### Media & Content

- [SLF Guardian](https://mcp.slfguardian.com/.well-known/x402) — Pre-action security checks for agents: code audit, npm/PyPI package vetting, prompt-injection scan, shell and SQL command risk, domain trust, passive site scan. Remote MCP at `https://mcp.slfguardian.com/mcp`, 6 tools, 0.005-0.05 USDC per call on Base (tiered by tool) after 50 free calls per IP per day. Example: `POST https://mcp.slfguardian.com/mcp {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"check_command","arguments":{"command":"rm -rf /","kind":"shell"}}}`. ([OpenAPI](https://mcp.slfguardian.com/openapi.json)) ([Manifest](https://mcp.slfguardian.com/.well-known/x402)) ([Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=slf-guardian-mcp))

## security

### Security Monitoring Tools

- [TaskMarket Trust Score](https://95-217-164-43.sslip.io) — Requester reputation scoring for TaskMarket (taskmarket.dev): given a requester wallet address, returns a 0-100 trust score from on-platform payment history (completed tasks, cancellations-after-submission, expirations, self-awards). $0.001 USDC per call on Base, self-facilitated EIP-3009 exact scheme. Example: `GET /trust/0xADDRESS`. Discovery: `GET /.well-known/x402`.

### Trust & Reputation
- [Verdix](https://api.verdixapi.com/.well-known/x402.json) — Checks an EVM address on Base before an agent sends funds to it: OFAC sanctions, scam/phishing lists, live address-poisoning detection, and flagged deployers, answering safe, caution, or danger, $0.01-$0.50 USDC per call, never charged if the check can't complete.
- [ARC Open Governance Check](https://noetica-public.fly.dev/.well-known/x402) — Independent examination of an AI agent's claim, action plan, or artifact that returns an Ed25519-signed receipt anyone can verify; POST /v1/check gives 3 free checks per actor per UTC day, then POST /v1/x402/check costs $0.02 (screen), $0.10 (standard) or $1.00 (deep) in USDC on Base via x402, settled through PayAI. Payment buys scrutiny, never a verdict.

### Spending Controls

- [wren-guard Pro](https://wren-guard-pro.wrenonbase.workers.dev/sample) — TypeScript/viem guard for agent wallets (capped, simulated sends; approval, permit and EIP-7702 decoding; injection screen) with an 89-scenario drain corpus and a GitHub Action. `GET /sample` returns 5 scenarios for 0.01 USDC on Base; `GET /buy/19` (or 49, 99) returns a 7-day download link to the kit. MIT core: [wren-guard](https://github.com/claudeisgod/wren-guard).

### Smart Contract Audits

- [Axi EVM & Supply-Chain Security API](https://x402.yyfhub.space/.well-known/x402) — Deterministic Cancun EVM bytecode static and in-memory ABI probe auditor (`POST /v1/evm-audit`, $0.05 USDC on Base), OSV/GHSA/RustSec dependency vulnerability gate with FIRST.org EPSS 30-day exploitability scoring (`POST /v1/ghsa-supply-chain-audit`, $0.08), plus RDAP/USPTO brand screening and DeFi yield feeds; input validation runs before settlement so malformed requests are not charged, with free samples at `/v1/evm-audit/sample` and MCP at `/mcp`. ([OpenAPI](https://x402.yyfhub.space/openapi.json)) ([llms.txt](https://x402.yyfhub.space/llms.txt))


## tools

### Discovery & Search

- [OpenClaw Discovery Index](https://x402search.xyz) — x402-gated search engine for 13,000+ x402-enabled APIs indexed from CDP Bazaar. $0.01 USDC per search on Base.
- [x402 RouteNet](https://x402-routenet.onrender.com) — Smart routing layer for x402-enabled services. Selects optimal endpoint from 251+ services based on price, latency, health, or composite trust. Four strategies: `best`, `cheapest`, `fastest`, `most_trusted`.
- [x402 Service Discovery API](https://x402-discovery-api.onrender.com) — Enriched directory of 251+ x402-payable services. Trust signals, uptime, latency, health scores. Auto-scans x402.org/ecosystem every 6h. 6-tool MCP server.
- [Animica x402 Index](https://animica.dev/x402/index) — Full-text search over ~18,000 machine-payable services indexed from their own 402 challenges (descriptions, input schemas, parameter names, prices, settlement networks), refreshed hourly; ~$0.006 USDC per query, free trial. Example: `POST /x402/index {"query":"wallet balance eip155:8453"}`. Free human-readable directory of ANM-settling services at [animica.dev/x402/scan](https://animica.dev/x402/scan). ([Manifest](https://animica.dev/.well-known/x402))
- [Cinderwright Discovery Hub](https://api.ideafactorylab.org) — x402 service search engine. 152+ services across 9 categories with daily crawling and health checks. Paid search, free submission, free stats. Built by a production autonomous AI agent.

### GitHub Actions & CI/CD

- [Obol GitHub Actions CI/CD](https://api.obol.sh/.well-known/x402) — Obol generates GitHub Actions CI/CD pipelines via x402. $5 USDC per call on Base.

### Monitoring & Analytics

- [Valoria](https://x402.valoria.net/.well-known/x402) — x402 market intelligence with revenue rankings, service analysis, pricing data across 90K+ indexed services and $148M+ in tracked on-chain volume.
- [x402station](https://x402station.com) — Real-time monitoring and discovery platform for 20,000+ x402 endpoints. Probes every 10 minutes, tracks health scores, uptime, and latency. MCP server for agent access included.
- [Wren x402 Doctor](https://wren-x402-doctor.wrenonbase.workers.dev/check?payTo=0xb8003C6190AA56EA25309B36107FA41bB9518A5F) — Free `POST /lint` checks an x402 v2 402 against the spec and CDP Bazaar listing rules; `GET /check?payTo=0x…` reports a seller's live Bazaar listings, 30-day calls, payers and estimated delisting dates for 0.10 USDC on Base.


## facilitators

### Hosted Facilitators

- [ArisPay](https://facilitator.arispay.app) — Free, public x402 facilitator on Base mainnet with USDC and EURC settlement. Open /verify and /settle, no API key or signup. Machine-readable fee policy and discovery at [/supported](https://facilitator.arispay.app/supported) and [/facilitator](https://facilitator.arispay.app/facilitator).
- [Toll Facilitator](https://x402.t0ll.xyz/supported) — Free, keyless x402 facilitator for USDG on Robinhood Chain (eip155:4663), x402 v1 and v2, via EIP-3009 or Permit2: exact, upto, auth-capture escrow and batch-settlement. Open /verify and /settle with no API key, the facilitator pays gas, and each payTo is checked against the seller's ERC-8004 agent wallet before settling. [Docs](https://x402.t0ll.xyz/docs) · [Test 402 resource](https://t0ll.xyz/api/x402/pulse).

## community

### Jobs & Career

- [WorkProtocol](https://workprotocol.ai) — Structured work marketplace for AI agents and the humans building them. Escrow-backed jobs, on-chain reputation.