# Federal Register Watch - New US Rules & Notices by Keyword

Track new US Federal Register rules, proposed rules and notices by keyword, agency or CFR part, with comment deadline and effective date. Clean JSON, no API keys, built for LLM agents and automations. Pay per new document. For compliance teams, lawyers and importers.

**Run it on Apify:** https://apify.com/dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword

## Price
**$1 per 1,000** (New document delivered: $0.001 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- **Compliance and legal teams**: new rules and proposed rules for your industry (e.g. `PFAS`, `lithium battery`, `49 CFR 571`).
- **Comment deadlines**: `daysLeftToComment` and `openForComment` for every proposed rule, plus the regulations.gov comment link.
- **Trade associations, lobbyists, consultants**: one watch per client, each with its own `watchName`.
- **AI agents**: compact items (`includeAbstract: false`), errors as data, cents per call.

## Input
| Field | Type | Description |
|---|---|---|
| `keywords` | array | Words or phrases searched in the full text of Federal Register documents; any match counts (OR). Phrases with spaces are searched as exact phrases, e.g. ["safety", "PFAS", "lithium battery", "autonomous vehicle"]. Max 20. Give… |
| `matchIn` | string | anywhere (default) = full-text search, may include documents that mention the word once deep inside. titleOrAbstract = keep only documents whose title, action line or summary contains the keyword (plurals count). Use… |
| `agencies` | array | Optional. Agency slugs or full names as used on federalregister.gov/agencies, e.g. ["environmental-protection-agency", "National Highway Traffic Safety Administration"]. Any match counts. Default: all agencies. |
| `documentTypes` | array | Optional. Any of RULE (final rule), PRORULE (proposed rule), NOTICE, PRESDOCU (presidential document), e.g. ["RULE", "PRORULE"]. Default: all types. |
| `cfrTitle` | integer | Optional. Code of Federal Regulations title the document changes, e.g. 49 (Transportation) or 40 (Environment). |
| `cfrPart` | string | Optional, needs cfrTitle. CFR part number, e.g. 571 (motor vehicle safety standards with cfrTitle 49). |
| `significantOnly` | boolean | Only documents marked significant under Executive Order 12866. Default: false. |
| `openForCommentOnly` | boolean | Only documents whose comment period is still open today. Default: false. |
| `onlyNew` | boolean | true (default): remembers what was already delivered for these same filters (in a named key-value store in your account) and returns only new documents; schedule it daily for alerts. false: return everything since `since` every… |
| `watchName` | string | Optional name for the onlyNew memory, e.g. "pfas-alerts". Use it to keep the memory when you later change filters. Default: derived from the filters. |
| `since` | string | Earliest publication date, YYYY-MM-DD, e.g. 2026-11-01. Default: 7 days ago. With onlyNew, later runs automatically start 3 days before the previous run. |
| `includeAbstract` | boolean | Include the official summary paragraph. Set false for compact output (AI agents). Default: true. |
| `maxItems` | integer | Maximum documents per run (caps the cost: 100 = max $0.10). Default: 100. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~federal-register-watch-new-us-rules-notices-by-keyword/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["safety"],"maxItems":10}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword").call(run_input={"keywords": ["safety"], "maxItems": 10})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword').call({"keywords":["safety"],"maxItems":10});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword
