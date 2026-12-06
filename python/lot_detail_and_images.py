"""Fetch full Copart & IAAI vehicle specifications and HD image URLs by Lot / Item IDs."""

from __future__ import annotations

import json
import os
import sys

from apify_client import ApifyClient

ACTOR_ID = "nktquan/copart-iaai-live-auction-scraper"


def main() -> int:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    lot_ids = sys.argv[1:] or ["67826486", "47222902~US"]
    client = ApifyClient(token)

    run = client.actor(ACTOR_ID).call(
        run_input={
            "mode": "lot_detail",
            "sources": ["copart", "iaai"],
            "lotIds": lot_ids,
        }
    )

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    for item in items:
        images = item.get("images") or []
        print(
            f"[{item.get('source', '').upper()}] {item.get('id')} | {item.get('title')} | "
            f"ACV: ${item.get('acv_usd')} | Repair: ${item.get('repair_estimate_usd')} | "
            f"Images: {len(images)}"
        )

    print(json.dumps(items, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
