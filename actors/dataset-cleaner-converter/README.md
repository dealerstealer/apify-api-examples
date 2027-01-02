# Y Combinator Companies Scraper: YC Startup Directory API

Run it on Apify: https://apify.com/dealerstealer/dataset-cleaner-converter

**Export Y Combinator startups as clean JSON, CSV or Excel: by batch (W25, S26, "latest"), industry, tag, status, location, team size or hiring.** Each row has the company name, one-liner, website and domain, batch, status, stage, industry, tags, team size, hiring flag, launch date and YC profile link.

**Price: $0.89 per 1,000 companies.** Errors and empty searches are free. A whole batch of ~200 companies costs about $0.18.

- 6,400+ YC companies, the public directory mirrored daily (open-source [yc-oss/api](https://github.com/yc-oss/api))
- No login, no browser, no proxy: a run takes seconds
- `"latest"` batch shortcut, whole years (`"2025"`) and **only-new mode** for scheduled "new YC startups" alerts
- Filters read words, not letters: `AI` does not return Retail or Email, `UK` does not return Ukraine, `Canada` does not return US companies
- Company data only: no founder emails or phone numbers; emails and phone numbers inside descriptions are removed

## Who uses it

- **VCs and angels**: track every new batch, filter by industry and stage
- **Sales and partnerships**: lists of YC startups that are hiring, by city or team size
- **Recruiters and job seekers**: YC companies hiring now, by industry
- **Market research and AI agents**: "which YC companies do X?" answered from structured data

## Input

| Field | Type | Example | What it does |
|---|---|---|---|
| `batches` | list | `["W25", "latest"]` | Batches or a year (`"2025"`). Empty = all companies |
| `query` | text | `ai agents` | All words must appear in name, one-liner, description or tags. Quotes for a phrase: `"voice ai"` |
| `industries` | list | `["Fintech"]` | YC industry or sub-industry. Other words (`Developer Tools`) are looked up in the tags |
| `tags` | list | `["Robotics"]` | YC tags, by words |
| `statuses` | list | `["Active"]` | Active, Acquired, Public, Inactive |
| `location` | text | `San Francisco` | City, state, country or region: `NYC`, `California`, `UK`, `Toronto, Canada`, `Europe`, `Bay Area`, `Remote`. Several: `London; Berlin` |
| `isHiring` | checkbox | `true` | Only companies hiring now |
| `topCompaniesOnly` | checkbox | `false` | Only YC Top Companies |
| `excludeNonprofits` | checkbox | `false` | Skip nonprofits |
| `minTeamSize` / `maxTeamSize` | number | `1` / `10` | Team size range |
| `launchedWithinDays` | number | `7` | Only companies launched on YC in the last N days |
| `onlyNew` | checkbox | `true` | Only companies that appeared since the last run with the same filters |
| `stateKey` | text | `my-list` | Optional name of the only-new memory |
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
  "city": "New York City",
  "country": "United States",
  "remote": null,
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

`city` and `country` come from the first office YC lists, `locations` has all of them. `remote` is `full`, `partial`, `yes` or `null`.

Rows with `valid: false` explain a problem (unknown batch, no matches and which filter caused it) and are not charged. If no batch in your input is usable, the run stops instead of returning other companies.

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~dataset-cleaner-converter/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"batches":["latest"],"isHiring":true,"maxResults":100}'
```

**Python**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/dataset-cleaner-converter").call(
    run_input={"batches": ["W25", "S25"], "industries": ["Fintech"], "maxResults": 500}
)
for c in client.dataset(run.default_dataset_id).iterate_items():
    print(c.get("name"), c.get("batch"), c.get("website"))
```

## Use with AI agents / MCP

Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com?tools=dealerstealer/dataset-cleaner-converter`.
Then ask: "List active YC W25 fintech companies with fewer than 10 people."

## Scheduled alerts for new YC launches

Create an Apify schedule (daily or weekly) with `{"batches": ["latest"], "onlyNew": true}` and connect it to email, Slack, Google Sheets or a webhook through Apify integrations. The first run gives you the current list, later runs only the companies added since; a run with nothing new costs only the run start.

## Pricing

Pay per event: **$0.89 per 1,000 companies** returned ($0.00089 each). No monthly rent; Apify adds its standard $0.00005 per run start. Error rows and empty searches are free. You can cap spending with the run's maximum charge.

## FAQ

**Where does the data come from?** From the public Y Combinator company directory, via the open-source yc-oss/api mirror that refreshes it daily. Fields are what YC lists publicly; team size and status can lag YC's own page by a day.

**What is `launchedAt`?** The launch date shown in the YC directory for the company (YC's `launched_at`). `daysSinceLaunch` is computed from it.

**Do you return founder contact details?** No. This actor returns company-level data only; emails and phone numbers inside descriptions are removed.

**Why is `teamSize` empty for some companies?** YC lists no size (or 0) for about 260 of them.

Not affiliated with Y Combinator.
