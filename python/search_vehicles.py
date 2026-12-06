"""Search live Copart & IAAI vehicle auctions and export results to CSV and JSON."""

from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

from apify_client import ApifyClient

ACTOR_ID = "nktquan/copart-iaai-live-auction-scraper"


def main() -> int:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)

    run_input = {
        "mode": "search",
        "sources": ["copart", "iaai"],
        "make": "TOYOTA",
        "model": "CAMRY",
        "yearFrom": 2020,
        "yearTo": 2025,
        "state": "TX",
        "odometerMax": 80000,
        "buyNowOnly": False,
        "cleanTitleOnly": False,
        "maxItemsPerSource": 15,
    }

    print(f"Running {ACTOR_ID}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Fetched {len(items)} live vehicles.")

    Path("auction_results.json").write_text(
        json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    if items:
        columns = [
            "source",
            "id",
            "title",
            "vin",
            "odometer",
            "primary_damage",
            "title_type",
            "run_and_drive",
            "current_bid_usd",
            "buy_it_now_usd",
            "acv_usd",
            "branch",
            "auction_date_iso",
            "detail_url",
        ]
        with Path("auction_results.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(items)
        print("Saved auction_results.json and auction_results.csv")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
