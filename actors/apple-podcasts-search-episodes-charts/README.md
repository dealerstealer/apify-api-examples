# UK Companies House Lookup: company profiles, SIC codes and overdue filings

**Run it on Apify (no setup, pay per result):** https://apify.com/datatools_lab/apple-podcasts-search-episodes-charts

> The Apify store address keeps an older slug (`apple-podcasts-search-episodes-charts`) from a previous version of this actor. It is the UK Companies House Lookup; the slug does not change what it does.

**Give it UK company numbers or company names. Get back one clean JSON row per company from the official Companies House register:** status, type, incorporation or dissolution date, registered office address and postcode, SIC codes with descriptions, previous names, accounts and confirmation statement deadlines, **overdue flags and days left until each deadline**.

**Price: $1.00 per 1,000 companies** ($0.001 per company returned, plus the standard Apify start fee of $0.00005 per run). Not-found numbers, errors and companies removed by your filters are free. No API key, no login.

## Who uses it

- **Accountants and bookkeepers** looking for active companies with overdue accounts or confirmation statements (`overdueOnly`).
- **Sales and lead-gen teams** building UK B2B lists by SIC code (e.g. `62` software, `4321` electricians) and checking that a company is still active.
- **KYC, onboarding and credit teams** verifying a supplier or customer number, status and registered address in bulk.
- **AI agents** that need a quick "is this UK company real and active?" check.

## What makes it different

- **Deadline fields are computed for you:** `accountsOverdue`, `confirmationStatementOverdue`, `daysUntilAccountsDue`, `daysUntilConfirmationStatementDue`, `companyAgeYears`.
- **Filters are free:** `activeOnly`, `overdueOnly` and `sicCodePrefixes` drop companies before you pay for them.
- **Company data only:** no officer or person records, so the output is safe to load into a CRM.
- **Simple input:** paste numbers in any form (`445790`, `sc702856`, a register URL) or plain names.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `companyNumbers` | list of strings | – | Company numbers or register URLs. Short numbers are padded to 8 characters. |
| `searchQueries` | list of strings | – | Company names or keywords to search on the register. |
| `maxResultsPerQuery` | integer | 20 | Companies per search query (1–100). |
| `fullProfile` | boolean | true | Open each search result for SIC codes, deadlines and overdue flags. Off = search list fields only (faster). |
| `activeOnly` | boolean | false | Skip dissolved and closed companies (free). |
| `overdueOnly` | boolean | false | Only active companies with overdue accounts or confirmation statement (others free). |
| `sicCodePrefixes` | list of strings | – | Keep companies whose SIC code starts with one of these (others free). |

### Example input

```json
{
  "companyNumbers": ["00445790", "SC702856"],
  "searchQueries": ["greggs"],
  "maxResultsPerQuery": 5,
  "activeOnly": false
}
```

### Example output (real row, 20 Dec 2026)

```json
{
  "valid": true,
  "companyNumber": "00445790",
  "companyName": "TESCO PLC",
  "companyStatus": "Active",
  "companyType": "Public limited Company",
  "incorporatedOn": "1947-11-27",
  "dissolvedOn": null,
  "companyAgeYears": 79,
  "registeredOfficeAddress": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
  "postcode": "AL7 1GA",
  "sicCodes": ["47110"],
  "sicActivities": [{ "code": "47110", "description": "Retail sale in non-specialised stores with food, beverages or tobacco predominating" }],
  "accountsLastMadeUpTo": "2026-02-28",
  "accountsNextMadeUpTo": "2027-02-26",
  "accountsNextDueBy": "2027-08-26",
  "accountsOverdue": false,
  "daysUntilAccountsDue": 249,
  "confirmationStatementLastDate": "2026-06-18",
  "confirmationStatementNextDate": "2027-06-18",
  "confirmationStatementDueBy": "2027-07-02",
  "confirmationStatementOverdue": false,
  "daysUntilConfirmationStatementDue": 194,
  "previousNames": [
    { "name": "TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY", "from": "1981-12-14", "to": "1983-08-25" },
    { "name": "TESCO STORES (HOLDINGS) LIMITED", "from": "1947-11-27", "to": "1981-12-14" }
  ],
  "registerUrl": "https://find-and-update.company-information.service.gov.uk/company/00445790",
  "checkedAt": "2026-12-20T09:00:00.000Z"
}
```

A number that does not exist returns `{"valid": false, "companyNumber": "...", "error": "Company number not found on the Companies House register"}` and is not charged.

## How much does it cost?

You pay only for companies returned: **$0.001 each = $1.00 per 1,000** (plus $0.00005 per run start).

> Note: on the pricing card this event may still show the old title "Podcast or episode returned" - it is charged once per company returned.

| Run | Companies returned | Cost |
|---|---|---|
| Check 50 supplier numbers | 50 | $0.05 |
| 500 active IT companies from searches | 500 | $0.50 |
| 5,000 numbers from a CRM export | 5,000 | $5.00 |

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~apple-podcasts-search-episodes-charts/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companyNumbers":["00445790"],"searchQueries":["greggs"],"maxResultsPerQuery":5}'
```

**Python**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/apple-podcasts-search-episodes-charts").call(
    run_input={"searchQueries": ["plumbing leeds"], "activeOnly": True, "overdueOnly": True, "maxResultsPerQuery": 50}
)
for c in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(c["companyNumber"], c["companyName"], c.get("accountsNextDueBy"), c.get("accountsOverdue"))
```

### Node.js

```bash
npm install apify-client
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/apple-podcasts-search-episodes-charts').call({
  "companyNumbers": ["00445790", "SC702856"],
  "searchQueries": ["greggs"],
  "maxResultsPerQuery": 5,
  "activeOnly": false
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP

Add the actor to Claude, Cursor or any MCP client through the Apify MCP server:

```
https://mcp.apify.com?tools=datatools_lab/apple-podcasts-search-episodes-charts
```

The agent can then ask: *"Is UK company 00445790 active and are its accounts overdue?"* and gets the JSON row above.

## Data source and limits

- Data comes from the public, logged-out Companies House register pages (find-and-update.company-information.service.gov.uk). Companies House does not check the accuracy of what companies file.
- The actor returns company-level data only. It does not return officers, persons with significant control or any personal contact data.
- Search returns what the register's own name search returns (20 per page, up to 100 per query here).
- Requests are spaced politely; very large lists take a few minutes.

## FAQ

**Do I need a Companies House API key?** No.

**Why is a company missing from my output?** It was removed by `activeOnly`, `overdueOnly` or `sicCodePrefixes` (free), or the number was not found (a free `valid:false` row explains why).

**How is "overdue" decided?** For active companies: the register marks it overdue, or the "due by" date is before today (UTC).
