#!/usr/bin/env python3
"""Compare a SaaS product's starting price against 2026 market benchmarks.

Zero-dependency CLI built from the 2026-12-21 snapshot of 31,257 verified
paid software products.

Example:
  python3 scripts/compare_pricing.py --category ai --price 19
  python3 scripts/compare_pricing.py --category sales --price 49 --free-tier
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

PERCENTILES = [
    ("P10", 0.84, "Entry plugins & micro utilities"),
    ("P25", 4.95, "Low-ticket consumer & solo tools"),
    ("P50", 12.00, "Overall median starting price"),
    ("P75", 49.00, "B2B & vertical team workflows"),
    ("P90", 199.00, "Growth & multi-seat plans"),
]


def load_categories() -> list[dict[str, str]]:
    with (DATA_DIR / "categories.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_samples() -> list[dict[str, str]]:
    with (DATA_DIR / "sample_products.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def percentile_band(price: float) -> str:
    if price < 0.84:
        return "Below P10 (< $0.84)"
    if price < 4.95:
        return "P10–P25 ($0.84 – $4.94)"
    if price < 12.00:
        return "P25–P50 ($4.95 – $11.99)"
    if price < 49.00:
        return "P50–P75 ($12.00 – $48.99)"
    if price < 199.00:
        return "P75–P90 ($49.00 – $198.99)"
    return "Above P90 (>= $199.00)"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check where your starting price sits vs 31,257 paid software products."
    )
    parser.add_argument("--category", help="Category name (e.g. ai, sales, crm, api, analytics)")
    parser.add_argument("--price", type=float, help="Your starting monthly price in USD")
    parser.add_argument("--free-tier", action="store_true", help="Flag if your product includes a free tier")
    parser.add_argument("--list-categories", action="store_true", help="Print available categories and exit")
    args = parser.parse_args()

    categories = load_categories()
    if args.list_categories:
        for row in categories:
            print(f"- {row['category']} (median ${row['median_start_usd']}/mo, {row['total_products']} products)")
        return 0

    if not args.category or args.price is None:
        parser.error("--category and --price are required unless --list-categories is used.")

    if args.price <= 0:
        print("Error: --price must be greater than 0.")
        return 2

    target = args.category.strip().lower()
    match = next(
        (row for row in categories if target in row["category"].lower()),
        None,
    )
    if not match:
        avail = ", ".join(row["category"] for row in categories)
        print(f"Category '{args.category}' not found. Available: {avail}")
        return 1

    cat_median = float(match["median_start_usd"])
    ratio = args.price / cat_median
    diff_pct = (ratio - 1.0) * 100.0

    print("2026 Indie SaaS Pricing Position Check (snapshot: 2026-12-21)")
    print("-" * 62)
    print(f"Category:          {match['category']} ({int(match['total_products']):,} products, {int(match['new_30d']):,} new/30d)")
    print(f"Category median:   ${cat_median:.2f}/mo")
    print(f"Your price:        ${args.price:.2f}/mo ({diff_pct:+.1f}% vs category median)")
    print(f"Market band:       {percentile_band(args.price)} across 31,257 software products")
    print(f"Entry offer note:  43.8% of tracked products include a free tier" + (" (matches yours)" if args.free_tier else ""))

    samples = [s for s in load_samples() if target in s["category"].lower()]
    if samples:
        print("\nMatching verified indie samples:")
        for s in samples[:5]:
            print(f"  - {s['name']} ({s['domain']}): {s['starting_price']} · {s['entry_offer']} · {s['payment_provider']}")

    print("\nInteractive table & free CSV download: https://audit.windtask.com/pricing-data")
    print("Free tier vs trial & $20 custom pack:  https://audit.windtask.com/free-vs-trial")
    print("Free 10-point landing page teardown:   https://audit.windtask.com/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
