# Business Days & Public Holidays Calculator (200+ Countries)

Add or count business days, check if a date is a working day, list public holidays for 200+ countries. Clean JSON, no API key, fast, built for LLM agents and automations. Errors are free. For logistics, payroll and scheduling tools.

**Run it on Apify:** https://apify.com/dealerstealer/business-days-public-holidays-calculator-200-countries

## Price
**$0.50 per 1,000** (Calculation: $0.0005 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Logistics and e-commerce teams calculating delivery and dispatch dates
- Payroll, HR and finance tools working out due dates and working days
- Scheduling apps and AI agents that must know whether a date is a working day in a country

## Input
| Field | Type | Description |
|---|---|---|
| `requests` (required) | array | List of calculations, one JSON object each (max 10,000 per run). Field "operation" is one of: addBusinessDays {date, days} (days can be negative); businessDaysBetween {startDate, endDate, includeStartDate?}; isBusinessDay {date};… |
| `country` | string | ISO 3166-1 alpha-2 code used when a request has no "country", e.g. US, GB, DE, FR, CA, AU, UA. "US-CA" style (country-region) also works. Default: US. |
| `region` | string | Optional state/region code for regional holidays, e.g. CA or TX (US), BY (Germany), ENG or SCT (UK), ON (Canada). Leave empty for national holidays only. An unknown code returns the list of valid ones. |
| `holidayTypes` | array | Which holiday types make a day non-working. Values: public, bank, school, optional, observance. Default: ["public"]. Add "bank" for banking/settlement calendars. |
| `weekend` | array | Optional. Day names that are weekend, e.g. ["sat","sun"] or ["fri","sat"]. Default: the country's usual weekend (Sat+Sun; Fri+Sat for SA, IL, EG, KW, QA, BH, OM, JO, etc.; Fri for IR). |
| `includeStartDate` | boolean | Default false: counts business days after startDate up to and including endDate (deadline style). true: counts both ends, like Excel NETWORKDAYS. |
| `countPartialDayHolidays` | boolean | Some holidays start at noon (half days). Default false: they stay business days but are reported in "holidays". |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~business-days-public-holidays-calculator-200-countries/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"requests":[{"operation":"addBusinessDays","country":"US","date":"2026-12-24","days":5}]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/business-days-public-holidays-calculator-200-countries").call(run_input={"requests": [{"operation": "addBusinessDays", "country": "US", "date": "2026-12-24", "days": 5}]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/business-days-public-holidays-calculator-200-countries').call({"requests":[{"operation":"addBusinessDays","country":"US","date":"2026-12-24","days":5}]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/business-days-public-holidays-calculator-200-countries` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/business-days-public-holidays-calculator-200-countries
