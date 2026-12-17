# NHTSA Recall Feed - New US Vehicle, Tire & Child Seat Recalls

Official NHTSA safety recalls (vehicles, equipment, tires, child seats) by date, manufacturer, component or keyword. onlyNew mode for daily alerts. Clean JSON, no API keys, built for LLM agents. Pay per recall. For dealers, fleets, insurers and repair shops.

**Run it on Apify:** https://apify.com/dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls

## Price
**$1 per 1,000** (Recall delivered: $0.001 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- **Daily recall alerts** for dealers, fleets, insurers, repair shops, parts sellers: schedule it daily with `onlyNew: true` and get only recalls you have not seen yet.
- **Monitoring one brand or component**, e.g. all new Ford recalls, or all air bag inflator recalls.
- **Datasets / research**: every recall since a date, up to 5,000 per run (run again with an earlier `until` for more).

## Input
| Field | Type | Description |
|---|---|---|
| `since` | string | Earliest date NHTSA received the recall report, format YYYY-MM-DD, e.g. 2026-11-01. Default: 30 days ago. |
| `until` | string | Latest report date, format YYYY-MM-DD, e.g. 2026-11-30. Default: today (no upper limit). |
| `manufacturers` | array | Optional. Part of the manufacturer name, case-insensitive, any match counts, e.g. ["Ford", "Toyota", "Grand Design"]. NHTSA names the company that filed the recall (e.g. "Ford Motor Company"), not the car model. Default: all. |
| `components` | array | Optional. Part of the NHTSA component name, e.g. ["AIR BAGS", "BRAKES", "STEERING", "FUEL SYSTEM", "ELECTRICAL SYSTEM", "TIRES"]. Default: all. |
| `keywords` | array | Optional. Words searched in the recall subject and defect summary, any match counts, e.g. ["inflator", "fire"]. Default: none. |
| `recallTypes` | array | Optional. Any of: Vehicle, Equipment, Tire, Child Seat. Default: all four. |
| `doNotDriveOnly` | boolean | true = only recalls where NHTSA tells owners not to drive the vehicle. Default: false. |
| `parkOutsideOnly` | boolean | true = only recalls with fire risk when parked. Default: false. |
| `onlyNew` | boolean | true = skip recalls this actor already returned to you for the same filters (remembered in your named key-value store 'nhtsa-recall-feed-state'). Use with a daily schedule for alerts. Default: false. |
| `includeText` | boolean | true = add defectSummary, consequenceSummary and correctiveAction (about 1.2 KB per item). false = short items (about 0.5 KB). Default: true. |
| `maxItems` | integer | Maximum recalls to return (and pay for), newest first. 1-5000. Default: 100. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"since":"2026-11-01","manufacturers":["Ford","Toyota"],"maxItems":20}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls").call(run_input={"since": "2026-11-01", "manufacturers": ["Ford", "Toyota"], "maxItems": 20})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls').call({"since":"2026-11-01","manufacturers":["Ford","Toyota"],"maxItems":20});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls
