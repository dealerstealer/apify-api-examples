# Car Shipping Cost Estimator (US, ZIP to ZIP)

Estimate auto transport cost and transit days between US ZIP codes or cities: road miles, price range, open or enclosed trailer, inoperable vehicles. Honest estimate, not a quote. Clean JSON, no API keys, built for LLM agents. For dealers, brokers and buyers.

**Run it on Apify:** https://apify.com/dealerstealer/car-shipping-cost-estimator-us-zip-to-zip

## Price
**$10 per 1,000** (Shipping estimate: $0.01 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Car dealers and auction buyers budgeting transport before they bid
- Auto transport brokers who need an instant ballpark figure
- Online car buyers, relocation tools and AI agents comparing delivery cost

## Input
| Field | Type | Description |
|---|---|---|
| `routes` (required) | array | List of routes to estimate, max 1000. Each item: {"from": ZIP or "City, ST", "to": ZIP or "City, ST"} plus optional vehicleType, trailer, running, shipDate that override the defaults below. Example:… |
| `vehicleType` | string | Used for routes that do not set their own. One of: sedan, suv, pickup, van. Example: "suv". Default: "sedan". |
| `trailer` | string | "open" (standard car hauler) or "enclosed" (covered, about 21-39% more). Example: "enclosed". Default: "open". |
| `running` | boolean | true = the car runs and drives. false = inoperable, needs a winch (adds about $150-$350). Example: false. Default: true. |
| `shipDate` | string | ISO date YYYY-MM-DD, e.g. "2027-01-15". Only used for the seasonal adjustment (summer peak, Florida snowbird lanes). Default: empty = no seasonal adjustment. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~car-shipping-cost-estimator-us-zip-to-zip/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"routes":[{"from":"29418","to":"07102"}]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/car-shipping-cost-estimator-us-zip-to-zip").call(run_input={"routes": [{"from": "29418", "to": "07102"}]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/car-shipping-cost-estimator-us-zip-to-zip').call({"routes":[{"from":"29418","to":"07102"}]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/car-shipping-cost-estimator-us-zip-to-zip` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/car-shipping-cost-estimator-us-zip-to-zip
