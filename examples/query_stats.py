#!/usr/bin/env python3
"""Quickstart: query live European e-commerce stats & segment counts from EuroStoreIndex (no API key required)."""

import json
import urllib.parse
import urllib.request

STATS_URL = "https://eurostoreindex.com/api/stats.json"
COUNT_URL = "https://eurostoreindex.com/api/count"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "europe-ecommerce-market-data-quickstart/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    stats = fetch_json(STATS_URL)
    print(f"Snapshot: {stats['data_month']} | GOLD+: {stats['gold_plus']:,} | PLATINUM: {stats['platinum']:,}")

    print("\nTop 5 European markets:")
    top_countries = sorted(stats["per_country"].items(), key=lambda kv: kv[1]["gold_plus"], reverse=True)[:5]
    for code, counts in top_countries:
        print(f"  {code}: {counts['gold_plus']:,} GOLD+ ({counts['platinum']:,} PLATINUM)")

    for label, params in [
        ("Spain + Redsys", {"country": "es", "payment": "redsys"}),
        ("France + PrestaShop", {"country": "fr", "platform": "prestashop"}),
        ("Poland + Przelewy24", {"country": "pl", "payment": "przelewy24"}),
        ("Germany + Shopware", {"country": "de", "platform": "shopware"}),
    ]:
        qs = urllib.parse.urlencode(params)
        res = fetch_json(f"{COUNT_URL}?{qs}")
        print(f"\nSegment [{label}]: {res['count']:,} GOLD+ ({res['platinum']:,} PLATINUM) | Email coverage: {res['coverage']['email']:.1f}%")


if __name__ == "__main__":
    main()
