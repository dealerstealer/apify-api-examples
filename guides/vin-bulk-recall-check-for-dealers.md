# Bulk VIN recall check for car dealers: whole inventory in one CSV, $1.10 per 1,000 VINs

Check every car on your lot for open-model safety recalls and complaint history before you list it, price it or hand over the keys. Upload a CSV with a `vin` column, get the same CSV back with year, make, model, trim, recall count, recall components and complaint totals added. Official free NHTSA data, no NHTSA key needed.

Actor: [VIN Report: Specs, Recalls & Complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)

**Cost:** $1.10 per 1,000 VINs ($0.0011 each). A 300-car lot costs about $0.33 per full check. Invalid VINs and typos are free (9th-digit check digit is verified).

## Why dealers run it

- **Before listing:** add "recalls: 0" or "2 recalls, airbag + engine" to the listing and avoid surprises at delivery.
- **Trade-ins and auction buys:** paste VINs from the auction sheet, see which models have heavy complaint history (crashes, fires) before you bid.
- **Service drive:** run your customer VIN list monthly and invite owners whose models got a new recall.
- **Data quality:** wrong VINs in your DMS show up as `valid = False` for free.

## Fastest way: Apify console, no code

1. Open the actor, paste VINs into **vins** (up to 1,000 per run), press **Start**.
2. Download the result as CSV or Excel from the **Output** tab.

## Whole inventory CSV -> report CSV (Python)

[`vin_inventory_recall_check.py`](vin_inventory_recall_check.py) keeps all your columns (stock #, price, location) and appends:

`year, make, model, trim, valid, recall_count, recall_components, complaints_total, crashes, fires, note`

```bash
pip install apify-client
APIFY_TOKEN=YOUR_APIFY_TOKEN python vin_inventory_recall_check.py inventory.csv report.csv
```

It de-duplicates VINs, sends them in batches of 1,000 and sets `maxComplaints: 0` (totals only, smaller output). Set it to 3-5 if you want the latest complaint texts.

## One VIN, curl

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~vin-report-specs-recalls-complaints-nhtsa/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vins":["1HGCM82633A004352"],"maxComplaints":3}'
```

## Schedule it

In Apify, save your VIN list as a Task and add a Schedule (weekly or monthly). New NHTSA recalls show up in the next run. Connect the run to Google Sheets, email or a webhook with Apify integrations, or call the same endpoint from n8n / Make / Zapier with an HTTP node.

## Honest limits

- Recalls are listed for the **make / model / year**, not confirmed open on that exact VIN. For VIN-specific open status, check nhtsa.gov/recalls or the manufacturer before you tell a customer.
- `recall_count = 0` with a `note` means NHTSA returned nothing for that model name; it does not prove the car is recall-free.
- US-market vehicles (NHTSA). Non-US VINs decode partially.

## Compared with paid VIN history services

Carfax / AutoCheck sell accident and title history; this does not. What it gives is specs, recalls and complaint statistics in bulk for a fraction of a cent per VIN, so you can screen the whole lot and pay for full history reports only where it matters.
