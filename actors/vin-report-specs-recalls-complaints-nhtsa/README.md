# VIN Decoder & Report: Specs, Recalls & Complaints (NHTSA)

**Run it on Apify:** https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa (pay per result, no subscription)

VIN decoder and vehicle report from official NHTSA data. Give it a list of 17-character VINs, a Google Sheet or CSV with a VIN column, or another run's dataset, and get one clean JSON row per vehicle: decoded specs (year, make, model, trim, body, engine, fuel, transmission, drive, plant, safety equipment), safety recalls for that make/model/year (campaign number, date, component, summary, consequence, remedy, "park it" warnings) and an owner-complaints summary (total, crashes, fires, injuries, deaths, top problem components, newest complaints). No API key, no login - the data comes from the free public NHTSA APIs (vPIC, Recalls, Complaints).

**Price: $1.10 per 1,000 VIN reports ($0.0011 per report).** Invalid VINs, VINs with a wrong check digit (typos), VINs NHTSA cannot decode to a model and reports left incomplete because NHTSA did not answer are free.

## What you can use it for
- Used-car dealers and marketplaces: enrich listings with specs and recall counts
- Buyers and inspection services: check recalls and complaint history before purchase
- Repair shops and fleets: recall checks for every vehicle in a spreadsheet, with your own stock or unit number kept in the result
- AI agents that need a reliable VIN decoder tool

## Input
| Field | Notes |
|---|---|
| `vins` | 17-character VINs, up to 1,000 per run (or use `csvUrl` / `datasetId`). Spaces, dashes, a `VIN:` prefix and several VINs in one line are fine; duplicates are removed |
| `csvUrl` | Public link to a Google Sheet, CSV, TSV, TXT, JSON or JSONL file with VINs, up to 25 MB. The VIN column is found automatically |
| `datasetId` | Another run's dataset with VINs, for example scraped car listings |
| `vinField` | Name of the VIN column, only if the automatic choice is wrong |
| `keepColumns` | Your own columns copied into `yourColumns`, e.g. `["stock", "unit"]`. `["*"]` = all simple ones (up to 40) |
| `includeRecalls` | Default `true`: add NHTSA safety recalls for the make/model/year |
| `includeComplaints` | Default `true`: add the owner-complaints summary |
| `maxComplaints` | How many of the newest complaints to list per VIN, 0-50 (default 5) |
| `strictCheckDigit` | Default `true`: a North American VIN (starts with 1-5 or 7) with a wrong 9th-character check digit is returned as invalid and not charged |

Field names of other VIN tools (`vin`, `vinNumbers`, `vinList`) are read as `vins`; the last line of the run says which names were used.

Example input:
```json
{"vins": ["1HGCM82633A004352"], "maxComplaints": 3}
```

A Google Sheet of your inventory (put in the link of your own sheet, shared as "Anyone with the link"):
```json
{"csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit", "keepColumns": ["stock"]}
```
Each row then also has `"yourColumns": { "stock": "..." }`. Repeated VINs are reported once.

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
Real numbers from December 2026, shortened; they change as NHTSA adds records. Invalid VINs come back as `{ "vin": "...", "valid": false, "error": "..." }` and are free; if the letters I, O or Q were typed instead of 1 or 0 and the corrected VIN has the right check digit, the corrected US, Canadian or Mexican VIN gets its report and `correctedFrom` shows what you typed (for other countries `suggestedVin` shows it, free). If NHTSA does not answer for recalls or complaints even after a second try, you still get the specs and the other part with `incomplete: true`, free. `recalls.found` / `complaints.found` are `false` with a `note` when NHTSA returned nothing for that make/model/year - that does not prove the vehicle is problem-free (NHTSA sometimes lists a model under another name). NHTSA often spells models differently from the VIN decoder ("Silverado" is filed as "SILVERADO 1500", BMW "328i" complaints under "3 SERIES"); the Actor looks these names up and shows the ones it used in `nhtsaModelNames`. Hybrid, plug-in and electric versions are looked up under their own NHTSA names ("RAV4 HYBRID", "F-150 (Super Crew) Lightning BEV"); if nothing is filed there, records from the general model name are returned with a `note` saying so. Many cars are filed only under trim names (2022 Tesla Model Y as "MODEL Y 7-SEAT", Lexus RX as "RX350", Volvo XC60 as "XC60 T5", 2023 Civic as "CIVIC SEDAN", Mercedes C-Class as "C300"): the Actor collects them, removes duplicates and adds a `note`, because some records may be about another version of the car. If NHTSA cannot tell the model, you get the decoded part with `partial: true`, free. Recalls are listed for the make/model/year, not confirmed open on that exact VIN; check nhtsa.gov/recalls for VIN-specific status. Dates are ISO `YYYY-MM-DD`.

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
dataset_id = run["defaultDatasetId"] if isinstance(run, dict) else run.default_dataset_id  # apify-client 2.x or 3.x
for item in client.dataset(dataset_id).iterate_items():
    print(item)
```
```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/vin-report-specs-recalls-complaints-nhtsa').call({ vins: ['1HGCM82633A004352'], maxComplaints: 3 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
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
$0.0011 per VIN report ($1.10 per 1,000), plus Apify's standard start event ($0.00005 per GB of memory per run). Invalid VINs, typos, undecodable VINs, incomplete reports and temporary NHTSA errors are free.

## Data source
Official free public APIs of the U.S. National Highway Traffic Safety Administration (vPIC, Recalls, Complaints). U.S. government data, public domain.
