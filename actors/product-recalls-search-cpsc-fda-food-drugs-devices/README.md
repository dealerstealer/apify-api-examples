# Product Recalls Search: CPSC + FDA (Food, Drugs, Devices)

**Run it on Apify:** https://apify.com/dealerstealer/product-recalls-search-cpsc-fda-food-drugs-devices  
**Price:** $0.002 per recall record ($2.00 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

Call this to check a product name, brand, UPC or model number against official US recalls (CPSC + FDA food/drug/device). $0.002 per recall found; no match = free.

**Input:** product/brand words, UPCs, model numbers and/or a date range. **Output:** one JSON item per recall, same fields every time, ISO dates, null instead of missing. **Cost:** $0.002 per recall record; searches with no match, duplicates and invalid inputs are free.

| field | meaning |
|---|---|
| `valid` | `true` = recall record; `false` = an input we skipped or a source that was unavailable (see `error`, `source`), not charged |
| `source` | `CPSC`, `FDA food`, `FDA drug` or `FDA device` |
| `date` | recall date (CPSC) or recall initiation date (FDA), `YYYY-MM-DD` |
| `product` | product name / description |
| `company` | manufacturer, importer or recalling firm |
| `hazard` | the hazard (CPSC) or reason for recall (FDA) |
| `remedy` | what consumers should do (CPSC only; FDA reports have no remedy field, so it is `null`) |
| `url` | link to the official record |

Extra fields (always present, `null` or `[]` when the source lacks them): `recallId`, `reportDate`, `title`, `description` (CPSC full text, often lists model numbers and UPCs), `classification` (FDA Class I/II/III), `status`, `units`, `models`, `upcs`, `retailers`, `injuries`, `codeInfo` (FDA lot codes), `distribution`, `country`, `voluntaryMandated`, `matchedInput` (which of your inputs found it), `matchType` (`phrase` or `all words`, for queries), `error`.

## Who it is for
- **Resellers and marketplace sellers** — check a list of products or brands before you list them.
- **Retail and compliance teams** — monitor your brands or categories on a schedule with a date range.
- **Researchers and journalists** — pull all recalls in a period across both agencies.
- **AI agents** — a quick, cheap safety check before recommending or buying a product.

## Input
```json
{
  "queries": ["baby stroller", "peanut butter", "Fisher-Price"],
  "upcs": ["041220123456"],
  "models": ["JJ0212"],
  "dateFrom": "2025-01-01",
  "dateTo": "2026-12-01",
  "sources": ["cpsc", "fda-food", "fda-drug", "fda-device"],
  "maxResultsPerSearch": 10,
  "maxResults": 20,
  "includeDescription": true
}
```
- Give at least one of `queries`, `upcs`, `models`, or a date range. Each entry is one search across the chosen sources. The two sample searches of the form are ignored when you fill in `upcs` or `models`.
- Only a date range (no words) = all recalls in that period (raise `maxResults`).
- A product/brand word is matched against CPSC recall titles, product names, manufacturers, importers and distributors, and against FDA product descriptions and recalling firms.
- Spelling variants are found for you: `Fisher Price` = `Fisher-Price`, `Trader Joes` = `Trader Joe's`, `air-fryer` = `air fryer`, `Nestlé` = `Nestle`, `strollers` = `stroller`. Only whole words count: `ring` does not return "String Lights".
- **Brand + product works:** `"Peloton treadmill"` or `"Fisher-Price swing"` finds recalls that contain all the words in the title, product or company name, in any order. Records with your exact words next to each other come first (`matchType: "phrase"`), the others follow (`matchType: "all words"`). FDA product texts are long, so there words that stand apart are tried only when the exact words find nothing.
- If nothing has all the words, the free answer row says how many CPSC recalls exist for the main word alone. The hazard is not searched: `"salmonella cheese"` looks for a product, use `"cheese"` and read `hazard`.
- Defaults are small on purpose (10 per search and source, 20 in total). Raise them for bulk checks. `maxResults` is shared between your searches, so one product with many recalls does not leave the others unchecked. A search that did not run is listed as "Not checked", and the last line of the run says when more recalls exist than you received.
- `includeDescription: false` drops the long CPSC description text (about 3x smaller output).
- `sources` empty = all four. Simple aliases work (`food`, `FDA drug`, `devices`). An unknown source (e.g. `nhtsa`) is returned as a `valid: false` item and is never widened to other sources; if no given source is known, the run returns a bad-input error and charges nothing.
- Dates must be real calendar dates (`2026-02-30` is rejected). A wrong `openFdaApiKey` gives a clear `valid: false` item for the FDA sources instead of a generic outage message.

## Example output
One recall record (illustrative values). Rows with `valid: false` carry an `error` text and are never charged.
```json
{
  "valid": true,
  "source": "CPSC",
  "recallId": "25-123",
  "date": "2025-03-14",
  "product": "Example Brand Compact Baby Stroller",
  "title": "Example Brand Recalls Baby Strollers Due to Fall Hazard",
  "company": "Example Brand Inc.",
  "hazard": "The stroller frame can collapse while in use, posing a fall hazard.",
  "remedy": "Stop using the stroller and contact the company for a free repair kit.",
  "classification": null,
  "status": null,
  "units": "About 12,000",
  "models": ["ST-100"],
  "upcs": ["041220123456"],
  "retailers": ["Example Store"],
  "url": "https://www.cpsc.gov/Recalls/2025/example"
}
```

## Pricing — pay only for results
**$0.002 per recall record delivered.** You are **not** charged for:
- searches that find nothing,
- a source that is temporarily down (you get a `valid: false` item naming that source, so a gap is never mistaken for "no recalls"),
- the same recall found by two of your inputs (delivered once),
- invalid input (returned as a `valid: false` item with a plain `error`; the run still succeeds).

`maxResults` is a hard cost cap (default 20 records = $0.04 max). The run also stops at your maximum-charge-per-run limit. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies.

## All input fields
| Field | Type | Description |
|---|---|---|
| `queries` | array | Give at least one of: queries, upcs, models, or a date range (dateFrom/dateTo). Words to match in recall titles, product names and company names, 2-120 characters each. Each entry is one search. Example: ["baby stroller", "peanut… |
| `upcs` | array | Optional. UPC codes, 6-14 digits (spaces/dashes are removed). Example: ["041220123456"]. CPSC lists UPCs for some recalls (also searched in the recall text); for FDA the code is searched in product text and lot/code info. Invalid… |
| `models` | array | Optional. Model or lot numbers, 2-120 characters. Example: ["JJ0212"]. Searched in CPSC model fields and recall text, and in FDA code info and product text. |
| `dateFrom` | string | Optional. YYYY-MM-DD, or words such as "last month" (30 days back), "last 90 days", "2025", "Dec 1, 2025". A date that can be read two ways, such as 03/04/2025, is refused for free. CPSC: recall date; FDA: report date. With no queries/upcs/models, a date range alone returns all recalls in that period. |
| `dateTo` | string | Optional. YYYY-MM-DD, "yesterday" or a year such as "2025" (its last day). Default: today. |
| `sources` | array | Optional. Any of "cpsc", "fda-food", "fda-drug", "fda-device". Default (empty): all four. Unknown names come back as valid:false items (not charged); if none is known the run returns a bad-input error. |
| `maxResultsPerSearch` | integer | Optional. How many newest recalls to return for each search from each source. Default 10, max 500. |
| `maxResults` | integer | Optional. Hard cap on recall records in the whole run, so also the cost cap: 20 records = $0.04 max. Default 20, max 5000. Raise it for date-range or bulk checks. |
| `includeDescription` | boolean | Optional. CPSC recall descriptions are long (they often list model numbers and UPCs). Set false to return description:null and keep output small. Default true. |
| `openFdaApiKey` | string | Optional. Free key from open.fda.gov. Without it openFDA allows 1,000 requests/day per IP; with it 120,000/day. |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~product-recalls-search-cpsc-fda-food-drugs-devices/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["baby stroller"],"maxResults":5}'
```

Python (`pip install "apify-client<3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/product-recalls-search-cpsc-fda-food-drugs-devices").call(run_input={"queries": ["baby stroller"], "maxResults": 5})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.
Add it to any MCP client (Claude, Cursor, etc.) through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/product-recalls-search-cpsc-fda-food-drugs-devices
```

Example call input:
```json
{ "queries": ["peanut butter"], "maxResults": 10, "includeDescription": false }
```

The Actor runs with limited permissions, needs no setup or API key, finishes in a few seconds, and returns errors as data instead of failing.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.002 per recall record) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~product-recalls-search-cpsc-fda-food-drugs-devices/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["baby stroller","peanut butter"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Honest limits
- Matching is by **text**, as provided by the agencies. A word match is not proof that your exact item is affected — always open the `url` and compare model, lot and dates.
- CPSC often lists model numbers and UPCs only inside the recall description; the Actor searches both the structured fields and the description.
- UPCs are listed by CPSC for only some recalls; FDA has no UPC field, so UPC search on FDA looks inside product text and lot codes. All common ways to write a code are found (`028000344085`, `0 28000-34408 5`, `28000-34408`). No match for a UPC does not prove that the product was never recalled: search the brand too.
- FDA enforcement reports appear some days or weeks after a recall starts. The date range filters FDA records by **report date** (`reportDate`), while `date` shows when the recall began, so an FDA `date` can be earlier than `dateFrom`.
- Not covered: vehicles, tires and child car seats (NHTSA), and meat, poultry and egg products (USDA). No result here says nothing about those.
- openFDA without an API key allows 1,000 requests per day per IP. For large or frequent runs, paste your own free key from open.fda.gov in `openFdaApiKey`.

## Data sources
- U.S. Consumer Product Safety Commission — Recalls REST API (saferproducts.gov).
- U.S. Food and Drug Administration — openFDA enforcement reports (food, drug, device).

Both are U.S. government open data in the public domain. This Actor is **not affiliated with or endorsed by CPSC or FDA**. Do not rely on openFDA for medical decisions; it is not a substitute for the official notices.

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/product-recalls-search-cpsc-fda-food-drugs-devices').call({ queries: ['Fisher Price'], maxResults: 20 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
