# Hail & Storm History by Address and Date (NOAA)

Was there hail, a tornado or strong wind near this US address or ZIP on this date? Official NOAA Storm Events data with event size, distance and source. For car dealers, insurers and roofers.

**Run it on Apify:** https://apify.com/dealerstealer/hail-storm-history-by-address-and-date-noaa

## Price
**$5 per 1,000** (Location checked: $0.005 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Car dealers and buyers checking whether a vehicle location was hit by hail
- Insurance adjusters verifying the storm date on a claim
- Roofers and contractors finding addresses with recent hail or wind damage

## Input
| Field | Type | Description |
|---|---|---|
| `locations` (required) | array | Up to 1,000 US locations. Each item is a string (street address with city/state or ZIP, a 5-digit ZIP (2134 from Excel is read as 02134), or "lat,lon") or an object {"address"\|"zip"\|"lat"+"lon", optional "label", "startDate",… |
| `startDate` | string | First day to check, YYYY-MM-DD (1996-01-01 or later). Default: 3 years before endDate, but not earlier than 1996-01-01. Example: 2024-01-01 |
| `endDate` | string | Last day to check, YYYY-MM-DD or "today". Default: today. Note: NOAA publishes with a delay of about 2-4 months; the answer says up to which date data exists (dataThrough). |
| `radiusMiles` | number | Count events within this many miles of the location (0.1-100). Tornado and wind tracks count by their closest point. Default: 10. |
| `eventTypes` | array | NOAA event types to include, e.g. Hail, Thunderstorm Wind (or "wind"), Tornado, Flash Flood, Flood, Hurricane, Tropical Storm, Lightning, Heavy Rain, High Wind, Wildfire, or "all" (all land types). Default: ["Hail"]. |
| `minHailInches` | number | Ignore hail smaller than this. 1 = quarter (can dent cars), 1.75 = golf ball, 2.75 = baseball. Default: 0 (all hail). |
| `maxEvents` | integer | How many events (newest first) to list in each result; totals are always complete. 0 = summary only. Default: 25. |
| `includeNarrative` | boolean | Add NOAA's text description (max 400 characters) to each event. Default: false (keeps output small). |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~hail-storm-history-by-address-and-date-noaa/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"locations":["1437 Bannock St, Denver, CO 80202","75201"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/hail-storm-history-by-address-and-date-noaa").call(run_input={"locations": ["1437 Bannock St, Denver, CO 80202", "75201"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/hail-storm-history-by-address-and-date-noaa').call({"locations":["1437 Bannock St, Denver, CO 80202","75201"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/hail-storm-history-by-address-and-date-noaa` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/hail-storm-history-by-address-and-date-noaa
