# 2026 Indie SaaS Pricing Benchmark

Open snapshot of starting prices, payment providers, and observed growth channels across **31,257 verified paid software products** (31,616 total commercial catalog entries), compiled on **2026-12-21**.

Includes a zero-dependency Python CLI to check where your starting price lands against overall market percentiles and category medians.

- Interactive benchmark & CSV download: **https://audit.windtask.com/pricing-data**
- Free 10-point landing page teardown: **https://audit.windtask.com/**
- Related benchmark (free AI APIs & low-cost VPS): **https://github.com/WooodHead/free-llm-api-and-vps-2026-benchmark**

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

## Quickstart CLI

Requires Python 3.9+ with standard library only:

```bash
python3 scripts/compare_pricing.py --category ai --price 19
python3 scripts/compare_pricing.py --category sales --price 49 --free-tier
```

## Methodology & Notes

- Data reflects public pricing pages and checkout signals collected as of 2026-12-21 for research reference only.
- Always confirm current pricing and terms directly on each vendor's website before making business decisions.
- Need a custom 20–25 competitor pricing & review-complaint pack for your exact niche? Visit [TeardownDesk Pricing Data](https://audit.windtask.com/pricing-data).

## License

MIT — see [LICENSE](LICENSE).
