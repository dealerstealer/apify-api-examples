# Email Validator: MX/DNS, Disposable & Typo Check

List of emails → verdict valid/risky/invalid for each, with MX provider, disposable and role-address flags and "did you mean" typo fixes. No emails are sent; duplicates and bad syntax are free.

**Run it on Apify:** https://apify.com/dealerstealer/email-validator-mx-check

## Price
**$0.20 per 1,000** (Email checked: $0.0002 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Marketers cleaning a mailing list before a campaign
- SaaS teams catching typos and disposable addresses at sign-up
- Sales teams keeping CRM contact data deliverable

## Input
| Field | Type | Description |
|---|---|---|
| `emails` | array | Email addresses to check, e.g. ["john.smith@gmail.com", "Jane <jane@company.com>", "mailto:sales@stripe.com"]. Names, angle brackets and mailto: are cleaned automatically. Up to 100,000 per run. Bad syntax, DNS errors and… |
| `dedupe` | boolean | The same address (ignoring upper/lower case) is checked and returned once; repeats are not charged. Default: true. |
| `onlyValid` | boolean | If true, only verdict=valid rows are returned and charged; risky, invalid and unknown rows are left out (and free). Default: false. |
| `datasetId` | string | ID of an Apify dataset (e.g. the output of a lead scraper). Emails are read from the field set in "Email field". Combined with the Emails list. Optional. Pick it from your Apify storages or paste its ID; the run gets read-only… |
| `emailField` | string | Field name that holds the email in each dataset item. Arrays of emails are supported. Default: email. |
| `maxConcurrency` | integer | How many domains are looked up at the same time. Default: 20. One lookup per unique domain per run. |
| `emailsText` | string | Human-only alternative to Emails: paste a spreadsheet column, one email per line (semicolons also work). Clear the Emails list above if you only want these. API users and AI agents: use emails. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~email-validator-mx-check/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"emails":["john.smith@gmail.com","sales@stripe.com","bob@gmial.com","test@mailinator.com"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/email-validator-mx-check").call(run_input={"emails": ["john.smith@gmail.com", "sales@stripe.com", "bob@gmial.com", "test@mailinator.com"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/email-validator-mx-check').call({"emails":["john.smith@gmail.com","sales@stripe.com","bob@gmial.com","test@mailinator.com"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/email-validator-mx-check` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/email-validator-mx-check
