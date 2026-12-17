# Phone Number Validator & Formatter (E.164, 240 countries)

Validate and normalize phone numbers in bulk: E.164 and national formats, country and line type. Clean JSON, offline, no API key, built for LLM agents and automations. Pay only for valid numbers. For CRMs, marketers and developers.

**Run it on Apify:** https://apify.com/dealerstealer/phone-number-validator-formatter-e-164-240-countries

## Price
**$0.50 per 1,000** (Valid phone number: $0.0005 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Clean CRM / lead / order exports before import
- Convert everything to E.164 for SMS platforms, Twilio, HubSpot, Salesforce
- Remove duplicates written in different formats
- Split mobile vs. landline vs. toll-free numbers

## Input
| Field | Type | Description |
|---|---|---|
| `phoneNumbers` (required) | array | Phone numbers in any format, e.g. ["(202) 456-1111", "+44 20 7946 0958", "0049 30 901820"]. Up to 100,000 per run. Only valid numbers are charged. |
| `defaultCountry` | string | Two-letter country code (US, GB, DE, UA...) used for numbers written without a + country code. Default: US. UK and USA are accepted. Numbers with + or 00 prefix are detected automatically. |
| `dedupe` | boolean | Numbers that are the same after normalization (e.g. "202.456.1111" and "+1 202 456 1111") are returned once. Duplicates are not charged. Default: true. |
| `onlyValid` | boolean | If true, invalid inputs are left out of the dataset (they are never charged either way). Default: false. |
| `phoneNumbersText` | string | Human-only alternative to phoneNumbers: paste numbers straight from a spreadsheet column, one per line (semicolons also work). Clear the Phone numbers list above if you only want these. API users and AI agents: use phoneNumbers. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~phone-number-validator-formatter-e-164-240-countries/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"phoneNumbers":["(202) 456-1111","+44 20 7946 0958","+380 67 123 4567"],"defaultCountry":"US"}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/phone-number-validator-formatter-e-164-240-countries").call(run_input={"phoneNumbers": ["(202) 456-1111", "+44 20 7946 0958", "+380 67 123 4567"], "defaultCountry": "US"})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/phone-number-validator-formatter-e-164-240-countries').call({"phoneNumbers":["(202) 456-1111","+44 20 7946 0958","+380 67 123 4567"],"defaultCountry":"US"});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/phone-number-validator-formatter-e-164-240-countries` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/phone-number-validator-formatter-e-164-240-countries
