# Dataset Cleaner & Converter (CSV, JSON, Excel)

**Run it on Apify:** https://apify.com/dealerstealer/dataset-cleaner-converter  
**Price:** $0.0002 per clean row returned ($0.20 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

Call this to clean a messy table before you use it: remove duplicates, trim spaces, lowercase emails, flatten nested JSON and convert between CSV, JSON, JSONL and Excel. Input: rows as JSON (`items`), file links (`fileUrls`), Apify dataset IDs or pasted text. Output: one tidy row per item (same columns in every row) plus a free `OUTPUT.csv` (and optional `OUTPUT.xlsx`). Cost: $0.0002 per clean output row ($0.20 per 1,000); duplicates, empty rows and unreadable lines are free.

## What it does

1. **Loads** rows from any mix of: a JSON array, CSV/TSV/JSON/JSONL/XLSX links, Apify datasets (e.g. a scraper's output) or pasted text. Delimiter and format are detected automatically.
2. **Flattens** nested JSON: `{"address":{"city":"Kyiv"}}` → `address.city`. Arrays become `tags.0`, `tags.1` or one joined cell (`"a, b"`).
3. **Cleans** every value: trims and collapses spaces (also non-breaking and zero-width ones), empty text → `null`, lowercases anything that looks like an email and strips `mailto:`. Optional: strip HTML, normalize URLs, convert `"12.50"` → `12.5`.
4. **Removes duplicates** — by whole row or by the columns you name (`dedupeBy: ["email"]`). Comparison ignores case, extra spaces, `http(s)://`, `www.` and trailing `/`, so `Acme.com/` and `https://www.acme.com` match.
5. **Shapes** the table: keep/reorder columns, drop columns, rename (`"E-mail=email"`), drop rows missing required fields, drop empty columns.
6. **Exports**: rows to the dataset (download as JSON, CSV, Excel, XML from Apify), plus `OUTPUT.csv` (formula-safe, opens in Excel with UTF-8) and optional `OUTPUT.xlsx` in the key-value store. A `SUMMARY` record tells you rows in/out, duplicates removed and any file that could not be loaded.

Pure computation: no proxy, no browser, no API key. Fast and cheap to run.

## Input

All fields are optional, but give at least one source (`items`, `fileUrls`, `datasetIds` or `text`).

| Field | What it is |
|---|---|
| `items` | Array of objects to clean. Best for API calls and AI agents. |
| `fileUrls` | Public links to CSV, TSV, JSON, JSONL or XLSX files (max 20 MB each). |
| `datasetIds` | Apify dataset IDs, e.g. the output of another actor run. |
| `text` | Pasted CSV/TSV/JSON/JSONL (for manual use). |
| `dedupeBy` | Columns that define a duplicate, e.g. `["email"]`. Empty = whole row. |
| `removeDuplicates` | `true` (default). |
| `columns` | Keep only these columns, in this order. |
| `dropColumns` | Remove these columns. |
| `rename` | `["old=new", ...]` |
| `requireFields` | Drop rows where any of these columns is empty. |
| `flatten` / `arrayMode` | `true` / `index` (default) or `join`. |
| `trimWhitespace`, `emptyToNull`, `normalizeEmails` | `true` by default. |
| `normalizeUrls`, `stripHtml`, `coerceTypes`, `dropEmptyColumns` | `false` by default. |
| `fileFormat`, `csvDelimiter`, `sheetName` | Override auto-detection. |
| `exportXlsx` | Also save `OUTPUT.xlsx` (free). |

Example:
```json
{
  "fileUrls": ["https://example.com/leads.csv"],
  "dedupeBy": ["email"],
  "rename": ["E-mail=email"],
  "requireFields": ["email"],
  "normalizeUrls": true
}
```

## Output

One item per clean row, with your own columns. Every row has the same keys (missing values are `null`), so it imports cleanly into a sheet or database:

```json
{ "name": "Acme Inc", "email": "sales@acme.com", "website": "https://acme.com", "address.city": "Kyiv" }
```

Key-value store: `OUTPUT.csv` (always), `OUTPUT.xlsx` (if `exportXlsx`), `SUMMARY`:
```json
{ "inputRows": 7, "outputRows": 6, "chargedRows": 6, "duplicatesRemoved": 1, "emptyRowsRemoved": 0,
  "missingRequiredRemoved": 0, "unparseableLinesRemoved": 0, "columns": ["..."], "loadErrors": [], "csvUrl": "..." }
```

## Pricing (pay per event)

| Event | Price | When |
|---|---|---|
| `row-cleaned` | $0.0002 | One clean row written to the output dataset. |
| — | free | Duplicates, empty rows, rows missing required fields, unreadable JSONL lines, CSV/XLSX export, files that fail to load. |

10,000 clean rows = $2. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. You can set a maximum charge per run; the actor then saves only as many rows as the limit allows and stops cleanly.

## Honest limits

- **Max 100,000 rows per run** and 20 MB per file. Up to 100k simple rows fit in the default memory.
- **Emails are only normalized, not verified.** This actor does not check that a mailbox exists and never sends email.
- Duplicate detection is exact after normalization; it does not do fuzzy matching ("Acme Inc" vs "Acme Incorporated" are different).
- Old `.xls` (Excel 97) files are not supported — save as `.xlsx` or CSV.
- Excel formulas are read as their last saved result; dates come out as ISO strings (`2001-05-01T00:00:00.000Z`).
- Your data is processed only inside your own run and is not stored by us.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~dataset-cleaner-converter/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"name":"  Acme   Inc ","email":"SALES@ACME.COM","website":"acme.com"},{"name":"Acme Inc","email":"sales@acme.com","website":"https://acme.com/"}]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/dataset-cleaner-converter").call(run_input={"items": [{"name": "  Acme   Inc ", "email": "SALES@ACME.COM", "website": "acme.com"}, {"name": "Acme Inc", "email": "sales@acme.com", "website": "https://acme.com/"}]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/dataset-cleaner-converter').call({"items":[{"name":"  Acme   Inc ","email":"SALES@ACME.COM","website":"acme.com"},{"name":"Acme Inc","email":"sales@acme.com","website":"https://acme.com/"}]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

Add this actor as a tool through the Apify MCP server:
`https://mcp.apify.com?tools=dealerstealer/dataset-cleaner-converter`

Example call input: `{"items": [{"email": " SALES@ACME.COM "}, {"email": "sales@acme.com"}], "dedupeBy": ["email"]}` → one row, `sales@acme.com`, cost $0.0002.

Runs with limited permissions, no Standby, light memory, so it works with Apify agentic payments and prepaid tokens.

## Typical uses

- Clean and dedupe leads from several scraper runs before importing them into a CRM.
- Turn a nested JSON API dump into a flat CSV/Excel file.
- Merge several CSV/Excel exports into one table with the same columns.
- Prepare tidy rows for a database, Google Sheets or an LLM pipeline.
