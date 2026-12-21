# ATS Jobs Scraper: company career pages from 13 ATS

> Run it on Apify: https://apify.com/dealerstealer/obd2-trouble-code-lookup (pay per result, no subscription; the Store address keeps its old name `obd2-trouble-code-lookup`, the actor is the ATS jobs scraper). This repository holds usage examples and the output format.

**What it does:** you give company names or career page URLs, it returns every open job from the company's applicant tracking system (ATS) — Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio, BambooHR, Breezy HR, Teamtailor, Rippling, Pinpoint and Workday — in one clean schema, with the full job description.

**What you get per job:** title, company, ATS, department, location, country, remote flag, employment type, salary (when published), posted date, job URL, apply URL, full description text.

**Price:** **$1.00 per 1,000 jobs** ($0.001 per job), description included. Companies without a board, errors, filtered-out jobs and already-seen jobs in only-new mode are free. Apify adds its standard $0.00005 run-start fee.

Other career-site job APIs on Apify Store charge $2–$12 per 1,000 jobs. This one reads the same public job boards directly, so jobs are live at the moment of the run — not from a crawled index that may be days old.

## Why use it

- **ATS auto-detect** — type `stripe`, not an ATS name. The actor checks 12 ATS in parallel and uses the one that has the company's jobs.
- **One schema for 13 ATS** — no per-ATS mapping in your code.
- **Only-new mode** — schedule it daily and pay only for jobs that appeared since your last run. Built for job alerts, hiring-signal tracking and sales triggers.
- **Filters before you pay** — title keywords, excluded words, location, remote only, posted after.
- **No login, no cookies, no proxies** — only public job board feeds that companies publish for candidates.

## Who uses it

- Job boards and aggregators that need fresh postings from chosen employers
- Recruiters and sourcers tracking competitors' hiring
- Sales teams using "company X is hiring for Y" as a buying signal
- Job seekers and AI agents watching a list of target companies

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `companies` | array of strings | required | Slug (`stripe`), job board URL (`https://jobs.lever.co/palantir`) or `ats:slug` (`ashby:notion`). Workday: full site URL (`https://acme.wd5.myworkdayjobs.com/External`). |
| `titleKeywords` | array | – | Keep jobs whose title contains any of these words |
| `excludeTitleKeywords` | array | – | Drop jobs whose title contains any of these words |
| `locationKeywords` | array | – | Keep jobs whose location or country contains any of these |
| `remoteOnly` | boolean | false | Only jobs marked remote |
| `postedAfter` | string | – | ISO date, e.g. `2026-12-01` |
| `onlyNew` | boolean | false | Return and charge only jobs not seen in previous runs |
| `includeDescription` | boolean | true | Full description as plain text |
| `maxJobsPerCompany` | integer | 500 | Limit per company (max 5,000) |
| `maxConcurrency` | integer | 4 | Companies read in parallel |
| `failIfEmpty` | boolean | false | Fail the run when nothing is returned |

**How to find the slug:** open the company's careers page and look at the job board address: `boards.greenhouse.io/`**`stripe`**, `jobs.lever.co/`**`spotify`**, `jobs.ashbyhq.com/`**`notion`**, **`acme`**`.recruitee.com`, **`acme`**`.bamboohr.com`. Or just paste the whole URL.

### Example input

```json
{
  "companies": ["stripe", "https://jobs.lever.co/palantir", "ashby:notion"],
  "titleKeywords": ["engineer"],
  "onlyNew": true,
  "maxJobsPerCompany": 200
}
```

### Example output (one job)

```json
{
  "company": "stripe",
  "companyName": "Stripe",
  "ats": "greenhouse",
  "jobId": "6042172",
  "title": "Backend Engineer, Payments",
  "department": "Engineering",
  "location": "Dublin, Ireland",
  "country": null,
  "remote": null,
  "employmentType": null,
  "salary": null,
  "postedAt": "2026-12-09T14:03:11.000Z",
  "updatedAt": "2026-12-12T09:20:45.000Z",
  "url": "https://stripe.com/jobs/search?gh_jid=6042172",
  "applyUrl": "https://stripe.com/jobs/search?gh_jid=6042172",
  "description": "About Stripe\nStripe is a financial infrastructure platform for businesses...",
  "isNew": true,
  "scrapedAt": "2026-12-15T16:00:00.000Z"
}
```

Fields an ATS does not publish are `null` (for example Greenhouse has no employment type, Breezy and Rippling feeds have no description). A company that could not be read returns a free row: `{"valid": false, "company": "...", "error": "..."}`.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~obd2-trouble-code-lookup/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["stripe","ashby:notion"],"titleKeywords":["engineer"],"maxJobsPerCompany":50}'
```

**Python**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/obd2-trouble-code-lookup").call(run_input={
    "companies": ["stripe", "https://jobs.lever.co/palantir"],
    "onlyNew": True,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["companyName"], "|", job["title"], "|", job["location"], "|", job["url"])
```

## Use with AI agents / MCP

Add the actor to any MCP client (Claude, Cursor, ChatGPT agents) through the Apify MCP server:

```
https://mcp.apify.com/?tools=dealerstealer/obd2-trouble-code-lookup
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

Auto-detect uses the first ATS in this order that has open jobs for the slug. If two different companies share a slug on different ATS, force the right one with `ats:slug` or paste the URL. Workday sites are read only when the site's `robots.txt` allows it; otherwise the company returns a free error row.

**Workday note:** many Workday career sites sit behind Cloudflare and answer HTTP 429 (too many requests) to cloud servers after a few calls. When that happens the company returns a free `valid:false` row with the error, or some jobs come back without a description and posted date. The actor does not use proxies to get around it. For heavy Workday use, run small batches; all other 12 ATS are not affected.

## FAQ

**Is this legal?** The actor reads only public job postings that companies publish for candidates through their ATS job board feeds. No login, no personal data of candidates or recruiters.

**How fresh is the data?** Live: every run reads the boards at that moment.

**How do I get alerts for new jobs?** Turn on `onlyNew`, schedule the actor (hourly or daily) and connect a webhook, Slack, Google Sheets or Make/Zapier/n8n integration.

**A company returns "No open jobs found".** The slug is wrong, the company uses an ATS not listed above, or it has no open roles. Paste the job board URL instead of the slug.
