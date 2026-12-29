# VIN Decoder & Report: Specs, Recalls & Complaints (NHTSA)

**Run it on Apify:** https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa (pay per result, no subscription)

VIN decoder and vehicle report from official NHTSA data. Give it a list of 17-character VINs and get one clean JSON row per vehicle: decoded specs (year, make, model, trim, body, engine, fuel, transmission, drive, plant, safety equipment), safety recalls for that make/model/year (campaign number, date, component, summary, consequence, remedy, "park it" warnings) and an owner-complaints summary (total, crashes, fires, injuries, deaths, top problem components, newest complaints). No API key, no login - the data comes from the free public NHTSA APIs (vPIC, Recalls, Complaints).

**Price: $1.10 per 1,000 VIN reports ($0.0011 per report).** Invalid VINs, VINs with a wrong check digit (typos) and VINs NHTSA cannot decode to a model are free.

## What you can use it for
- Used-car dealers and marketplaces: enrich listings with specs and recall counts
- Buyers and inspection services: check recalls and complaint history before purchase
- Repair shops and fleets: recall checks for every vehicle on a list
- AI agents that need a reliable VIN decoder tool

## Input
| Field | Notes |
|---|---|
| `vins` | 17-character VINs, up to 1,000 per run (required). Spaces, dashes and several VINs in one line are fine; duplicates are removed |
| `includeRecalls` | Default `true`: add NHTSA safety recalls for the make/model/year |
| `includeComplaints` | Default `true`: add the owner-complaints summary |
| `maxComplaints` | How many of the newest complaints to list per VIN, 0-50 (default 5) |
| `strictCheckDigit` | Default `true`: a North American VIN with a wrong 9th-character check digit is returned as invalid and not charged |

Example input:
```json
{"vins": ["1HGCM82633A004352"], "maxComplaints": 3}
```

## Output
One row per VIN:
```json
{
  "vin": "1HGCM82633A004352",
  "valid": true,
  "checkDigitOk": true,
  "vehicle": {
    "year": "2003", "make": "HONDA", "model": "Accord", "trim": "EX-V6", "bodyClass": "Coupe",
    "engine": { "cylinders": "6", "displacementL": "3.0", "fuelPrimary": "Gasoline" },
    "transmission": { "style": "Automatic", "speeds": "5" },
    "plant": { "city": "MARYSVILLE", "state": "OHIO", "country": "UNITED STATES (USA)" }
  },
  "recalls": {
    "found": true, "count": 24, "nhtsaModelName": "Accord", "nhtsaModelNames": ["Accord"],
    "items": [ { "campaign": "19E068000", "date": "2019-10-10", "nhtsaModel": "ACCORD", "component": "VEHICLE SPEED CONTROL:ACCELERATOR PEDAL", "summary": "...", "consequence": "...", "remedy": "...", "parkIt": false, "parkOutside": false } ]
  },
  "complaints": {
    "found": true, "total": 2014, "nhtsaModelName": "Accord", "nhtsaModelNames": ["Accord"], "crashes": 158, "fires": 19, "injuries": 158, "deaths": 1,
    "topComponents": [ { "component": "POWER TRAIN", "count": 926 } ],
    "latest": [ { "date": "2026-12-18", "components": "AIR BAGS", "summary": "..." } ]
  },
  "source": "NHTSA vPIC, Recalls and Complaints public APIs",
  "generatedAt": "2026-12-14T12:00:00.000Z"
}
```
Real numbers from December 2026, shortened; they change as NHTSA adds records. Invalid VINs come back as `{ "vin": "...", "valid": false, "error": "..." }` and are free. `recalls.found` / `complaints.found` are `false` with a `note` when NHTSA returned nothing for that make/model/year - that does not prove the vehicle is problem-free (NHTSA sometimes lists a model under another name). NHTSA often spells models differently from the VIN decoder ("Silverado" is filed as "SILVERADO 1500", BMW "328i" complaints under "3 SERIES"); the Actor looks these names up and shows the ones it used in `nhtsaModelNames`. Hybrid, plug-in and electric versions are looked up under their own NHTSA names ("RAV4 HYBRID", "F-150 (Super Crew) Lightning BEV"); if nothing is filed there, records from the general model name are returned with a `note` saying so. For Mercedes classes, recalls are filed by variant (C300, C350): all variants found are listed, so check `nhtsaModel` on each item. If NHTSA cannot tell the model, you get the decoded part with `partial: true`, free. Recalls are listed for the make/model/year, not confirmed open on that exact VIN; check nhtsa.gov/recalls for VIN-specific status. Dates are ISO `YYYY-MM-DD`.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~vin-report-specs-recalls-complaints-nhtsa/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vins":["1HGCM82633A004352"],"maxComplaints":3}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/vin-report-specs-recalls-complaints-nhtsa").call(run_input={'vins': ['1HGCM82633A004352'], 'maxComplaints': 3})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents / MCP
Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`, actor `dealerstealer/vin-report-specs-recalls-complaints-nhtsa`). Tool hint for the agent: "Call this to decode a VIN and get the vehicle's specs, safety recalls and owner complaints. Input: `vins` (list of 17-character VINs). Returns one JSON item per VIN; `valid: false` means the VIN is wrong."

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0011 per vin report) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~vin-report-specs-recalls-complaints-nhtsa/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"vins":["1HGCM82633A004352"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Pricing
$0.0011 per VIN report ($1.10 per 1,000), plus Apify's standard start event ($0.00005 per GB of memory per run). Invalid VINs, typos, undecodable VINs and temporary NHTSA errors are free.

## Data source
Official free public APIs of the U.S. National Highway Traffic Safety Administration (vPIC, Recalls, Complaints). U.S. government data, public domain.
