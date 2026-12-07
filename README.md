# Copart & IAAI Live Auction API — Python, cURL & n8n Examples

> **Live Payload Inspector, Pricing Calculator & All 4 US Data APIs:** [autonest.buzz](https://autonest.buzz)

[![Apify Actor](https://img.shields.io/badge/Apify%20Store-Copart%20%26%20IAAI%20Live%20Scraper-00C853?style=for-the-badge)](https://apify.com/nktquan/copart-iaai-live-auction-scraper)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![MCP Ready](https://img.shields.io/badge/AI%20Agents-MCP%20Server%20Ready-6366F1?style=for-the-badge)](https://apify.com/nktquan/copart-iaai-live-auction-scraper)

Ready-to-run **Python**, **cURL**, and **n8n** examples for extracting live **Copart** and **IAAI** US vehicle auction data—including live bids, **Buy It Now** prices, **ACV & repair estimates**, damage reports, title status, **Run & Drive** flags, **VIN lookup**, and **full HD image URLs**—powered by the **[Copart & IAAI Live Auction Scraper](https://apify.com/nktquan/copart-iaai-live-auction-scraper)** on Apify Store.

---

## Why Use This API?

- **Unified Copart + IAAI Schema:** Query both major US auto auctions in a single API call and get identical, analytics-ready JSON fields (`id`, `title`, `vin`, `odometer`, `current_bid_usd`, `buy_it_now_usd`, `acv_usd`, `repair_estimate_usd`, `run_and_drive`, `auction_date_iso`, `detail_url`).
- **Fast & Headless-Free:** Direct HTTP/TLS extraction (no slow browser automation), returning live results in seconds.
- **Pay-Per-Event (No Subscription Required):** Starting at **`$1.50 / 1,000 vehicles`** for Search & VIN Lookup, and **`$4.00 / 1,000 lots`** for Full Lot Details & HD Images.
- **No-Code & AI Agent Ready:** Works out-of-the-box with **Python**, **Node.js**, **REST API**, **n8n**, **Make**, **Zapier**, and **Apify MCP Server**.

👉 **[Try it live on Apify Store (Free tier credits included)](https://apify.com/nktquan/copart-iaai-live-auction-scraper)**

---

## Quick Start (Python)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Your Apify API Token

Get your free API token from [Apify Console -> Settings -> API & Integrations](https://console.apify.com/settings/integrations):

```bash
# macOS / Linux
export APIFY_TOKEN="your_apify_token"

# Windows PowerShell
$env:APIFY_TOKEN="your_apify_token"
```

### 3. Run an Example

```bash
# Search live Copart + IAAI listings and export to CSV + JSON
python python/search_vehicles.py

# Fetch full vehicle specs & all HD image URLs by Lot / Item IDs
python python/lot_detail_and_images.py

# Look up a 17-character VIN across Copart & IAAI
python python/vin_lookup.py 4T1C11AK1RU
```

---

## Direct REST API (cURL)

Fetch live Copart + IAAI results synchronously in a single HTTP request:

```bash
curl -X POST "https://api.apify.com/v2/acts/nktquan~copart-iaai-live-auction-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "search",
    "sources": ["copart", "iaai"],
    "make": "TOYOTA",
    "model": "CAMRY",
    "yearFrom": 2020,
    "yearTo": 2025,
    "state": "TX",
    "odometerMax": 80000,
    "maxItemsPerSource": 10
  }'
```

---

## n8n Automation Template (No-Code)

Import [`n8n/copart_iaai_daily_deal_tracker.json`](n8n/copart_iaai_daily_deal_tracker.json) directly into **n8n** to run a daily automated search for low-mileage **Buy It Now** vehicles across Copart & IAAI and filter deals automatically.

1. Open n8n -> **Workflows** -> **Import from File** -> select `n8n/copart_iaai_daily_deal_tracker.json`.
2. Replace `YOUR_APIFY_TOKEN` in the HTTP Request node URL.
3. Connect the output to **Google Sheets**, **Slack**, **Telegram**, or **Discord**.

---

## Standardized JSON Output Sample

```json
{
  "source": "copart",
  "id": "67826486",
  "lot_number": "67826486",
  "title": "2024 TOYOTA CAMRY",
  "vin": "4T1C11AK1RU******",
  "year": 2024,
  "make": "TOYOTA",
  "model": "CAMRY",
  "odometer": 69341,
  "primary_damage": "FRONT END",
  "title_type": "SALVAGE CERTIFICATE",
  "run_and_drive": true,
  "currency": "USD",
  "current_bid_usd": 6800.0,
  "buy_it_now_usd": 11500.0,
  "acv_usd": 21800.0,
  "repair_estimate_usd": 9800.0,
  "branch": "TX - EL PASO",
  "location_state": "TX",
  "auction_date_iso": "2026-12-08T17:00:00Z",
  "detail_url": "https://www.copart.com/lot/67826486",
  "fetched_at": "2026-12-07T01:00:00Z"
}
```

---

## Links

- **Live Actor on Apify Store:** https://apify.com/nktquan/copart-iaai-live-auction-scraper
- **License:** MIT
