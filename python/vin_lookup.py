"""Look up a 17-character VIN (or VIN prefix) across live Copart & IAAI auctions."""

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

    vin = (sys.argv[1] if len(sys.argv) > 1 else "4T1C11AK1RU").strip().upper()
    client = ApifyClient(token)

    run = client.actor(ACTOR_ID).call(
        run_input={
            "mode": "vin_lookup",
            "sources": ["copart", "iaai"],
            "vin": vin,
        }
    )

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Found {len(items)} matching listing(s) for VIN '{vin}':")
    print(json.dumps(items, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
