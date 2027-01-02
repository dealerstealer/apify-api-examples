# Vehicle Recall Tracker: New NHTSA Car Recalls Feed

**Run it on Apify:** https://apify.com/dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls (pay per result, no subscription)

**$1.00 per 1,000 recalls · empty results, bad input and source outages are free · no login, no API key · press Start: with no input you get the recalls of the last 30 days, up to 100, for $0.10 or less.**

**What it does:** lists official US safety recalls (vehicles, equipment, tires, child seats) by the date NHTSA received them, filtered by manufacturer or brand, component, keyword, Do Not Drive or Park Outside.

**What you get:** one JSON row per recall, newest first: maker, subject, component, number of vehicles, warnings, defect and remedy text, and the nhtsa.gov link.

**What it costs: $0.001 per recall.** In daily only-new mode you pay only for recalls you have not received yet.

## What it does

A clean, filterable feed of the official **NHTSA Recalls Data** dataset (datahub.transportation.gov, updated daily by NHTSA, data from 1966). Typical uses:

- **Daily recall alerts** for dealers, fleets, insurers, repair shops, parts sellers: schedule it daily with `onlyNew: true` and get only recalls you have not seen yet.
- **Monitoring one brand or component**, e.g. all new Ford recalls, or all air bag inflator recalls.
- **Datasets / research**: every recall since a date, up to 5,000 per run (run again with an earlier `until` for more).

It is a feed **by date and manufacturer**, not a per-car lookup. To check one car by VIN or make/model/year, use a VIN recall actor instead.

## Input examples

New recalls of the last 30 days (default):
```json
{}
```
New Ford and Toyota recalls with Do Not Drive advisory since Jan 1, short items:
```json
{ "since": "2026-01-01", "manufacturers": ["Ford", "Toyota"], "doNotDriveOnly": true, "includeText": false }
```
Dates can be typed the way people write them: `last month`, `last 7 days`, `Nov 1, 2026`, `2026`. A date that can be read two ways, like `04/05/2026`, is refused for free.

Daily alert for air bag recalls (schedule daily):
```json
{ "since": "2026-11-01", "components": ["AIR BAGS"], "onlyNew": true }
```

## Output example

```json
{
  "valid": true,
  "nhtsaId": "26V782000",
  "reportReceivedDate": "2026-11-24",
  "manufacturer": "Ford Motor Company",
  "subject": "Carbon Monoxide May Enter Passenger Cabin",
  "component": "ENGINE AND ENGINE COOLING",
  "recallType": "Vehicle",
  "potentiallyAffected": 704152,
  "doNotDrive": false,
  "parkOutside": false,
  "completionRatePct": null,
  "mfrCampaignNumber": "26S84",
  "url": "https://www.nhtsa.gov/recalls?nhtsaId=26V782000",
  "source": "NHTSA Recalls Data (datahub.transportation.gov, public domain)",
  "error": null
}
```
With `includeText: true` (default) each item also has `defectSummary`, `consequenceSummary` and `correctiveAction`.

## Errors are data, never a failed run

- Bad input (wrong date, unknown recall type, bad maxItems) -> one item with `valid: false` and a plain-English `error`. Nothing is charged, the run still succeeds.
- If NHTSA's server is down -> one item with `valid: false` saying results may be incomplete. Not charged.
- No matching recalls -> one item with `valid: false` that says so. Not charged. With `onlyNew: true` the dataset stays empty instead, so a daily alert is sent only when there is something new.

## Pricing

Pay per event: **$0.001 per recall returned** ($1 per 1,000). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Use `maxItems` to cap the cost.

## Honest limits

- NHTSA publishes recalls a few days after it receives them, so the newest recall is usually several days old.
- NHTSA files recalls under the company name (e.g. "Grand Design RV, LLC"). Common brand names are translated for you (Audi, Jeep, Land Rover, Freightliner, Peterbilt, International, Sprinter and others); for a car model, use `keywords`. Spelling does not matter: F150 = F-150, CRV = CR-V, "rear view" = "rearview", "Harley Davidson" = "Harley-Davidson". A keyword with several words, like `brake fluid leak`, also finds "the brake hose may leak brake fluid"; write `"\"brake fluid leak\""` for the exact phrase. Words match from the start of a word, and short words match only as a whole word, so "ram" does not return "frame" and "CX-5" does not return "CX-50".
- `completionRatePct` is filled only after NHTSA publishes quarterly completion reports, so it is usually null for new recalls.
- This is a data service, not legal or safety advice. Always confirm on nhtsa.gov.

## Data source and license

NHTSA "Recalls Data" (dataset 6axg-epim) on https://datahub.transportation.gov, published by the National Highway Traffic Safety Administration. License: Public Domain, U.S. Government work (https://www.usa.gov/government-works). This actor is not affiliated with or endorsed by NHTSA or the U.S. DOT.

## All input fields
| Field | Type | Description |
|---|---|---|
| `since` | string | Earliest date NHTSA received the recall report, format YYYY-MM-DD, e.g. 2026-11-01. Default: 30 days ago. |
| `until` | string | Latest report date, format YYYY-MM-DD, e.g. 2026-11-30. Default: today (no upper limit). |
| `manufacturers` | array | Optional. Part of the manufacturer name, case-insensitive, any match counts, e.g. ["Ford", "Toyota", "Grand Design"]. Brands work too: Chevrolet, Jeep, Ram, Audi or Lexus return the recalls their parent company filed that name the brand; GM and VW return everything the company filed. Default: all. |
| `components` | array | Optional. Part of the NHTSA component name, e.g. ["AIR BAGS", "BRAKES", "STEERING", "FUEL SYSTEM", "ELECTRICAL SYSTEM", "TIRES"]. Default: all. |
| `keywords` | array | Optional. Words searched in the recall subject and defect summary, any entry can match, e.g. ["inflator", "brake fluid leak"]. An entry with several words needs all of them, in any order; put it in double quotes for the exact phrase. Default: none. |
| `recallTypes` | array | Optional. Any of: Vehicle, Equipment, Tire, Child Seat. Default: all four. |
| `doNotDriveOnly` | boolean | true = only recalls where NHTSA tells owners not to drive the vehicle. Default: false. |
| `parkOutsideOnly` | boolean | true = only recalls with fire risk when parked. Default: false. |
| `onlyNew` | boolean | true = skip recalls this actor already returned to you for the same filters (remembered in your named key-value store 'nhtsa-recall-feed-state'). Use with a daily schedule for alerts. Default: false. |
| `includeText` | boolean | true = add defectSummary, consequenceSummary and correctiveAction (about 1.2 KB per item). false = short items (about 0.5 KB). Default: true. |
| `maxItems` | integer | Maximum recalls to return (and pay for), newest first. 1-5000. Default: 100. |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"since":"2026-11-01","manufacturers":["Ford","Toyota"],"maxItems":20}'
```

Python (`pip install "apify-client<3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls").call(run_input={"since": "2026-11-01", "manufacturers": ["Ford", "Toyota"], "maxItems": 20})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

Connect your agent (Claude, Cursor, any MCP client) to this actor through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls
```

One-line example input for an agent (new Ford recalls since Nov 1, compact items, max 20 = max $0.02):

```json
{"since":"2026-11-01","manufacturers":["Ford"],"includeText":false,"maxItems":20}
```

Tips for agents:
- Set `includeText: false` for compact output (drops the long defect/consequence/remedy texts); turn it on only when you need to explain a recall.
- Always set `maxItems` to cap cost.
- A call with no input works (last 30 days, 100 recalls max).
- Errors come back as items with `valid: false` and a plain-English `error`; they are not charged.

You can also find it with the Apify MCP `search-actors` tool ("NHTSA recall feed") or read `https://apify.com/dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls.md`. Runs in seconds with limited permissions.
