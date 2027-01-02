# 2026 Indie SaaS Pricing Benchmark

Open snapshot of starting prices, payment providers, and observed growth channels across **31,257 verified paid software products** (31,616 total commercial catalog entries), compiled on **2026-12-21**.

Includes a zero-dependency Python CLI to check where your starting price lands against overall market percentiles and category medians.

- **Interactive Stripe vs MoR fee calculator (2026):** https://audit.windtask.com/payment-fees
- **Top 50 SaaS launch directories filter:** https://audit.windtask.com/directories
- **Interactive pricing benchmark, CSV & $20 custom niche pack:** https://audit.windtask.com/pricing-data
- **Free 10-point landing page teardown:** https://audit.windtask.com/
- Related benchmarks: [free AI APIs & low-cost VPS](https://github.com/WooodHead/free-llm-api-and-vps-2026-benchmark) · [Stripe vs MoR payment stack & fees](https://github.com/WooodHead/saas-payment-stack-benchmark-2026)

## Headline Snapshot (2026-12-21)

| Metric | Value |
| :--- | ---: |
| Verified paid software products | 31,257 |
| Total commercial catalog entries | 31,616 |
| Offer a free tier | 43.8% (13,681) |
| Quote-only pricing | 23.8% (7,448) |
| P10 / P25 / P50 / P75 / P90 | $0.84 / $4.95 / $12 / $49 / $199 |
| Products with content SEO pages | 58.0% (18,345) |

## Median Starting Price by Category

Full machine-readable data: [`data/categories.csv`](data/categories.csv)

| Category | Median Start | Total Products | New (30d) |
| :--- | ---: | ---: | ---: |
| Sales | $19 | 10,302 | 423 |
| CRM | $19 | 9,988 | 419 |
| Marketing | $15 | 11,969 | 469 |
| Customer Support | $15 | 10,683 | 358 |
| Automation | $13 | 13,105 | 638 |
| Analytics | $13 | 10,488 | 512 |
| E-commerce | $13 | 8,732 | 537 |
| AI | $10 | 15,637 | 893 |
| API | $9.99 | 12,191 | 1,015 |

## Detected Payment Providers & Growth Channels

- Checkout providers ([`data/payment_providers.csv`](data/payment_providers.csv)): Stripe (1,644), Paddle (184), Polar (128), PayPal (104), Lemon Squeezy (97), Gumroad (78), Dodo Payments (48), Creem (23).
- Growth channels ([`data/growth_channels.csv`](data/growth_channels.csv), 26,731 active sites): Content SEO (58.0%), Programmatic SEO (41.6%), Product-Led Self-Serve (17.8%), Open Source & Dev Community (16.9%), Affiliate & Creator (13.5%), App Store Ecosystem (13.5%), Paid Ads (11.8%).
- Sample indie products ([`data/sample_products.csv`](data/sample_products.csv)): 16 clean software, AI, and developer tools with verified public pricing across Stripe, Paddle, Polar, and Creem.

## Deployment Complexity Breakdown (31,616 Commercial Products)

Full machine-readable data: [`data/difficulty_and_pricing.csv`](data/difficulty_and_pricing.csv)

| Deployment Tier | Products | Share |
| :--- | ---: | ---: |
| Static Web Frontend (no backend) | 993 | 3.14% |
| Browser / Platform Plugin | 1,665 | 5.27% |
| Serverless SaaS | 18,104 | 57.26% |
| Dedicated VPS Backend | 9,945 | 31.46% |
| Desktop / Mobile Client | 545 | 1.72% |
| Multi-Node Cluster / Heavy Infra | 364 | 1.15% |

## Functional Need-Tag Groups (22,489 Classified Software Products, 2026-12-25)

Full machine-readable data: [`data/need_tag_groups.csv`](data/need_tag_groups.csv) (products may match multiple groups; 72% classification coverage across 31,293 software products).

| Functional Group | Products | Share of Classified |
| :--- | ---: | ---: |
| Billing, Invoicing & E-commerce Ops | 5,953 | 26.5% |
| Education & Vertical Workflows | 4,502 | 20.0% |
| Collaboration, Scheduling & Support | 4,411 | 19.6% |
| Monitoring, Hosting & Security | 4,041 | 18.0% |
| Developer Tools, APIs & Scraping | 3,568 | 15.9% |
| Social, Lead Gen & Email Marketing | 3,147 | 14.0% |
| AI Writing, Assistants & Agents | 3,074 | 13.7% |
| SEO, Analytics & Content Growth | 2,671 | 11.9% |
| Documents, PDF & Data Conversion | 1,943 | 8.6% |
| Ecosystem Plugins & Extensions | 1,883 | 8.4% |
| Image, Video Editing & Design | 1,466 | 6.5% |
| AI Audio, Video & Image Generation | 1,178 | 5.2% |

## Quickstart CLI

Requires Python 3.9+ with standard library only:

```bash
python3 scripts/compare_pricing.py --category ai --price 19
python3 scripts/compare_pricing.py --category sales --price 49 --free-tier
```

## Companion Open Benchmarks (MIT)

- [`free-llm-api-and-vps-2026-benchmark`](https://github.com/WooodHead/free-llm-api-and-vps-2026-benchmark) — Free LLM API tiers & monthly VPS deployment scenarios
- [`saas-payment-stack-benchmark-2026`](https://github.com/WooodHead/saas-payment-stack-benchmark-2026) — Payment processor adoption & Stripe vs MoR fee calculator
- [`saas-growth-channels-2026-benchmark`](https://github.com/WooodHead/saas-growth-channels-2026-benchmark) — 9 distribution channels across 31,294 software products
- [`saas-free-tier-and-trial-benchmark-2026`](https://github.com/WooodHead/saas-free-tier-and-trial-benchmark-2026) — 24-category free-tier, free-trial & quote-only benchmarks
- [`chrome-extension-monetization-2026-benchmark`](https://github.com/WooodHead/chrome-extension-monetization-2026-benchmark) — 18-category Chrome extension IAP & 10k+ user rates (350,377 extensions)
- [`saas-launch-directories-and-backlinks-2026`](https://github.com/WooodHead/saas-launch-directories-and-backlinks-2026) — Top 50 launch directories & referring domains across 31,663 commercial products

## Methodology & Notes

- Data reflects public pricing pages and checkout signals collected as of 2026-12-21 for research reference only.
- Always confirm current pricing and terms directly on each vendor's website before making business decisions.
- Need a custom 20–25 competitor pricing & review-complaint pack for your exact niche? Visit [TeardownDesk Pricing Data](https://audit.windtask.com/pricing-data).

## Companion Interactive Cost Calculators & Verified Pricing Guides (2026)

> **Disclosure:** Some guide and calculator links below include affiliate/partner links via `windseed.app` and `scrapemath.windseed.app`. If you sign up or subscribe through them, we may earn a referral fee or commission at no extra cost to you.

- **Bot-free AI meeting notes (100% off 1st month partner offer):** [Granola vs Fireflies.ai vs Fathom (2026)](https://windseed.app/blog/granola-vs-fireflies-fathom-2026-ai-meeting-notes-pricing) · [Interactive Meeting Notes Calculator](https://scrapemath.windseed.app/meeting-math)
- **Tracked pitch decks & virtual data rooms (20% off 1st 3 months):** [Papermark vs Notion vs FuseBase (2026)](https://windseed.app/blog/papermark-vs-notion-fusebase-2026-data-room-pricing) · [Data Room Cost Calculator](https://scrapemath.windseed.app/dataroom-math)
- **Multi-location local SEO:** [Synup vs BrightLocal (2026)](https://windseed.app/blog/synup-vs-brightlocal-2026-local-seo-pricing) · [Local SEO Calculator](https://scrapemath.windseed.app/local-seo-math)
- **AI search visibility tracking:** [Promptwatch Pricing vs Manual Audits (2026)](https://windseed.app/blog/promptwatch-pricing-vs-manual-ai-tracking-2026)
- **AI formulas inside Google Sheets & Excel:** [Numerous.ai Pricing vs DIY OpenAI Script (2026)](https://windseed.app/blog/numerous-ai-pricing-vs-openai-api-sheets-2026)
- **All interactive calculators & datasets:** [ScrapeMath](https://scrapemath.windseed.app) · [AffLedger (157 SaaS partner programs, 61 comparisons)](https://affledger.windseed.app)

## License

MIT — see [LICENSE](LICENSE).

## Live Data APIs & Remote MCP

- **MarketScope Remote MCP (2 free calls/day, no key)**: `claude mcp add --transport http marketscope https://marketscope.windseed.app/mcp` — query 31.6k commercial SaaS pricing pages, 475k+ digital products (52 stores) & app stores ([docs & $19 credit pack / $19/mo](https://marketscope.windseed.app/#pricing))
- **Remote MCP (free, no key)**: `https://mcp.windtask.com/mcp` — live SEO, SPF/DMARC, Shopify CRO, and SaaS benchmark lookups ([docs](https://mcp.windtask.com/))
- **Bulk Pay-Per-Event APIs (Apify Store)**:
  - [SaaS Pricing & Traffic Database (31k+ Tools, $4/1K)](https://apify.com/windseed/saas-pricing-traffic-intelligence)
  - [Digital Products Marketplace Intel ($2/1K)](https://apify.com/windseed/digital-products-marketplace-intel)
- **Instant Datasets & Audit Packs (Dodo Payments)**: [500 Paid Micro-SaaS Database ($9)](https://windseed.app/niche-database?from=indie-pricing-benchmark) · [165-Check SEO & Email Audit Pack ($29)](https://audit.windtask.com/email-deliverability)

> **Partner Disclosure:** Links below use tracked referral redirects on `windseed.app/go/`. We may earn a commission if you upgrade, at no extra cost to you.

- [Firecrawl — 10% off paid plans](https://windseed.app/go/firecrawl?from=indie-pricing-benchmark&surface=github&placement=readme) — extract competitor pricing pages and feature matrices into structured data.
- [Cal.com — 20% off first year](https://windseed.app/go/cal?from=indie-pricing-benchmark&surface=github&placement=readme) — schedule enterprise pricing demos and annual plan calls.
- [Papermark — 20% off 3 months](https://windseed.app/go/papermark?from=indie-pricing-benchmark&surface=github&placement=readme) — share sales decks and custom enterprise proposals with view analytics.
