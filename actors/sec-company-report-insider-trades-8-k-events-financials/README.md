# SEC Company Report: Insider Trades, 8-K Events, Financials

One clean report per ticker or CIK from SEC EDGAR: recent Form 4 insider trades, 8-K events in plain words, key financials (revenue, net income, cash, debt, TTM). Clean JSON, no third-party API keys, built for LLM agents. Bad tickers are free. For investors and analysts.

**Run it on Apify:** https://apify.com/dealerstealer/sec-company-report-insider-trades-8-k-events-financials

## Price
**$15 per 1,000** (Company report: $0.015 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Investors and traders who want a fast "what's going on with this company" snapshot.
- Analysts building watchlists or screeners on insider buying and material events.
- Developers and AI agents that need structured SEC data without dealing with EDGAR formats.

## Example output (real run, 15 Dec 2026, shortened)

```json
{
  "input": "AAPL", "valid": true, "cik": "0000320193", "name": "Apple Inc.",
  "insiderTrades": {
    "form4FilingsChecked": 3,
    "openMarketSales": { "count": 4, "shares": 114796, "value": 40491917 },
    "transactions": [ { "filed": "2026-11-30", "roles": ["COO"], "code": "S", "meaning": "Open-market sale",
      "shares": 55000, "pricePerShare": 349.38, "value": 19215900 } ]
  },
  "events8K": [ { "filed": "2026-11-02", "items": [ { "code": "2.02", "meaning": "Quarterly/annual results (earnings release)" } ] } ],
  "financials": { "mode": "quarterly", "periods": [ { "periodEnd": "2026-09-26", "revenue": 114477000000,
    "netIncome": 30711000000, "cash": 36305000000, "debt": 78114000000 } ] }
}
```

## Input
| Field | Type | Description |
|---|---|---|
| `companies` (required) | array | Required. US-listed tickers or SEC CIK numbers, one per entry. Examples: "AAPL", "BRK.B", "320193", "CIK0000320193". Up to 500 per run; duplicates removed. Unknown tickers/CIKs return valid:false and are not charged. |
| `includeInsiders` | boolean | Include recent insider trades parsed from Form 4 filings (who, role, buy/sell code, shares, price, value). Default: true. Set false for a smaller, faster output. |
| `maxInsiderFilings` | integer | How many of the most recent Form 4 filings to parse per company. Integer 0-40, e.g. 10. Default: 10. |
| `includeEvents` | boolean | Include recent 8-K material-event filings with each item code explained in plain English (e.g. 5.02 = executive change). Default: true. |
| `maxEvents` | integer | How many recent 8-K filings to list per company. Integer 0-50, e.g. 10. Default: 10. |
| `includeFinancials` | boolean | Include revenue, net income, cash, debt and shares outstanding from SEC XBRL company facts, plus trailing-12-month totals. Default: true. |
| `periods` | integer | How many latest quarters (or years, for annual-only foreign filers) to return. Integer 1-8, e.g. 4. Default: 4. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sec-company-report-insider-trades-8-k-events-financials/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["AAPL"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/sec-company-report-insider-trades-8-k-events-financials").call(run_input={"companies": ["AAPL"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/sec-company-report-insider-trades-8-k-events-financials').call({"companies":["AAPL"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/sec-company-report-insider-trades-8-k-events-financials` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/sec-company-report-insider-trades-8-k-events-financials
