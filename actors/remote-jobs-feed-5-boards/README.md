# Remote Jobs Scraper with a country filter

**Actor:** https://apify.com/dealerstealer/remote-jobs-feed-5-boards

Remote jobs from **2,800+ company career pages** (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio) and four job boards (Remotive, RemoteOK, Jobicy, Arbeitnow), one row per job. Each row says **who may apply**: worldwide, or which countries and regions, with the sentence the employer wrote.

**You get:** title, company, eligible countries, pay in USD per year, posting date, job link, description.
**Price: $0.80 per 1,000 jobs ($0.0008 per job).** Errors, duplicates and jobs removed by your filters are free.

## Why the country filter matters
"Remote" often means "remote in the US". Type the country you live in and get only jobs you can apply to:
- `Germany` keeps worldwide jobs, jobs open to Germany, and jobs open to Europe, EMEA, the EU or DACH.
- The location field is read first ("US Only", "EMEA", "Remote - Poland"), then the job text ("must be based in...", "authorized to work in..."), then the title.
- A job that names no place is marked `unclear`. With a place filter on, it is left out unless you set `includeUnclear`.

## How much it finds
Measured on 26 December 2026:
- All sources, last 14 days: about 120,000 open jobs read, about 2,700 of them remote and unique, under 3 minutes.
- "software engineer" or "data engineer" open to Germany: about 70 jobs, 2 minutes.
- The four job boards alone, without career pages: about 200 jobs in 3 seconds.

## Who uses it
- **Job seekers and career coaches:** a daily alert for one country and one minimum pay.
- **Job boards and newsletters:** a feed without duplicates, with links to the employer's own page.
- **Recruiters and sales teams:** see which companies hire remotely, and where.
- **Salary research:** hourly, monthly and foreign pay converted to USD per year.

## Input
```json
{
  "keywords": ["software engineer", "data engineer"],
  "eligibleFrom": ["Germany"],
  "minSalaryUsd": 80000,
  "onlyNew": true,
  "stateKey": "germany-engineers"
}
```

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Keep jobs whose title has all words of any line: "data engineer" also finds "Senior Data Engineer". Board tags count too. "java" does not match "JavaScript". Put a phrase in quotes for an exact match. Empty = all remote jobs. |
| `eligibleFrom` | array | Countries, regions or cities you live in, e.g. Germany, DE, "US or Canada", "Berlin, Germany", Europe, EMEA. "Worldwide" = only jobs open to anyone. Otherwise keeps worldwide jobs, jobs open to that country, and jobs open to its region ("Europe" passes for Germany). Read from the location field, then from the job text. |
| `worldwideOnly` | boolean | Keep only jobs open to people anywhere. |
| `includeUnclear` | boolean | With one of the two place filters on, also keep jobs that name no country, region or worldwide hiring. |
| `minSalaryUsd` | integer | Keep jobs whose top pay reaches this amount. Hourly and monthly pay and other currencies are converted. Jobs without pay are dropped. 0 = no limit. |
| `salaryOnly` | boolean | Keep only jobs that publish pay. |
| `postedWithinDays` | integer | Keep only jobs posted in the last N days. 0 = no limit. |
| `onlyNew` | boolean | Return only jobs not returned before under the same state key. Made for daily alerts. |
| `stateKey` | string | Name of the memory used by only-new mode. Use a different name for each search you repeat. |
| `excludeKeywords` | array | Drop jobs whose title or company has any of these words. |
| `excludeHybrid` | boolean | Drop jobs whose title, place or text asks for office days. |
| `titleOnly` | boolean | Ignore the tags and categories of the job boards when matching keywords. |
| `maxPerCompany` | integer | So that one large employer does not fill the result. 0 = no limit. |
| `boards` | array | Which sources to read. "companies" = career pages on the seven systems above. Empty = all. Without "companies" a run takes a few seconds. |
| `includeDescription` | boolean | Add the plain-text job description. |
| `maxJobs` | integer | Upper limit of jobs returned (and charged) per run. |

## Output
```json
{
  "board": "greenhouse",
  "title": "Senior Software Engineer, Containers",
  "company": "Chainguard",
  "department": "R&D Engineering",
  "eligibility": "restricted",
  "eligibleLocations": "Canada - Remote; Germany - Remote; United Kingdom - Remote; United States - Remote",
  "eligibleCountries": [
    "CA",
    "DE",
    "GB",
    "US"
  ],
  "eligibleRegions": [],
  "eligibilityEvidence": "Canada - Remote; Germany - Remote; United Kingdom - Remote; United States - Remote",
  "eligibilityFrom": "location",
  "hybrid": false,
  "salary": {
    "min": 157000,
    "max": 184000,
    "currency": "USD",
    "period": "year",
    "annualMin": 157000,
    "annualMax": 184000,
    "text": "Base Salary Range"
  },
  "salaryUsdYearMin": 157000,
  "salaryUsdYearMax": 184000,
  "postedAt": "2026-11-04T19:42:53.000Z",
  "url": "https://job-boards.greenhouse.io/chainguard/jobs/4725945006",
  "alsoOn": [],
  "otherUrls": [],
  "isNew": true
}
```
- `eligibility`: `worldwide`, `restricted` or `unclear`. `eligibilityFrom` says where it was read: location, description or title.
- `excludedCountries`: countries the employer rules out, e.g. "Worldwide (except the US)". Such a job is not returned for that country.
- One job posted once per city is one row: places are joined, the other links are in `otherUrls`.
- A job found on a career page and on a board is one row with the career page link; the board is listed in `alsoOn`.
- A row with `"valid": false` explains why nothing was returned. It is free.

## Daily alerts
Set `onlyNew` to true, give the search its own `stateKey`, and schedule the run. Only jobs you have not received come back. Jobs cut off by `maxJobs` or by your cost limit come in the next run.

## Run it from code
curl:
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~remote-jobs-feed-5-boards/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["data engineer"],"eligibleFrom":["Germany"],"maxJobs":50}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/remote-jobs-feed-5-boards").call(
    run_input={"keywords": ["data engineer"], "eligibleFrom": ["Germany"], "maxJobs": 50})
for job in client.dataset(run.default_dataset_id).iterate_items():
    print(job.get("title"), job.get("company"), job.get("eligibleCountries"), job.get("url"))
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/remote-jobs-feed-5-boards').call({ keywords: ['data engineer'], eligibleFrom: ['Germany'], maxJobs: 50 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((j) => [j.title, j.company, j.eligibility, j.url]));
```

## Use with AI agents / MCP
Works as a tool in Claude, Cursor, ChatGPT and any MCP client: `https://mcp.apify.com?tools=dealerstealer/remote-jobs-feed-5-boards`. In agent calls set `maxJobs` to 20-50 and `includeDescription` to false. For an answer in a few seconds, set `boards` to the four job boards.

## Good to know
- Company pages are a fixed list of 2,800+ employers, mostly technology companies. It is not every remote job on the internet.
- SmartRecruiters employers sometimes tick "remote" for shop or field jobs. Such a job is returned only when its own text also says remote or home based.
- A few career pages may not answer in a run. When you start several full runs in a row, Workable can refuse part of its pages for some minutes. The run status says how many were read, and the record `BOARD_STATUS` names the missing ones.
- `eligibleFrom` works by country, not by city: "Berlin, Germany" and "Germany" give the same jobs. A place that cannot be read stops the run with a free message.
- The place is read by rules from the employer's words. Check `eligibilityEvidence` before you rely on it.
- Yearly pay from hourly rates assumes 2,080 hours. Exchange rates come from the European Central Bank.
- Jobs from the boards link to the board's own page. Please keep that link when you republish them, the boards ask for it.

## Pricing
**$0.0008 per remote job returned** ($0.80 per 1,000). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. You can set a maximum cost for each run.

## Data source
Official public job feeds only. No login, no CAPTCHA solving, no personal contact data.
