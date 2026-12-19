# Greenhouse Jobs Scraper + Lever & Ashby: Only New, No Login

**$1.29 per 1,000 jobs · unknown boards, errors and empty boards are free · no logins or third-party keys (an Apify token is needed only for API calls) · press Start: the prefilled example returns the open jobs of Stripe (Greenhouse), Palantir (Lever) and Notion (Ashby) in seconds.**

Call this when you need the open jobs of companies that hire through Greenhouse, Lever or Ashby. Input: career-board URLs or short tokens like `greenhouse:stripe`. Output: one JSON row per open job with title, department, location, remote flag, posted date, salary when the company publishes it, and the apply link, in one schema for all three systems. Cost: **$0.00129 per job** ($1.29 per 1,000) plus Apify's start fee of $0.00005 per run. Turn on only-new mode (default) and schedule it daily to get each job once, the day it appears.

## Why use it

- **Three applicant tracking systems, one format.** Greenhouse, Lever and Ashby rows have the same fields, so a job board or alert does not need three parsers.
- **Official public APIs only.** It reads the vendors' own public job-board APIs: no HTML scraping, no browser, no proxy, no login.
- **Only new jobs.** The first run saves a baseline; every later run returns (and charges for) only jobs that were not open before.
- **Filters before you pay.** Title words, location words and remote-only are applied before charging.

## Pricing

| What | Price |
|---|---|
| Job returned | **$0.00129** |
| Run start (Apify's standard start event) | $0.00005 per run |
| Board not found, unrecognized board, HTTP error | free |
| Board with 0 open jobs, no job matching your filters, no new job since the last run | free |
| Jobs already returned in an earlier run (only-new mode) | free |

## Honest limits

- Only companies whose careers page runs on Greenhouse, Lever or Ashby. Other systems (Workday, iCIMS...) are not read; see "More tools" for Workable, Recruitee and SmartRecruiters.
- The job description text is not included, only the fields listed below and the apply link.
- `salary` is filled only when the company publishes it; on Greenhouse it can be a free-text value.
- Some companies keep a Lever account with 0 postings; such a board returns one free explanation row.

## Input

| Field | What it does |
|---|---|
| `boards` | Required. Career URLs or `ats:token`: `https://boards.greenhouse.io/stripe`, `https://jobs.lever.co/palantir`, `https://jobs.ashbyhq.com/notion`, `lever:palantir`. |
| `onlyNew` | Default `true`: the first run saves a baseline and returns all matching jobs; each later run returns only jobs not seen before. |
| `titleContains` | Keep jobs whose title contains any of these words. |
| `locationContains` | Keep jobs whose location contains any of these words. |
| `remoteOnly` | Only jobs marked remote. |
| `maxJobsPerBoard` | Default 1,000 (max 5,000). |

Example input:

```json
{
  "boards": ["https://boards.greenhouse.io/stripe", "lever:palantir", "ashby:notion"],
  "titleContains": ["engineer"],
  "onlyNew": true
}
```

## Output example

One row per job (the values show the shape; real ids and dates come from the board):

```json
{
  "ats": "greenhouse",
  "company": "stripe",
  "id": "1234567",
  "title": "Backend Engineer, Payments",
  "location": "Seattle, WA",
  "department": "Engineering",
  "remote": false,
  "url": "https://stripe.com/jobs/search?gh_jid=1234567",
  "postedAt": "2026-12-01T17:20:11-05:00",
  "salary": null,
  "isNew": null
}
```

`isNew` is `null` on the first run for a board (when the baseline is saved) and `true` on later runs. Lever and Ashby rows can carry `salary: { "min", "max", "currency", "interval" }`.

A board that gives nothing returns one free row like this:

```json
{ "valid": false, "board": "lever:spotify", "ats": "lever", "company": "spotify", "openJobs": 0, "error": "Board has 0 open jobs right now. Not charged." }
```

## How much does it cost to scrape Greenhouse, Lever and Ashby jobs?

You pay $0.00129 for each job returned, plus Apify's start fee of $0.00005 per run. Errors, empty boards and jobs already seen are free.

| Example run | Jobs returned | Cost |
|---|---|---|
| Quick test (`maxJobsPerBoard: 5`, 2 boards) | 10 | about $0.013 |
| First run on 20 target companies | 1,000 | $1.29 |
| Daily only-new alerts for 20 companies, ~15 new jobs a day | ~450 a month | about $0.58 a month + start fees |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## How only-new mode works

The list of open job IDs per board is kept in the named key-value store `ats-jobs-seen` in your Apify account. Schedule the Actor daily and each run returns only jobs posted since the previous run. Set `onlyNew` to `false` to get the full list every time.

## Run it from code

Replace `YOUR_APIFY_TOKEN` with your token from Apify Console → Settings → API & Integrations.

curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~greenhouse-lever-ashby-jobs/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"boards":["greenhouse:stripe","lever:palantir"],"onlyNew":false,"maxJobsPerBoard":50}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/greenhouse-lever-ashby-jobs").call(run_input={"boards": ["greenhouse:stripe", "lever:palantir"], "onlyNew": False, "maxJobsPerBoard": 50})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item.get("company"), item.get("title"), item.get("url"))
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/greenhouse-lever-ashby-jobs
```

Then ask, for example: *"Which remote engineering roles is Stripe hiring for?"* The agent calls the Actor with:

```json
{ "boards": ["greenhouse:stripe"], "titleContains": ["engineer"], "remoteOnly": true, "onlyNew": false }
```

Tips for agents: use `onlyNew: false` for one-off questions; a row with `valid: false` explains why a board gave nothing.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.00129 per job returned) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~greenhouse-lever-ashby-jobs/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"boards":["greenhouse:stripe"],"onlyNew":false,"maxJobsPerBoard":20}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## FAQ

**How do I know which system a company uses?** Open its careers page: links to `boards.greenhouse.io` / `job-boards.greenhouse.io`, `jobs.lever.co` or `jobs.ashbyhq.com` tell you. Paste that URL as is.

**Why did a board return no jobs?** You get a free `valid: false` row with the reason: board not found, 0 open jobs, nothing matching your filters, or nothing new since the last run.

**Are jobs I already received charged again?** Not in only-new mode (default). With `onlyNew: false` every run returns and charges the full list.

**Does it include the full job description?** No, it returns the structured fields and the apply link.

**Can I cap the cost?** Yes: `maxJobsPerBoard` and "Max cost per run" (`maxTotalChargeUsd` in the API). The Actor stops cleanly at the limit.

## More tools from us
- [Workable, Recruitee & SmartRecruiters jobs](https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters) – $1 per 1,000 jobs
- [Remote Jobs Feed from 5 job boards](https://apify.com/dealerstealer/remote-jobs-feed-5-boards) – $0.80 per 1,000 jobs
- [Website Tech Stack Detector](https://apify.com/dealerstealer/website-tech-stack-detector) – $1 per 1,000 sites
- [Domain pack: RDAP/WHOIS, DNS and SSL in one row](https://apify.com/dealerstealer/domain-pack-rdap-dns-ssl) – $3 per 1,000 domains


## Repository layout

```
.actor/actor.json          Actor metadata (title, SEO, storages)
.actor/input_schema.json   Input form and validation
.actor/dataset_schema.json Output fields
.actor/output_schema.json  Output links
.actor/pay_per_event.json  Pay-per-event pricing
src/main.js                Actor entry point
src/core.js                Fetching and parsing logic
Dockerfile, package.json   Build
```

## Run locally

```bash
npm install -g apify-cli
npm install
apify run --input='{"boards":["https://boards.greenhouse.io/stripe","lever:palantir","ashby:notion"]}'
```

Published on Apify Store: https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs
