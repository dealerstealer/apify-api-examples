# Email Validator: MX/DNS, Disposable & Typo Check

**Run it on Apify:** https://apify.com/dealerstealer/email-validator-mx-check (pay per result, no subscription)

Call this when you need to clean an email list before importing it or sending to it: syntax, domain MX/DNS, disposable, role and free-provider flags, plus typo suggestions. Input: a list of emails, a CSV or Google Sheets link, or a dataset. Output: one JSON item per email with a `verdict` (valid / risky / invalid / unknown) and a plain `reason`. Cost: $0.0002 per email checked ($0.20 per 1,000); bad syntax, DNS errors and duplicates are free.

It never connects to mail servers and never sends any email. That makes it fast, cheap and safe for your sending reputation, but it also means it cannot prove that a specific mailbox exists (see "Honest limits").

## Pricing: $0.20 per 1,000 checked emails

| What | Price |
|---|---|
| Email with a verdict (valid, risky or invalid after DNS check) | **$0.0002** |
| Bad syntax (no @, spaces, illegal characters...) | free |
| `unknown` (DNS lookup failed, retry later) | free |
| Duplicate address in the same run | free |
| Image file names picked up by scrapers instead of an address | free |
| Empty list, dataset or file that cannot be read, wrong `emailField` | free, one row with an `error` text |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |

With `onlyValid: true` you pay only for the valid emails that are returned. Set a max cost per run in Apify and the Actor stops when it is reached. If Apify restarts a run in the middle, rows that are already saved are not checked or charged again.

## What is checked

1. **Syntax** – the rules real providers use: one `@`, length limits, allowed characters, no double dots, valid domain and TLD. Messy cells are cleaned first: a display name around the address, `mailto:` links, quotes, trailing commas, invisible spaces, scraper leftovers such as `%20`. A cell with several addresses is split into rows. International domains (non-Latin letters) are converted to punycode.
2. **Domain mail server (MX/DNS)** – does the domain exist, does it publish MX records, does it refuse mail with a "null MX" (like `example.com`), or does it only have a website (A record) and no mail server. One lookup per unique domain per run, over DNS-over-HTTPS (Cloudflare, Google as backup).
3. **Disposable / temporary email** – 121,000+ known throwaway domains (mailinator.com, 10minutemail.com, subdomains of 33mail.com...) from the open-source `disposable-email-domains` list.
4. **Role addresses** – shared inboxes such as `info@`, `support@`, `sales@`, `noreply@`.
5. **Free providers** – gmail.com, yahoo.com, outlook.com, icloud.com, ukr.net, gmx.de... vs. company domains (useful for B2B lead scoring).
6. **Typos** – the domain `gmial.com` → `gmail.com`, `yahoo.con` → `yahoo.com`, `gmail` without an ending → `gmail.com`. Real companies with a similar name (small.com, grain.com) are not flagged.
7. **Gmail rules** – Gmail names have 6-30 letters, digits and dots, so a Gmail name with an underscore cannot exist and is `invalid`.
8. **Mail host** – Google Workspace, Microsoft 365, Zoho, Proofpoint, Mimecast, GoDaddy... detected from the MX records.

### Verdicts

| verdict | meaning |
|---|---|
| `valid` | Syntax OK, domain has a mail server, not disposable, not a role address, no likely typo. |
| `risky` | Domain can receive mail, but the address is disposable, a role inbox, a likely typo, a too short Gmail name, on a parked domain, or the domain has no MX (A record only). |
| `invalid` | Bad syntax, the domain does not exist, has no mail server, says it accepts no email, or Gmail does not allow such a name. |
| `unknown` | DNS lookup failed or timed out. Free; run it again later. |

## Input

| Field | What it does |
|---|---|
| `emails` | List of addresses, any messy format. Up to 100,000 per run. |
| `datasetId` + `emailField` | Read emails from another Actor's dataset (e.g. a lead scraper). `emailField` defaults to `email`; nested fields (`contact.email`) and arrays of emails work. |
| `csvUrl` | Public link to a CSV, TSV or TXT list, up to 25 MB: Google Sheets (shared as "Anyone with the link"), Dropbox, GitHub or a direct file link. The email column is found automatically. |
| `keepColumns` | Columns of your dataset or file to copy into every result row, e.g. `["firstName", "company"]`, or `["*"]` for all simple columns. Free. |
| `dedupe` | Return each address once (default on; repeats are free). |
| `onlyValid` | Return (and charge) only `valid` rows (default off). |
| `maxConcurrency` | Parallel DNS lookups, default 20. |
| `emailsText` | For people using the Apify Console: paste a spreadsheet column, one email per line (the sample emails are then ignored). API users and AI agents should use `emails`. |

```json
{ "csvUrl": "https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv", "keepColumns": ["name", "title"] }
```

Clean a lead list in Google Sheets and keep the names and companies:

```json
{ "csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit#gid=0", "keepColumns": ["First Name", "Company"], "onlyValid": true }
```

Each row then also has `"source": { "First Name": "Jane", "Company": "Acme" }`, ready for your CRM. Excel files: save as CSV first.

## Output (one item per email)

Real answer for an address at `example.com`, a reserved domain that refuses all mail (the fields `input` and `email`, which hold the address as given and as cleaned, are left out here):

```json
{
  "inputIndex": 0,
  "verdict": "invalid",
  "reason": "Domain says it accepts no email (null MX)",
  "syntaxValid": true,
  "domain": "example.com",
  "localPart": "jane",
  "hasMx": false,
  "acceptsMail": false,
  "mxRecords": [],
  "mxProvider": null,
  "disposable": false,
  "role": false,
  "freeProvider": false,
  "didYouMean": null
}
```

Rows come in the order of your list. Every item has the same fields; missing values are `null` or `false`. `inputIndex` is the position in your input list (blank cells count; with a dataset it is the item number, with a file the data row without the header), so you can join results back to your spreadsheet.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~email-validator-mx-check/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"csvUrl":"https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv","keepColumns":["name","title"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/email-validator-mx-check").call(run_input={"csvUrl": "https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv", "keepColumns": ["name", "title"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/email-validator-mx-check').call({ csvUrl: 'https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv', keepColumns: ['name', 'title'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`email`, `emailList`, `fileUrl`): they are read as the matching field here, and the last line of the run says how each one was read.

Add the Actor as a tool in the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/email-validator-mx-check
```

Example call input: `{"csvUrl": "https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv"}`. Bad rows come back as `verdict: "invalid"` with a `reason`; the run still succeeds and syntax errors are not charged.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0002 per email checked) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~email-validator-mx-check/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"csvUrl":"https://github.com/codeforamerica/ohana-api/blob/master/data/sample-csv/contacts.csv","keepColumns":["name","title"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Honest limits

- **No SMTP mailbox check.** `valid` means the address is well-formed and its domain can receive mail. It does not prove that the mailbox exists at that domain. Catch-all detection also needs SMTP and is not done. For a typical list this removes most hard bounces caused by typos, dead domains and fake signups, but not all of them.
- Disposable and free-provider lists are good but never complete; new throwaway domains appear daily.
- Typo suggestions cover the most common consumer mail domains only. A suggestion is a hint; the original address is never changed.
- This is a list-hygiene tool. It does not find emails, scrape websites or send mail. Use it only for addresses you are allowed to process.

## FAQ

**Why is it so cheap?** No mail servers are contacted, so a check is one DNS lookup per domain plus local computation. 10,000 emails usually finish in well under a minute.

**Is any data sent to third parties?** Only domain names (never full addresses) are sent to the public DNS resolvers of Cloudflare and Google.
