# Greenhouse, Lever & Ashby Jobs Search: by title, no company list needed

**Run it on Apify: https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs**

**$1.29 per 1,000 jobs. Type a job title and a place, get open jobs from 2,200+ company career boards in one format, with the published salary and the apply link.** No login, no API key, no company list to prepare. Errors, empty boards and jobs removed by your filters are free.

Press Start with the prefilled example and you get 20 open data engineer jobs in the United States.

- **Input:** job title keywords, locations, optional salary, date and remote filters. Or a list of companies.
- **Output:** one row per job: title, company, location, country, remote or hybrid, salary as numbers, date posted, apply link. The full description is optional and costs nothing extra.
- **Price:** $0.00129 per job returned, plus Apify's start fee of $0.00005 per GB of memory per run.

## Who uses it

- **Job seekers and career coaches:** a daily list of new roles by title, place and pay.
- **Recruiters:** who is hiring for the same role, where, and what they pay.
- **Job boards and newsletters:** a clean feed with descriptions and apply links.
- **Sales teams:** companies that open roles in a department are spending money there.
- **AI agents:** one call answers "which companies hire remote data engineers above $150k?"

## Two ways to search

**1. By job title, across the directory.** Leave `companies` empty:

```json
{
  "keywords": ["data engineer", "analytics engineer"],
  "locations": ["United States", "Remote Canada"],
  "minSalary": 150000,
  "maxItems": 100
}
```

**2. Every open job of the companies you name:**

```json
{
  "companies": ["Stripe", "https://jobs.lever.co/palantir", "ashby:notion"],
  "includeDescription": true
}
```

A company name that is not in the directory is checked live on all three systems.

**Daily alerts:** add `"onlyNew": true` to either one and schedule it. The first run returns the matching jobs and remembers all of them. Later runs return only jobs that appeared since then, and you pay only for those.

## Input

| Field | What it does |
|---|---|
| `keywords` | Job title words. Any entry may match; all words of one entry must appear, in any order. Put an entry in double quotes for an exact phrase. |
| `locations` | The way you would type it: `Germany`, `Texas`, `San Francisco, CA`, `Berlin, Germany`, `London UK`, `US or Canada`, `Remote`, `Remote Canada`, or a region (`Europe`, `EU`, `EMEA`, `DACH`, `Nordics`, `APAC`, `Latin America`). Countries and US states also match their big cities. With a city and a state or country, both must fit the same place of the job. `New York` alone is the whole state; `New York, NY` or `NYC` is the city. Two capital letters are read as a US state first: `CA` is California, `IN` is Indiana, so write `Canada` and `India` in full. |
| `companies` | Names, board links or `lever:palantir`. Empty = search the directory. A link to one job returns only that job, and a Lever link with a team, department, location or commitment filter returns only that part. A LinkedIn, Crunchbase, Wellfound or Y Combinator company page is read as the company's name. |
| `maxItems` | Stop after this many jobs. Default 1,000. |
| `remoteOnly` | Only remote jobs. |
| `postedWithinDays` | Only jobs first published in the last N days. |
| `minSalary`, `salaryCurrency` | Minimum yearly pay. Hourly and monthly pay is converted. |
| `onlyWithSalary` | Only jobs that publish pay. |
| `excludeKeywords` | Skip titles with these words. |
| `includeDescription` | Adds the full description as plain text. |
| `onlyNew`, `stateKey` | Only jobs that appeared since the last run. Each search has its own memory. |
| `maxItemsPerCompany` | Hard cap per company. |
| `atsPlatforms` | `greenhouse`, `lever`, `ashby`. Empty = all. |
| `searchAllCompanies` | Search the directory in addition to the named companies. |

The older field names `boards`, `titleContains`, `locationContains` and `maxJobsPerBoard` still work.

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output example

```json
{
  "ats": "ashby",
  "company": "Notion",
  "boardToken": "notion",
  "id": "73a71747-28d3-4dda-a718-77336056e687",
  "title": "Data Engineer, Product",
  "location": "San Francisco, California",
  "countries": [
    "US"
  ],
  "remote": false,
  "workplaceType": null,
  "department": "Engineering",
  "employmentType": "Full-Time",
  "salary": {
    "min": 179000,
    "max": 200000,
    "currency": "USD",
    "period": "year",
    "annualMin": 179000,
    "annualMax": 200000,
    "text": "$179,000 - $200,000"
  },
  "postedAt": "2026-10-28T18:42:47.956Z",
  "url": "https://jobs.ashbyhq.com/notion/73a71747-28d3-4dda-a718-77336056e687",
  "applyUrl": "https://jobs.ashbyhq.com/notion/73a71747-28d3-4dda-a718-77336056e687/application"
}
```

This is a real row from a run on 24 December 2026.

Salary is always in the same shape: `min`, `max`, `currency`, `period` (year, month, week, day, hour) and the yearly values `annualMin` and `annualMax`. It is `null` when the company does not publish pay.

If something gives no result you get one free row with the reason, for example:

```json
{ "valid": false, "company": "Acme", "error": "No Greenhouse, Lever or Ashby board found for \"Acme\". The company may use another hiring system. If you know its board, paste the link. Not charged." }
```

## How much does it cost to scrape Greenhouse, Lever and Ashby jobs?

| Example | Jobs returned | Cost |
|---|---|---|
| Prefilled example | 20 | about $0.03 |
| One search with 100 results | 100 | about $0.13 |
| All open jobs of 20 companies | 1,000 | $1.29 |
| Daily alert, about 15 new jobs a day | 450 a month | about $0.58 a month |

Add `maxTotalChargeUsd` to an API call to cap what one run can cost. The run stops at the limit and keeps what it has.

## Honest limits

- The directory has 2,200+ company boards that were live with open jobs on 24 and 25 December 2026. It leans to US tech companies, startups and employers that hire graduates. It is not every company on these systems; add any other company by name or link.
- A search over the whole directory takes 1 to 2 minutes, because Greenhouse limits how fast its boards can be read. It ends early once it has enough jobs: 20 common jobs usually take under half a minute.
- Only Greenhouse, Lever and Ashby. For Workday, iCIMS, SmartRecruiters and others see our [13-system jobs scraper](https://apify.com/dealerstealer/ats-jobs-scraper-company-careers).
- Keywords are matched against the job title, not the description.
- Greenhouse and some Lever and Ashby jobs show pay only as text in the description. We read the first pay range there; when a job lists several ranges by city, check `salary.text` and the job page.
- A company name checked live can match a different company with the same short name. Paste the board link to be exact.

## Run it from code

curl (returns the rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~greenhouse-lever-ashby-jobs/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["data engineer"],"locations":["United States"],"maxItems":20}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/greenhouse-lever-ashby-jobs").call(
    run_input={"keywords": ["data engineer"], "locations": ["United States"], "maxItems": 20}
)
for job in client.dataset(run.default_dataset_id).iterate_items():
    print(job.get("company"), job.get("title"), job.get("salary"), job.get("applyUrl"))
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/greenhouse-lever-ashby-jobs').call({
  keywords: ['data engineer'], locations: ['United States'], maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const job of items) console.log(job.company, job.title, job.salary, job.applyUrl);
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/greenhouse-lever-ashby-jobs
```

Then ask, for example: *"Find remote product designer jobs in Canada posted this week."* The agent calls the Actor with:

```json
{ "keywords": ["product designer"], "locations": ["Remote Canada"], "postedWithinDays": 7, "maxItems": 20 }
```

A row with `valid: false` explains why nothing was found.

## FAQ

**Where does the data come from?** From the public job-board APIs that Greenhouse, Lever and Ashby run for their customers' career pages. It is read live on every run, not from a stored copy.

**Do I need an account on these systems?** No. The Actor reads only job ads that companies publish for everyone. You are responsible for how you use the data.

**Why are there fewer jobs than on LinkedIn?** Only jobs on these three systems are included, and each one links to the company's own page.

**Am I charged again for jobs I already have?** Not in only-new mode. Without it, each run returns and charges the full result.

**What if the limit cuts off new jobs?** In only-new mode, new jobs that did not fit come in the next run. The first run is different: it only sets the starting point, so older jobs above `maxItems` are not sent later. Set `maxItems` high on the first run if you want them all.

## More tools from us

- [Workable, Recruitee & SmartRecruiters jobs](https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters): $1 per 1,000 jobs
- [Jobs from 13 hiring systems by company](https://apify.com/dealerstealer/ats-jobs-scraper-company-careers): $1 per 1,000 jobs
- [Remote Jobs Feed](https://apify.com/dealerstealer/remote-jobs-feed-5-boards): $0.80 per 1,000 jobs
- [Website Tech Stack Detector](https://apify.com/dealerstealer/website-tech-stack-detector): $1 per 1,000 sites
