# Y Combinator Companies Scraper: YC Startup Directory API

Run it on Apify: https://apify.com/dealerstealer/dataset-cleaner-converter

**Export Y Combinator startups as clean JSON, CSV or Excel: by batch (W25, S26, "latest"), industry, tag, status, location, team size or hiring.** Each row has the company name, one-liner, website and domain, batch, status, stage, industry, tags, team size, hiring flag, launch date and YC profile link.

**Price: $0.89 per 1,000 companies**, plus Apify's $0.00005 start charge per run. Errors and empty searches are free. A whole batch of ~200 companies costs about $0.18.

- 6,400+ YC companies, the public directory mirrored daily (open-source [yc-oss/api](https://github.com/yc-oss/api))
- No login, no browser, no proxy: a run takes seconds
- `"latest"` batch shortcut and `launchedWithinDays` for scheduled "new YC launches" alerts
- Company data only: no founder emails or phone numbers; emails inside descriptions are removed

## Who uses it

- **VCs and angels**: track every new batch, filter by industry and stage
- **Sales and partnerships**: lists of YC startups that are hiring, by city or team size
- **Recruiters and job seekers**: YC companies hiring now, by industry
- **Market research and AI agents**: "which YC companies do X?" answered from structured data

## Input

| Field | Type | Example | What it does |
|---|---|---|---|
| `batches` | list | `["W25", "latest"]` | Batches to export. Empty = all companies |
| `query` | text | `ai agents` | All words must appear in name, one-liner, description or tags |
| `industries` | list | `["Fintech"]` | YC industry or sub-industry (partial match) |
| `tags` | list | `["Robotics"]` | YC tags (partial match) |
| `statuses` | list | `["Active"]` | Active, Acquired, Public, Inactive |
| `location` | text | `San Francisco` | Text in location or region |
| `isHiring` | checkbox | `true` | Only companies hiring now |
| `topCompaniesOnly` | checkbox | `false` | Only YC Top Companies |
| `excludeNonprofits` | checkbox | `false` | Skip nonprofits |
| `minTeamSize` / `maxTeamSize` | number | `1` / `10` | Team size range |
| `launchedWithinDays` | number | `7` | Only companies launched on YC in the last N days |
| `includeDescription` | checkbox | `true` | Add the long description |
| `maxResults` | number | `100` | Stop after N companies (newest launch first) |

### Example input

```json
{
  "batches": ["W25"],
  "industries": ["Healthcare"],
  "statuses": ["Active"],
  "minTeamSize": 2,
  "maxResults": 50
}
```

### Example output (one row, real data)

```json
{
  "valid": true,
  "name": "Valkai",
  "oneLiner": "Agent systems for life sciences",
  "website": "https://www.valkai.com/",
  "websiteDomain": "valkai.com",
  "ycUrl": "https://www.ycombinator.com/companies/valkai",
  "batch": "Winter 2025",
  "batchSeason": "Winter",
  "batchYear": 2025,
  "status": "Active",
  "stage": "Growth",
  "industry": "Healthcare",
  "subindustry": "Healthcare",
  "industries": ["Healthcare"],
  "tags": ["Medical Devices", "Biotech"],
  "locations": "New York City, NY, USA",
  "regions": ["United States of America", "America / Canada"],
  "teamSize": 17,
  "isHiring": false,
  "topCompany": false,
  "nonprofit": false,
  "formerNames": [],
  "launchedAt": "2026-12-09",
  "daysSinceLaunch": 12,
  "logoUrl": "https://bookface-images.s3.amazonaws.com/small_logos/121062e55a8bde25b1939ebfcb44d123ec566fa5.png",
  "slug": "valkai",
  "ycId": 30280,
  "description": "Valkai deploys agent systems that accelerate the world's largest pharma, biotech, and medical device companies."
}
```

Rows with `valid: false` explain a problem (unknown batch format, no matches) and are not charged.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~dataset-cleaner-converter/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"batches":["latest"],"isHiring":true,"maxResults":100}'
```

**Python**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/dataset-cleaner-converter").call(
    run_input={"batches": ["W25", "S25"], "industries": ["Fintech"], "maxResults": 500}
)
for c in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(c.get("name"), c.get("batch"), c.get("website"))
```

**Node.js**

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/dataset-cleaner-converter').call({ batches: ['latest'], maxResults: 300 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((c) => `${c.name} (${c.batch}) ${c.website}`).join('\n'));
```

## Use with AI agents / MCP

Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com?tools=dealerstealer/dataset-cleaner-converter`.
Then ask: "List active YC W25 fintech companies with fewer than 10 people."

## Scheduled alerts for new YC launches

Create an Apify schedule (daily or weekly) with `{"launchedWithinDays": 7}` and connect it to email, Slack, Google Sheets or a webhook through Apify integrations.

## Pricing

Pay per event: **$0.89 per 1,000 companies** returned ($0.00089 each), plus Apify's $0.00005 start charge per run. No monthly rent. Error rows and empty searches are free. You can cap spending with the run's maximum charge.

## FAQ

**Where does the data come from?** From the public Y Combinator company directory, via the open-source yc-oss/api mirror that refreshes it daily. Fields are what YC lists publicly; team size and status can lag YC's own page by a day.

**What is `launchedAt`?** The launch date shown in the YC directory for the company (YC's `launched_at`). `daysSinceLaunch` is computed from it.

**Do you return founder contact details?** No. This actor returns company-level data only.

Not affiliated with Y Combinator.
