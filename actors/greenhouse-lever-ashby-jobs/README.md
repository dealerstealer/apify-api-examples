# Greenhouse Jobs Scraper + Lever & Ashby (only new jobs, no login)

**Run it on Apify:** https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs  
**Price:** $0.00129 per job posting ($1.29 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

Greenhouse jobs scraper that also reads Lever and Ashby career boards. Give company career-board URLs (or short tokens like `greenhouse:gitlab`) and get every open job as clean JSON: title, department, location, remote flag, posted date, salary when the company publishes it, and the apply link. Data comes from the three vendors' own public job-board APIs - no login, no API key, no proxy, no HTML scraping.

**Price: $1.29 per 1,000 jobs ($0.00129 per job).** Unknown boards and errors are free.

## What you can use it for
- Daily new-job alerts for a list of target companies (only-new mode returns each job once)
- Job boards and aggregators: one schema for three applicant tracking systems
- Recruiting and sales signals: which companies are hiring for which roles
- Feeding fresh job postings to AI agents

## Input
| Field | Notes |
|---|---|
| `boards` | Career URLs or `ats:token`: `https://boards.greenhouse.io/gitlab`, `https://jobs.lever.co/netflix`, `https://jobs.ashbyhq.com/openai`, `lever:netflix` (required) |
| `onlyNew` | Default `true`: the first run saves a baseline and returns all matching jobs; each later run returns only jobs not seen before |
| `titleContains` | Keep jobs whose title contains any of these words |
| `locationContains` | Keep jobs whose location contains any of these words |
| `remoteOnly` | Only jobs marked remote |
| `maxJobsPerBoard` | Default 1000 |

Example input:
```json
{ "boards": ["https://boards.greenhouse.io/gitlab", "lever:netflix", "ashby:openai"], "titleContains": ["engineer"], "remoteOnly": true, "onlyNew": true }
```

## Output
One row per job (values below are an illustration of the shape):
```json
{
  "ats": "ashby",
  "company": "openai",
  "id": "a1b2c3d4-0000-0000-0000-000000000000",
  "title": "Software Engineer, Backend",
  "location": "San Francisco",
  "department": "Engineering",
  "remote": false,
  "url": "https://jobs.ashbyhq.com/openai/a1b2c3d4-0000-0000-0000-000000000000",
  "postedAt": "2026-12-01T17:20:11.000Z",
  "salary": { "min": 200000, "max": 300000, "currency": "USD", "interval": "1 YEAR" },
  "isNew": true
}
```
`salary` is filled only when the company publishes it (on Greenhouse it can be a text value); `isNew` is `null` on the first run for a board, when the baseline is saved. Rows with `valid: false` explain a free error, for example a board that was not found.

## How only-new mode works
The list of open job IDs per board is kept in the named key-value store `ats-jobs-seen` in your Apify account. Schedule the actor daily and each run returns - and charges for - only the jobs posted since the previous run. Set `onlyNew` to `false` to get the full list every time.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~greenhouse-lever-ashby-jobs/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"boards":["greenhouse:gitlab"],"onlyNew":false,"maxJobsPerBoard":50}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/greenhouse-lever-ashby-jobs").call(run_input={"boards": ["greenhouse:gitlab"], "onlyNew": False, "maxJobsPerBoard": 50})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/greenhouse-lever-ashby-jobs').call({"boards":["https://boards.greenhouse.io/gitlab","lever:netflix","ashby:openai"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP
Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`, actor `dealerstealer/greenhouse-lever-ashby-jobs`). Tool hint for the agent: "Call this to list open jobs of a company that uses Greenhouse, Lever or Ashby. Input: `boards` (career-board URLs or ats:token). Returns one JSON item per job with title, location, remote flag, posted date and apply URL."

## Pricing
$0.00129 per job returned ($1.29 per 1,000), plus Apify's standard start event ($0.00005 per run). Boards that are not found and errors are free.
