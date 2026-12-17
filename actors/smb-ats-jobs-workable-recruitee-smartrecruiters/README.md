# Workable Jobs Scraper & API + Recruitee, SmartRecruiters

Workable jobs scraper: company names or careers URLs → open jobs from Workable, Recruitee, SmartRecruiters and Personio boards in one schema (title, location, remote, salary, date, apply link). Only-new mode for hiring alerts. $1 per 1,000 jobs.

**Run it on Apify:** https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters

## Price
**$1 per 1,000** (Job returned: $0.001 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Job alerts for a watchlist of target companies (schedule daily with only-new).
- Hiring signals for sales: who is hiring which roles right now.
- Feeding a niche job board with fresh postings straight from employers.

## Input
| Field | Type | Description |
|---|---|---|
| `companies` (required) | array | One per line: a careers URL (apply.workable.com/acme, acme.recruitee.com, jobs.smartrecruiters.com/Acme, acme.jobs.personio.de) or "workable:acme", "recruitee:acme", "smartrecruiters:Acme", "personio:acme". |
| `keywords` | array | Keep jobs whose title or department contains any of these words. Empty = all jobs. |
| `excludeKeywords` | array | Drop jobs whose title contains any of these words, e.g. intern, senior. |
| `locations` | array | Keep jobs whose location or country contains any of these (e.g. Berlin, US, remote). Empty = everywhere. |
| `remoteOnly` | boolean | Keep only jobs marked remote by the employer. |
| `postedWithinDays` | integer | Keep only jobs posted in the last N days. 0 = no limit. |
| `onlyNew` | boolean | Return only jobs not returned in earlier runs with the same state key. Ideal for scheduled alerts. |
| `stateKey` | string | Name of the memory used by only-new mode. Use different keys for different watchlists. |
| `includeDescription` | boolean | Add the plain-text job description where the board provides it. |
| `maxJobs` | integer | Upper limit of jobs returned (and charged) per run. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~smb-ats-jobs-workable-recruitee-smartrecruiters/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["workable:huggingface","smartrecruiters:Visa"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters").call(run_input={"companies": ["workable:huggingface", "smartrecruiters:Visa"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters').call({"companies":["workable:huggingface","smartrecruiters:Visa"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters
