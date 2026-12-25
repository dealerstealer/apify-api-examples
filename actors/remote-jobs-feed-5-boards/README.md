# Remote Jobs Scraper: RemoteOK, Remotive, Jobicy — $0.80/1K

**Run it on Apify:** https://apify.com/dealerstealer/remote-jobs-feed-5-boards  
**Price:** $0.0008 per remote job returned ($0.80 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

Keywords → deduplicated remote jobs from Remotive, RemoteOK, Jobicy and Arbeitnow official APIs, with salary, eligible countries, posted date and apply link. Use it for remote job alerts or a job board; only-new mode returns each job once.

**Price: $0.80 per 1,000 jobs ($0.0008 per job returned).** Errors and filtered-out items are free.

**How many jobs:** about 220 unique jobs per full run (24 December 2026). The boards publish their latest jobs, so schedule it daily with `onlyNew` to build up a full feed.

## What you can use it for
- Daily remote-job alerts by skill (schedule with only-new).
- Feeding a remote job board or newsletter.
- Salary research across remote roles.

## Input
- `keywords` — Keep jobs whose title, tags or category contain any of these, e.g. python, designer. Empty = all remote jobs.
- `excludeKeywords` — Drop jobs whose title or company contains any of these.
- `boards` — Which boards to read. Empty = all four.
- `worldwideOnly` — Keep only jobs open to candidates anywhere.
- `eligibleFrom` — Keep worldwide jobs plus jobs whose location restriction mentions any of these, e.g. Germany, Europe, USA.
- `salaryOnly` — Keep only jobs that publish a salary.
- `minSalaryUsd` — Keep jobs whose published USD salary reaches this amount. 0 = no limit.
- `postedWithinDays` — Keep only jobs posted in the last N days. 0 = no limit.
- `onlyNew` — Return only jobs not returned before under the same state key. Ideal for daily alerts.
- `stateKey` — Name of the memory used by only-new mode.
- `includeDescription` — Add the plain-text job description.
- `maxJobs` — Upper limit of jobs returned (and charged) per run.

Example input:
```json
{
  "keywords": [
    "python"
  ],
  "eligibleFrom": [
    "Europe"
  ],
  "onlyNew": true
}
```

## Output
One dataset row per item. Example:
```json
{
  "board": "remotive",
  "boardJobId": "1987654",
  "title": "Senior Python Developer",
  "company": "Acme",
  "category": "Software Development",
  "jobType": "full_time",
  "eligibleLocations": "Europe",
  "salary": {
    "min": 90000,
    "max": 120000,
    "currency": "USD",
    "text": "$90k - $120k"
  },
  "postedAt": "2026-12-12T09:00:00.000Z",
  "url": "https://remotive.com/remote-jobs/software-dev/senior-python-developer-1987654",
  "alsoOn": [
    "jobicy"
  ],
  "isNew": true
}
```
Rows with `"valid": false` explain an error (bad input, source unreachable). They are never charged.

## Pricing
Pay per event: **$0.0008 per remote job returned** ($0.80 per 1,000). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Errors and filtered-out items are free.

## All input fields
| Field | Type | Description |
|---|---|---|
| `keywords` | array | Keep jobs whose title, tags or category contain any of these, e.g. python, designer. Empty = all remote jobs. |
| `excludeKeywords` | array | Drop jobs whose title or company contains any of these. |
| `boards` | array | Which boards to read. Empty = all four. |
| `worldwideOnly` | boolean | Keep only jobs open to candidates anywhere. |
| `eligibleFrom` | array | Keep worldwide jobs plus jobs whose location restriction mentions any of these, e.g. Germany, Europe, USA. |
| `salaryOnly` | boolean | Keep only jobs that publish a salary. |
| `minSalaryUsd` | integer | Keep jobs whose published USD salary reaches this amount. 0 = no limit. |
| `postedWithinDays` | integer | Keep only jobs posted in the last N days. 0 = no limit. |
| `onlyNew` | boolean | Return only jobs not returned before under the same state key. Ideal for daily alerts. |
| `stateKey` | string | Name of the memory used by only-new mode. |
| `includeDescription` | boolean | Add the plain-text job description. |
| `maxJobs` | integer | Upper limit of jobs returned (and charged) per run. |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~remote-jobs-feed-5-boards/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["developer"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/remote-jobs-feed-5-boards").call(run_input={"keywords": ["developer"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/remote-jobs-feed-5-boards').call({"keywords":["developer"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP
This Actor works as a tool in any MCP client (Claude, Cursor, ChatGPT) through the Apify MCP server: `https://mcp.apify.com?tools=dealerstealer/remote-jobs-feed-5-boards`.
- **When to use:** for remote job alerts or a job board; only-new mode returns each job once.
- **Input → output:** Keywords → deduplicated remote jobs from Remotive, RemoteOK, Jobicy and Arbeitnow official APIs, with salary, eligible countries, posted date and apply link.
- Keep `maxJobs` small in agent calls; every row is flat JSON that fits well in a context window.
- Each row links to the original board posting; please keep that link when you republish jobs (the boards ask for attribution).

## Data source
Official public endpoints only, no login, no CAPTCHA solving, no personal contact data.
