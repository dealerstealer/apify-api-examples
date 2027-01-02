# ATS Jobs Scraper: company career pages from 13 ATS

> Run it on Apify: https://apify.com/dealerstealer/ats-jobs-scraper-company-careers (pay per result, no subscription). This repository holds usage examples and the output format.

**What it does:** you give company names, websites or job board links, it returns every open job from the company's applicant tracking system (ATS) — Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio, BambooHR, Breezy HR, Teamtailor, Rippling, Pinpoint and Workday — in one clean schema, with the full job description.

**What you get per job:** title, company, ATS, department, location, country codes, remote flag, remote / hybrid / on-site label, employment type, pay as numbers (when published), posted date, job URL, apply URL, full description text.

**Price:** **$1.00 per 1,000 jobs** ($0.001 per job), description included. Companies without a board, errors, filtered-out jobs and already-seen jobs in only-new mode are free. Apify adds its standard run-start fee of $0.00005 per GB of memory ($0.0001 per run at the default 2 GB).

Seven career-site job actors we compared on Apify Store charge $1.35–$12 per 1,000 jobs (December 24, 2026). This one reads the same public job boards directly, so jobs are live at the moment of the run — not from a crawled index that may be days old.

## Why use it

- **ATS auto-detect** — type `stripe`, `Hugging Face` or `stripe.com`, not an ATS name. For a website the actor opens its careers page and follows the job board link it finds there; for a name it checks 12 ATS in parallel and takes the board with the most open jobs. `foundBy` in every row says which way was used.
- **Pay as numbers** — `pay.annualMin`, `pay.annualMax` and `pay.currency` from the ATS pay field or from the pay range written in the description. Filter by minimum yearly pay.
- **One schema for 13 ATS** — no per-ATS mapping in your code.
- **Only-new mode** — schedule it daily and pay only for jobs you have not received yet. A job cut off by a limit comes in the next run, it is not lost. Built for job alerts, hiring-signal tracking and sales triggers.
- **Filters before you pay** — title words, excluded words, city, state or country, remote only, posting date, minimum pay. The whole board is searched, not only its first page.
- **No login, no cookies, no proxies** — only public job board feeds that companies publish for candidates.

## Who uses it

- Job boards and aggregators that need fresh postings from chosen employers
- Recruiters and sourcers tracking competitors' hiring
- Sales teams using "company X is hiring for Y" as a buying signal
- Job seekers and AI agents watching a list of target companies

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `companies` | array of strings | required | Company name (`Stripe`), website or careers page (`stripe.com`, `https://acme.com/careers`), job board URL (`https://jobs.lever.co/palantir`) or `ats:slug` (`ashby:notion`). Workday: full site URL (`https://acme.wd5.myworkdayjobs.com/External`) or a careers page that links to it. A link to one job returns only that job (see below). |
| `titleKeywords` | array | – | Keep jobs whose title has any of these. All words of one entry must be there; endings count (`engineer` finds "Engineering"). Use quotes for an exact phrase: `"data engineer"`. |
| `excludeTitleKeywords` | array | – | Drop jobs whose title has any of these. Whole words: `intern` does not drop "International". |
| `locationKeywords` | array | – | City with country (`Berlin, Germany`, `San Francisco, CA`), any country, US state, region (`Europe`, `EMEA`, `APAC`), `remote` or `Remote Canada`. `United States` also finds "Austin, TX". A job open in several places is found by any of them. `New York` is the state, `New York, NY` the city. |
| `remoteOnly` | boolean | false | Only jobs marked remote. Hybrid jobs are left out, even when the job system ticks them as remote too, unless remote is one of the job's places (`New York; Remote (US)`). SmartRecruiters jobs must also say remote in their own text, because shop jobs are often ticked by mistake. |
| `postedAfter` | string | – | `2026-12-01` or `7 days`. Jobs without a date are kept. A date that cannot be read stops the run before anything is charged. |
| `postedWithinDays` | integer | – | Only jobs posted in the last N days. Jobs without a date are kept. |
| `minSalary` | integer | – | Minimum yearly pay (top of the range), in the job's own currency. Hourly and monthly pay is converted to a year. Jobs without published pay are dropped. |
| `onlyWithSalary` | boolean | false | Only jobs with published pay |
| `onlyNew` | boolean | false | Return and charge only jobs not delivered in previous runs |
| `includeDescription` | boolean | true | Full description as plain text |
| `maxJobsPerCompany` | integer | 500 | Limit per company (max 5,000) |
| `maxItems` | integer | – | Limit for the whole run |
| `maxConcurrency` | integer | 4 | Companies read in parallel (max 10) |
| `failIfEmpty` | boolean | false | Fail the run when nothing is returned |

**Links to single jobs:** paste the link of one job on any of the 13 systems, or a company page link with `?gh_jid=`, and you get, and pay for, only that job. Several links to jobs of one company are read together. Short Workable links (`apply.workable.com/j/CODE`) work too. A Lever link with a team, department, location or commitment filter returns only that part of the board. A filter that cannot be read, a closed job, and job pages on LinkedIn, Indeed or Glassdoor give one free row that says what to paste instead. A LinkedIn, Crunchbase, Wellfound or Y Combinator company page is read as the company's name.

**If a name is not found:** open the company's careers page and look at the job board address: `boards.greenhouse.io/`**`stripe`**, `jobs.lever.co/`**`palantir`**, `jobs.ashbyhq.com/`**`notion`**, **`acme`**`.recruitee.com`, **`acme`**`.bamboohr.com`. Or just paste the whole URL. Teamtailor career sites on a company's own domain work too: paste the careers page address.

### Example input

```json
{
  "companies": ["stripe.com", "https://jobs.lever.co/palantir", "ashby:notion"],
  "titleKeywords": ["engineer"],
  "excludeTitleKeywords": ["intern"],
  "locationKeywords": ["United States"],
  "minSalary": 150000,
  "maxJobsPerCompany": 200
}
```

### Example output (one real job from December 24, 2026; description shortened, `scrapedAt` left out)

```json
{
  "company": "palantir",
  "companyName": "Palantir",
  "ats": "lever",
  "foundBy": "link",
  "jobId": "ab7e3425-81d5-4705-a7b5-cd60c8a45cdb",
  "title": "Backend Software Engineer - Application Development",
  "department": "Dev",
  "location": "New York, NY",
  "country": "US",
  "countries": ["US"],
  "remote": false,
  "employmentType": "Full-time",
  "salary": "$135,000 - $200,000",
  "pay": { "min": 135000, "max": 200000, "currency": "USD", "period": "year", "annualMin": 135000, "annualMax": 200000, "text": "$135,000 - $200,000" },
  "postedAt": "2024-03-11T21:04:42.166Z",
  "updatedAt": null,
  "url": "https://jobs.lever.co/palantir/ab7e3425-81d5-4705-a7b5-cd60c8a45cdb",
  "applyUrl": "https://jobs.lever.co/palantir/ab7e3425-81d5-4705-a7b5-cd60c8a45cdb/apply",
  "description": "A World-Changing Company\n\nPalantir builds the world's leading software for data-driven decisions and operations..."
}
```

Fields an ATS does not publish are `null` (for example Greenhouse has no employment type, Breezy and Rippling feeds have no description). A company that could not be read returns a free row: `{"valid": false, "company": "...", "error": "..."}`.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~ats-jobs-scraper-company-careers/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["stripe","ashby:notion"],"titleKeywords":["engineer"],"maxJobsPerCompany":50}'
```

**Python**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/ats-jobs-scraper-company-careers").call(run_input={
    "companies": ["stripe", "https://jobs.lever.co/palantir"],
    "onlyNew": True,
})
for job in client.dataset(run.default_dataset_id).iterate_items():
    print(job["companyName"], "|", job["title"], "|", job["location"], "|", job["url"])
```

> `companyName` comes from the ATS when it publishes one (Greenhouse, Workable, SmartRecruiters, Recruitee, Breezy, Teamtailor). Lever and Ashby do not, so the board name is used in title case (`notion` → `Notion`). Companies that post a separate ad per city get one row per ad, each with its own `jobId` and `url`. A job open in several places is one row with all places in `location`, separated by `; `, and all their countries in `countries`.

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/ats-jobs-scraper-company-careers').call({
  companies: ['stripe', 'https://jobs.lever.co/palantir'],
  titleKeywords: ['engineer'],
  minSalary: 150000,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((j) => `${j.companyName}: ${j.title} (${j.pay?.annualMax ?? 'no pay'})`));
```

## Use with AI agents / MCP

Add the actor to any MCP client (Claude, Cursor, ChatGPT agents) through the Apify MCP server:

```
https://mcp.apify.com/?tools=dealerstealer/ats-jobs-scraper-company-careers
```

Then ask: *"Which engineering jobs did Stripe and Notion open this week?"* The agent passes `companies` and `postedAfter`, and gets structured jobs back. Small, flat JSON rows keep token use low; set `includeDescription: false` when the agent only needs titles and links.

## Supported ATS

| ATS | How to pass | Description | Posted date |
|---|---|---|---|
| Greenhouse | slug or URL | yes | yes |
| Lever | slug or URL | yes | yes |
| Ashby | slug or URL | yes | yes |
| Workable | slug or URL | yes | yes |
| SmartRecruiters | slug or URL | yes | yes |
| Recruitee | slug or URL | yes | yes |
| Personio | slug or URL | yes | yes |
| BambooHR | slug or URL | yes | yes |
| Breezy HR | slug or URL | no | yes |
| Teamtailor | slug or URL | yes | yes |
| Rippling | slug or URL | no | no |
| Pinpoint | slug or URL | yes | yes |
| Workday | full site URL only | best effort (see note) | best effort (see note) |

How a company is matched (`foundBy` in the output):

- `link` — you gave a job board URL or `ats:slug`. Always exact.
- `website` — you gave a website or careers page, and the page links to this job board. The actor opens the page you gave, or `/careers` and `/jobs` of the domain, and only when the site's `robots.txt` allows it. Pages that load their jobs with JavaScript may show no link; then the name is tried.
- `name` — the board with the most open jobs under that name. Two different companies can share a name on different ATS: `alsoFoundOn` lists the other systems where the name has jobs. If the wrong company came back, use `ats:slug` or paste the URL.

Workday sites are read only when the site's `robots.txt` allows it; otherwise the company returns a free error row.

**Workday note:** many Workday career sites sit behind Cloudflare and answer HTTP 429 (too many requests) to cloud servers after a few calls. When that happens the company returns a free `valid:false` row with the error, or some jobs come back without a description and posted date, or only the first pages of a big board are read. The run status and the log then say how many of the open jobs were read. The actor does not use proxies to get around it. For heavy Workday use, run small batches; all other 12 ATS are not affected.

## FAQ

**Is this legal?** The actor reads only public job postings that companies publish for candidates through their ATS job board feeds. No login, no personal data of candidates or recruiters.

**How fresh is the data?** Live: every run reads the boards at that moment.

**How do I get alerts for new jobs?** Turn on `onlyNew`, schedule the actor (hourly or daily) and connect a webhook, Slack, Google Sheets or Make/Zapier/n8n integration.

**A company returns "No open jobs found".** The company uses an ATS not listed above, has a different name on its job board, or has no open roles. Paste the careers page or the job board URL instead of the name.

**Why is `pay` empty?** The company did not publish a pay range. Pay read from a description needs a clear range with a currency; single numbers and bonuses are ignored.
