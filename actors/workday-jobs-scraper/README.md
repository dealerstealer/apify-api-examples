# Workday Jobs Scraper API (any myworkdayjobs.com site, parsed salary, only-new)

Run it on Apify: **https://apify.com/datatools_lab/workday-jobs-scraper**

**What it does:** paste the URL of any company's Workday career site (`*.myworkdayjobs.com`) and get every open job as clean JSON — title, location, remote flag, posted date, time type, country, requisition ID, job URL, full description and a **parsed pay range** (min, max, currency, period).

**Price:** **$0.49 per 1,000 jobs** ($0.00049 per job). Full description and salary parsing are included at the same price. Errors, empty sites, filtered-out jobs and already-seen jobs in only-new mode are free. Apify adds its standard $0.00005 actor-start fee.

**Why this one:**
- **Salary as numbers.** US pay-transparency lines like "The base pay range is $120,000 - $150,000" become `{ "min": 120000, "max": 150000, "currency": "USD", "period": "year" }`. No regex on your side.
- **Only-new mode.** Schedule it daily with `onlyNew: true` and you pay only for postings you have not seen yet.
- **Simple input.** One URL per company. Workday's own search box (`searchText`), title / location / remote filters and "posted within N days" are built in.
- **Polite.** Reads Workday's public job API that the career site itself uses, and checks each site's `robots.txt` first. Sites that disallow it return a free error row.

## Who uses it
- Recruiters and sourcing teams tracking openings at target companies (big US employers, universities and hospitals run on Workday).
- Job boards and newsletters that aggregate fresh roles.
- Sales and market-intelligence teams using hiring as a growth signal.
- Salary benchmarking from published pay ranges.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `careerSiteUrls` | array of strings | required | Full Workday site URL, e.g. `https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite` |
| `searchText` | string | – | Keyword sent to Workday's own search |
| `titleKeywords` | array | – | Keep titles containing any of these words |
| `excludeTitleKeywords` | array | – | Drop titles containing any of these words |
| `locationKeywords` | array | – | Keep jobs whose location contains one of these |
| `remoteOnly` | boolean | false | Only jobs whose location mentions Remote |
| `postedWithinDays` | integer | 0 | Only jobs posted in the last N days (0 = all) |
| `onlyNew` | boolean | false | Only jobs not returned before for that site |
| `includeDescription` | boolean | true | Full description, exact date, country, salary |
| `maxJobsPerSite` | integer | 200 | Cap per site (1–5,000) |
| `maxConcurrency` | integer | 3 | Sites read in parallel (1–8) |

**Where to find the URL:** open the company's "Careers" page, click a job, and copy the address up to the site name — it looks like `https://<company>.wd<N>.myworkdayjobs.com/<SiteName>`.

## Example input

```json
{
  "careerSiteUrls": ["https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite"],
  "searchText": "data engineer",
  "postedWithinDays": 7,
  "maxJobsPerSite": 50
}
```

## Example output (one job, description shortened)

```json
{
  "jobId": "JR1990000",
  "title": "Senior Data Engineer",
  "companyName": "NVIDIA",
  "location": "US, CA, Santa Clara",
  "country": "United States of America",
  "remote": null,
  "employmentType": "Full time",
  "postedAt": "2026-12-15T00:00:00.000Z",
  "postedText": "Posted 5 Days Ago",
  "postedDaysAgo": 5,
  "salary": { "min": 184000, "max": 287500, "currency": "USD", "period": "year", "text": "$184,000 - $287,500" },
  "url": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/Senior-Data-Engineer_JR1990000",
  "applyUrl": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/Senior-Data-Engineer_JR1990000",
  "description": "NVIDIA is looking for a Senior Data Engineer ...",
  "workdayTenant": "nvidia",
  "careerSite": "NVIDIAExternalCareerSite",
  "careerSiteUrl": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
  "scrapedAt": "2026-12-20T07:00:00.000Z"
}
```

The values above show the shape; real values come from the live site. `salary` is `null` when the posting publishes no pay range. Rows with `"valid": false` explain why a site returned nothing and are never charged.

## What it costs
- 50 jobs from one company: about **$0.025**
- 1,000 jobs across 20 companies: about **$0.49**
- Daily only-new check of 20 companies with ~30 new jobs a day: about **$0.015 per day**

## Use with the API

**curl**
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~workday-jobs-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"careerSiteUrls":["https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite"],"maxJobsPerSite":20}'
```

**Python**
```python
from apify_client import ApifyClient
client = ApifyClient("<APIFY_TOKEN>")
run = client.actor("datatools_lab/workday-jobs-scraper").call(run_input={
    "careerSiteUrls": ["https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite"],
    "onlyNew": True,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job.get("title"), job.get("salary"))
```

**Node.js**
```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/workday-jobs-scraper').call({
  careerSiteUrls: ['https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite'],
  postedWithinDays: 7,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const job of items) console.log(job.title, job.salary);
```

## Use with AI agents / MCP
Add it to Claude, Cursor or any MCP client through Apify's MCP server: `https://mcp.apify.com?tools=datatools_lab/workday-jobs-scraper`. An agent can then answer "Which Data Engineer roles did NVIDIA post this week and what do they pay?" with live data.

## FAQ
**Does it need a login or proxy?** No. It reads the same public job API the career site loads in your browser.

**Other ATS (Greenhouse, Lever, Ashby, …)?** This actor is Workday-only. For 13 ATS in one schema use our ATS Jobs Scraper: https://apify.com/dealerstealer/obd2-trouble-code-lookup

**Why is `salary` null?** The posting does not publish a pay range, or it is written in a format we do not parse with confidence. The full text is always in `description`.
