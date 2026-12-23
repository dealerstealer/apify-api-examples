# SEO Audit Tool: On-Page Score, Fixes & AI Readiness, $2/1K

SEO audit for any page or small site: 0–100 SEO score, prioritized issues with fixes (title, meta, H1, canonical, noindex, schema, images, speed), plus AI-readiness: which AI crawlers (GPTBot, ClaudeBot, PerplexityBot) robots.txt blocks, llms.txt, sitemap. $2 per 1,000 pages.

**Run it on Apify:** https://apify.com/dealerstealer/seo-audit-on-page-ai-readiness-checker-api

## Price
**$2 per 1,000** (Page audited: $0.002 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- SEO agencies and freelancers: fast audits for prospects and monthly client reports
- Site owners and marketers: check pages before and after a release
- Lead generation: score a list of prospect websites and pitch the ones with a low score
- AI agents: "audit this page and tell me what to fix"

## Input
| Field | Type | Description |
|---|---|---|
| `urls` (required) | array | Pages to audit, one per line. Domain names without https:// work too. |
| `crawlPages` | integer | 0 = audit only the URLs above. Set e.g. 20 to also audit up to 20 internal pages linked from each start URL — a quick mini site audit. |
| `includeAiChecks` | boolean | Check which AI crawlers robots.txt blocks (GPTBot, ClaudeBot, PerplexityBot, Google-Extended and more), whether /llms.txt exists, and compute an AI-readiness score. Same price. |
| `onlyPagesWithIssues` | boolean | Skip (and do not charge) pages that have no critical issues or warnings. |
| `maxConcurrency` | integer | How many pages are checked at the same time. |
| `failIfEmpty` | boolean | Mark the run as failed when no page could be audited. Useful for monitoring. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~seo-audit-on-page-ai-readiness-checker-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://apify.com","https://example.com"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/seo-audit-on-page-ai-readiness-checker-api").call(run_input={"urls": ["https://apify.com", "https://example.com"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/seo-audit-on-page-ai-readiness-checker-api').call({"urls":["https://apify.com","https://example.com"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/seo-audit-on-page-ai-readiness-checker-api` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/seo-audit-on-page-ai-readiness-checker-api
