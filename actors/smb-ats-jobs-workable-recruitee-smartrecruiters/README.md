# Workable, SmartRecruiters, Recruitee & Personio Jobs Search: by title

**Run it on Apify:** https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters

**$1 per 1,000 jobs. Type a job title and a place, get open jobs from 500+ company career boards on Workable, SmartRecruiters, Recruitee and Personio, in one format, with the apply link.** No login, no API key, no company list to prepare. Errors, empty boards and jobs removed by your filters are free.

- **Input:** job title words, locations, optional pay, date and remote filters. Or a list of companies.
- **Output:** one row per job: title, company, location, country, remote or hybrid, published pay as numbers, date posted, apply link. The full description is optional and costs nothing extra.
- **Price:** $0.001 per job returned, plus Apify's start fee of $0.00005 per GB of memory per run.

## Who uses it

- **Recruiters:** who else is hiring for the same role, where, and what they pay.
- **Sales teams:** companies that open roles in a department are spending money there.
- **Job boards and newsletters:** a clean feed with descriptions and apply links.
- **Job seekers and career coaches:** a daily list of new roles, including employers that are not on Greenhouse or Lever.
- **AI agents:** one call answers "which companies hire nurses in Germany this week?"

## Two ways to search

**1. By job title, across the directory.** Leave `companies` empty:

```json
{
  "keywords": ["project manager", "program manager"],
  "locations": ["United States", "Remote Canada"],
  "postedWithinDays": 14,
  "maxItems": 100
}
```

**2. Every open job of the companies you name:**

```json
{
  "companies": ["Bosch", "https://apply.workable.com/huggingface", "smartrecruiters:SGS"],
  "includeDescription": true
}
```

A company name that is not in the directory is checked live on all four systems.

**Daily alerts:** add `"onlyNew": true` to either one and schedule it. The first run returns the matching jobs and remembers all of them. Later runs return only jobs that appeared since then, and you pay only for those.

## Input

| Field | What it does |
|---|---|
| `keywords` | Job title words. Any entry may match; all words of one entry must appear, in any order. Put an entry in double quotes for an exact phrase. |
| `locations` | City with country (`Berlin, Germany`, `San Francisco, CA`, `London UK`), any country, US state (`TX`), region (`Europe`, `EMEA`, `APAC`), `Remote`, or `Remote Canada`. Write `Germany`, not `DE`: that is Delaware. `New York` is the state, `New York, NY` the city. |
| `companies` | Names, careers links or `workable:acme`. Empty = search the directory. A link to one job returns only that job, also the short Workable form (apply.workable.com/j/...). A LinkedIn, Crunchbase, Wellfound or Y Combinator company page is read as the company's name. |
| `maxItems` | Stop after this many jobs. Default 1,000. |
| `remoteOnly` | Only remote jobs. Jobs in shops and kitchens that an employer ticked as remote by mistake on SmartRecruiters are left out and free. |
| `postedWithinDays` | Only jobs published in the last N days. |
| `minSalary`, `salaryCurrency` | Minimum yearly pay. Hourly and monthly pay is converted. |
| `onlyWithSalary` | Only jobs that publish pay. |
| `excludeKeywords` | Skip titles with these words. |
| `includeDescription` | Adds the full description as plain text. |
| `onlyNew`, `stateKey` | Only jobs that appeared since the last run. Each search has its own memory. |
| `maxItemsPerCompany` | Hard cap per company. |
| `atsPlatforms` | `workable`, `smartrecruiters`, `recruitee`, `personio`. Empty = all. |
| `searchAllCompanies` | Search the directory in addition to the named companies. |

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output example

```json
{
  "ats": "workable",
  "company": "TetraScience",
  "boardToken": "tetrascience",
  "id": "A4C4F3E76C",
  "title": "Senior Scientific Data Engineer",
  "location": "New York, United States",
  "countries": [
    "US"
  ],
  "remote": false,
  "workplaceType": null,
  "department": "Engineering",
  "employmentType": "Full-time",
  "seniority": "Mid-Senior level",
  "salary": {
    "min": 140000,
    "max": 200000,
    "currency": "USD",
    "period": "year",
    "annualMin": 140000,
    "annualMax": 200000,
    "text": "$140,000 - $200,000 USD"
  },
  "postedAt": "2026-10-13T00:00:00.000Z",
  "url": "https://apply.workable.com/tetrascience/j/A4C4F3E76C/",
  "applyUrl": "https://apply.workable.com/tetrascience/j/A4C4F3E76C/apply/"
}
```

This is a real row from a run on 25 December 2026.

`salary` always has the same shape: `min`, `max`, `currency`, `period` and the yearly values `annualMin` and `annualMax`. It is `null` when the company does not publish pay.

If something gives no result you get one free row with the reason, for example:

```json
{ "valid": false, "company": "Acme", "error": "No open jobs found for \"Acme\" on Workable, SmartRecruiters, Recruitee or Personio. The company may use another hiring system. If you know its board, paste the link. Not charged." }
```

## How much does it cost to scrape Workable and SmartRecruiters jobs?

| Example | Jobs returned | Cost |
|---|---|---|
| One search with 100 results | 100 | $0.10 |
| All open jobs of 20 companies | 1,000 | $1.00 |
| Daily alert, about 15 new jobs a day | 450 a month | $0.45 a month |

Add `maxTotalChargeUsd` to an API call to cap what one run can cost. The run stops at the limit and keeps what it has.

## Honest limits

- The directory has 512 company boards: 239 on Workable, 218 on SmartRecruiters, 29 on Recruitee and 26 on Personio. They were live with open jobs on 25 December 2026. It is not every company on these systems; add any other company by name or link.
- It leans to US tech companies and large international employers such as Bosch, AECOM, SGS and Veolia.
- A worldwide search over the whole directory took 2 to 3.5 minutes in our tests. It ends early once it has enough jobs, and it is faster with a country in `locations`.
- Workable limits how fast it can be read. If it refuses, the run says how many boards could not be read and lists them in the record `SKIPPED_BOARDS`.
- A Workable job open in several places is one row with all places in `location`. SmartRecruiters companies often publish a separate ad per city, and each ad is its own row.
- Remote on SmartRecruiters: with a remote filter, a job is returned only if its own text mentions remote or home work. A real remote job whose text never says so is left out. The run says how many.
- Keywords are matched against the job title, not the description.
- SmartRecruiters gives the same empty answer for a company without open jobs and for a company id that does not exist.
- Pay is read from the text of the job when there is no separate pay field. When a job lists several ranges we return the first one; check `salary.text`.
- A company name checked live can match a different company with the same short name. Paste the careers link to be exact.

## Run it from code

curl (returns the rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~smb-ats-jobs-workable-recruitee-smartrecruiters/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["engineer"],"locations":["United States"],"maxItems":20}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters").call(
    run_input={"keywords": ["engineer"], "locations": ["United States"], "maxItems": 20}
)
for job in client.dataset(run.default_dataset_id).iterate_items():
    print(job.get("company"), job.get("title"), job.get("location"), job.get("applyUrl"))
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters').call({
  keywords: ['engineer'], locations: ['United States'], maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const job of items) console.log(job.company, job.title, job.location, job.applyUrl);
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters
```

Then ask, for example: *"Find project manager jobs in Germany posted this week."* The agent calls the Actor with:

```json
{ "keywords": ["project manager"], "locations": ["Germany"], "postedWithinDays": 7, "maxItems": 20 }
```

A row with `valid: false` explains why nothing was found.

## FAQ

**Where does the data come from?** From the public job feeds that Workable, SmartRecruiters, Recruitee and Personio run for their customers' career pages. It is read live on every run, not from a stored copy.

**Do I need an account on these systems?** No. The Actor reads only job ads that companies publish for everyone. You are responsible for how you use the data.

**Am I charged again for jobs I already have?** Not in only-new mode. Without it, each run returns and charges the full result.

**What if the limit cuts off new jobs?** In only-new mode, new jobs that did not fit come in the next run. The first run is different: it only sets the starting point, so set `maxItems` high on the first run if you want all current jobs.

## More tools from us

- [Greenhouse, Lever & Ashby jobs search](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs): 2,200+ more companies, $1.29 per 1,000 jobs
- [Jobs from 13 hiring systems by company](https://apify.com/dealerstealer/ats-jobs-scraper-company-careers): $1 per 1,000 jobs
- [Remote Jobs Feed](https://apify.com/dealerstealer/remote-jobs-feed-5-boards): $0.80 per 1,000 jobs
