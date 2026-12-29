# YC Startup Jobs API (Work at a Startup jobs as JSON)

Open jobs at Y Combinator startups with **salary min/max as numbers, equity %, visa sponsorship, remote flag, skills, YC batch and days since posted**. Runs on Apify: https://apify.com/datatools_lab/keyword-suggest-expander

**Price: $0.30 per 1,000 jobs** ($0.0003 per job) plus a $0.00005 start fee per run; per-company problems go to the log, not the bill. No login, no proxies.

## What you get for each job

| Field | Example |
|---|---|
| `title`, `jobUrl`, `applyUrl` | Software Engineer, link to the YC job page |
| `companyName`, `batch`, `companyOneLiner`, `companyWebsite`, `teamSize`, `industry`, `companyTags` | Novelcare, W23, 12 people |
| `location`, `remote` | "New York, NY, US / Remote (US)", true |
| `jobType`, `role`, `roleType`, `minExperience` | Full-time, Engineering, Full stack, 3+ years |
| `salaryRange`, `salaryMin`, `salaryMax`, `salaryCurrency` | "$150K - $210K", 150000, 210000, USD |
| `equityRange`, `equityMinPct`, `equityMaxPct` | "0.50% - 1.25%", 0.5, 1.25 |
| `visa`, `sponsorsVisa` | "Will sponsor", true |
| `skills` | ["React", "TypeScript", "PostgreSQL"] |
| `postedAgo`, `postedDaysAgo` | "8 days", 8 |
| `description` | full job text in Markdown (when `includeDescription` is on) |

Salary and equity come as numbers, so you can sort and chart them without parsing strings.

## Who uses it

- **Job seekers and job alert bots:** a daily list of new YC jobs that match your role, salary and visa needs.
- **Recruiters and talent teams:** see which YC startups hire for which roles right now.
- **Salary and equity research:** compare pay and equity by role, batch, city or remote.
- **Job boards and newsletters:** a clean feed of startup jobs with company context.

## Input

| Field | Type | What it does |
|---|---|---|
| `query` | string | Words that must appear in title, role, skills or company one-liner |
| `roles` | list | eng, design, product, science, sales, marketing, support, operations, recruiting, finance, legal (or sub-types like "backend") |
| `jobTypes` | list | Full-time, Part-time, Contract, Internship |
| `remoteOnly` | boolean | Only remote jobs |
| `location` | string | Location text contains, e.g. "San Francisco" |
| `minSalary` | integer | Salary range reaches at least this (yearly, job's currency) |
| `sponsorsVisaOnly` | boolean | Only companies that will sponsor a visa |
| `postedWithinDays` | integer | Only jobs posted in the last N days |
| `batches` | list | "W25", "S24", "F25", "X26" or "Winter 2025" |
| `industries` | list | YC industries or tags, e.g. "Fintech", "AI" |
| `companies` | list | YC company slugs or URLs; checks only these |
| `includeDescription` | boolean | Add the full job description (one more page per job, same price) |
| `maxCompanies` | integer | Hiring companies to check, newest first (default 300) |
| `maxResults` | integer | Stop after this many jobs (default 200) |

### Example input

```json
{
  "roles": ["eng"],
  "remoteOnly": true,
  "minSalary": 150000,
  "postedWithinDays": 30,
  "maxResults": 100
}
```

### Example output (one row)

```json
{
  "valid": true,
  "jobId": "130562",
  "title": "Software Engineer",
  "jobUrl": "https://www.ycombinator.com/companies/novelcare/jobs/jaYqk7J-software-engineer",
  "companyName": "Novelcare",
  "batch": "W23",
  "companyOneLiner": "Empowering every doctor and every patient to participate in research",
  "companyWebsite": "https://www.novelcare.com",
  "teamSize": 12,
  "location": "New York, NY, US / Remote (US)",
  "remote": true,
  "jobType": "Full-time",
  "role": "Engineering",
  "roleType": "Full stack",
  "salaryRange": "$150K - $210K",
  "salaryMin": 150000,
  "salaryMax": 210000,
  "salaryCurrency": "USD",
  "equityRange": "0.50% - 1.25%",
  "equityMinPct": 0.5,
  "equityMaxPct": 1.25,
  "minExperience": "3+ years",
  "visa": "US citizen/visa only",
  "sponsorsVisa": false,
  "skills": ["Amazon Web Services (AWS)", "Node.js", "PostgreSQL", "React", "TypeScript", "LLMs"],
  "postedAgo": "8 days",
  "postedDaysAgo": 8
}
```

If nothing matches, or a company page is missing, you get one row with `valid: false` and an `error` text. Such rows are not charged.

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Run it from your code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~keyword-suggest-expander/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"roles":["eng"],"remoteOnly":true,"minSalary":150000,"maxResults":50}'
```

**Python**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/keyword-suggest-expander").call(run_input={
    "roles": ["eng"], "sponsorsVisaOnly": True, "postedWithinDays": 7, "maxResults": 100,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    if job.get("valid"):
        print(job["companyName"], job["title"], job["salaryRange"], job["jobUrl"])
```

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/keyword-suggest-expander').call({
  roles: ['eng'], remoteOnly: true, minSalary: 150000, maxResults: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.filter((j) => j.valid).map((j) => `${j.companyName}: ${j.title} ${j.salaryRange || ''}`));
```

## Use with AI agents / MCP

Add this actor to Claude, Cursor or any MCP client through the Apify MCP server (`https://mcp.apify.com`) and ask: "find remote YC backend jobs paying over $160K posted this week". The agent gets clean rows with numbers, not HTML.

## Good to know

- Job age comes from YC as text ("8 days", "about 2 months"); `postedDaysAgo` turns it into days (months count as 30 days).
- `salaryMin`/`salaryMax` are in the job's own currency; check `salaryCurrency` before mixing USD, GBP, EUR or INR.
- Personal data is not collected: no founder or hiring manager names or emails.
- Related: [Y Combinator Companies Scraper](https://apify.com/dealerstealer/dataset-cleaner-converter) exports the YC directory by batch, industry and hiring status.

Not affiliated with Y Combinator.
