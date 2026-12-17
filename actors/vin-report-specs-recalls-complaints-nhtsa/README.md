# VIN Decoder & Report API: specs, recalls and complaints (NHTSA)

Decode VINs in bulk and get specs, safety recalls and owner complaints as one JSON row per vehicle. Official free NHTSA data, no API key.

**Run it on Apify:** https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa

**Price:** $1.10 per 1,000 VIN reports ($0.0011 each). Invalid VINs and typos are free.

## Who uses it
- Used-car dealers and marketplaces: enrich listings with specs and recall counts
- Buyers and inspection services: check recalls and complaint history before purchase
- Repair shops and fleets: recall checks for every vehicle on a list
- AI agents that need a reliable VIN decoder tool

## Input
| Field | Notes |
|---|---|
| `vins` | 17-character VINs, up to 1,000 per run (required) |
| `includeRecalls` | Default `true`: add NHTSA safety recalls for the make/model/year |
| `includeComplaints` | Default `true`: add the owner-complaints summary |
| `maxComplaints` | How many of the newest complaints to list per VIN, 0-50 (default 5) |
| `strictCheckDigit` | Default `true`: a North American VIN with a wrong 9th-character check digit is returned as invalid and not charged |

## Examples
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
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/vin-report-specs-recalls-complaints-nhtsa').call({"vins": ["1HGCM82633A004352"], "maxComplaints": 3});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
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
    "found": true, "count": 24, "nhtsaModelName": "ACCORD",
    "items": [ { "campaign": "19V182000", "date": "2019-03-07", "component": "AIR BAGS:FRONTAL:DRIVER SIDE:INFLATOR MODULE", "summary": "...", "consequence": "...", "remedy": "...", "parkIt": false, "parkOutside": false } ]
  },
  "complaints": {
    "found": true, "total": 2013, "nhtsaModelName": "ACCORD", "crashes": 0, "fires": 0, "injuries": 0, "deaths": 0,
    "topComponents": [ { "component": "POWER TRAIN", "count": 900 } ],
    "latest": [ { "date": "2026-11-20", "components": "AIR BAGS", "summary": "..." } ]
  },
  "source": "NHTSA vPIC, Recalls and Complaints public APIs",
  "generatedAt": "2026-12-14T12:00:00.000Z"
}
```
The values above illustrate the shape. Invalid VINs come back as `{ "vin": "...", "valid": false, "error": "..." }` and are free. `recalls.found` / `complaints.found` are `false` with a `note` when NHTSA returned nothing for that make/model/year - that does not prove the vehicle is problem-free (NHTSA sometimes lists a model under another name). Recalls are listed for the make/model/year, not confirmed open on that exact VIN; check nhtsa.gov/recalls for VIN-specific status. Dates are ISO `YYYY-MM-DD`.
