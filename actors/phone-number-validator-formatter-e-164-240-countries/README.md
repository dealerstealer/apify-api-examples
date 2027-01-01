# Phone Number Validator & Formatter (E.164, 240 countries)

**Run it on Apify:** https://apify.com/dealerstealer/phone-number-validator-formatter-e-164-240-countries (pay per result, no subscription)

Call this to validate and normalize phone numbers to E.164 (offline, 240 countries). $0.0005 per valid number; invalid/duplicates free.

Input: a list of phone numbers in any format, a **CSV or Google Sheets link**, or an **Apify dataset** (for example a Google Maps or lead scraper run). Output: one JSON item per number with `valid`, `e164`, international and national format, country, line type (mobile / landline / toll-free / VoIP...) a plain `reason` when invalid and a `note` when the number was repaired. Runs in seconds, no API key, nothing is sent to third parties.

The phone column is found by itself, each row can have its own country, and your own columns (name, company) can be copied into the result, so the cleaned list goes straight back to your CRM.

## Pricing: you pay only for valid numbers

| What | Price |
|---|---|
| Valid number, returned normalized | **$0.0005** ($0.50 per 1,000) |
| Invalid number, empty line, text that is not a phone | free |
| Duplicate (same number after normalization) | free |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |

Set a max cost per run in Apify and the Actor stops when it is reached; the run status then says how many numbers were not returned. If Apify moves a run to another server, rows you already have are not charged again.

## Input

| Field | What it does |
|---|---|
| `phoneNumbers` | List of numbers in any format. Two or more numbers in one cell (`0171 2345678, 0049 30 901820` or `202-456-1111 or 202-456-1414`) are split into separate rows, also with labels (`T: 202-456-1111 F: 202-456-1112`). WhatsApp links (`https://wa.me/447400123456`) and the letter O typed instead of a zero are read too. Up to 100,000 numbers per run. |
| `defaultCountry` | Country for numbers written without `+`: a code (`US`, `GB`, `DE`), a name in 11 languages (`Germany`, `España`) a three-letter code (`DEU`) or a calling code (`+49`). Default `US`. An unknown country stops the run with a clear error (nothing charged). Numbers with `+` or `00` are detected automatically. |
| `csvUrl` | Public link to a CSV, TSV or TXT list, up to 25 MB: Google Sheets (shared as "Anyone with the link"), Dropbox, GitHub or a direct file link. Excel files: save as CSV first. |
| `datasetId` | ID of an Apify dataset, the output of another Actor. |
| `phoneField` | Column or field with the number. Default `phone`: the right one (`Mobile`, `phoneNumber`, `phones`...) is found automatically and the run status names it. Several: `phone, mobile`. Nested: `contact.phone`. |
| `countryField` | Column with the country of each row (`DE`, `Germany`, `+49`), used for numbers without `+`. Empty cells use `defaultCountry`. Left empty, a column named like `countryCode` or `country` is used by itself, and the run status says so. |
| `keepColumns` | Your own columns to copy into `source`, e.g. `["name", "company"]`, or `["*"]` for all simple ones. Free. |
| `assumeMissingPlus` | For lists where the `+` was lost (`380671234567`, common in WhatsApp and CRM exports). A number that is not valid in the default country is read as an international number (default off; when off, the free `reason` tells you which rows this would fix). |
| `dedupe` | Return each number once (default on). Turn it off to get a row for every input. |
| `onlyValid` | Leave invalid inputs out of the results (default off). |
| `phoneNumbersText` | For people using the Apify Console: paste a spreadsheet column, one number per line. API users and AI agents should use `phoneNumbers`. |

Give at least one of `phoneNumbers`, `csvUrl`, `datasetId` or `phoneNumbersText`.

Field names common in other Actors work too: `phones`, `phone` and `numbers` are read as `phoneNumbers`, `country` as `defaultCountry`. The last line of the run says how each one was read.

Accepted messy formats include `(202) 456-1111`, `202.456.1111`, `1-202-456-1111`, `0049 30 901820`, `tel:+33 1 42 68 53 00`, `Phone: 202 456 1111`, `212-555-0100 ext. 42`, `1-800-FLOWERS`, Arabic and full-width digits, old Mexican mobiles (`+52 1 55 ...`), and spreadsheet exports like `2024561111.0`. IP addresses and numbers that Excel cut to `2.02456E+09` are reported as invalid, free.

```json
{ "phoneNumbers": ["(202) 456-1111", "+44 20 7946 0958", "555-1234"], "defaultCountry": "US" }
```

A contact list from a file, with your own columns kept:

```json
{ "csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit", "phoneField": "mobile", "countryField": "country", "keepColumns": ["name", "company"] }
```

Phones from a Google Maps scraper run:

```json
{ "datasetId": "YOUR_DATASET_ID", "keepColumns": ["title", "website"] }
```

Places from several countries can stay in one dataset. A Google Maps row holds `countryCode` and `phoneUnformatted` next to `phone`, so `089 21800` in a German row becomes `+498921800` and `312 345 6789` in an Italian row becomes `+393123456789`, not a US number.

## Output (one item per number)

```json
{
  "inputIndex": 0,
  "input": "(202) 456-1111",
  "valid": true,
  "possible": true,
  "reason": null,
  "e164": "+12024561111",
  "international": "+1 202 456 1111",
  "national": "(202) 456-1111",
  "country": "US",
  "countryCallingCode": "+1",
  "nationalNumber": "2024561111",
  "extension": null,
  "type": "fixed_line_or_mobile",
  "uri": "tel:+12024561111",
  "note": null
}
```

Invalid example: `{ "inputIndex": 2, "input": "555-1234", "valid": false, "reason": "Wrong length for this country (too short)", "e164": null, ... }`

Every item has the same fields; missing values are `null`. `inputIndex` is the position in your input list (from 0, blank lines count; numbers split out of one cell share it), so you can join results back to your spreadsheet. `note` says what was repaired: a missing `+`, letters turned into digits, or the old Mexican `1`. Formatted fields are `null` for invalid numbers on purpose, so a bad number never looks usable.

Rows from a file or dataset also have `column` (where the number was read) and, with `keepColumns`, `source`: `"column": "mobile", "source": { "name": "Zoë", "company": "Acme" }`. If a link or dataset cannot be read, you get one free row whose `error` says why. When two people share a number, only the first row is returned; turn `dedupe` off to keep both.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~phone-number-validator-formatter-e-164-240-countries/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"phoneNumbers":["(202) 456-1111","+44 20 7946 0958","+380 67 123 4567"],"defaultCountry":"US"}'
```

Python (`pip install "apify-client<3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/phone-number-validator-formatter-e-164-240-countries").call(run_input={"phoneNumbers": ["(202) 456-1111", "+44 20 7946 0958", "+380 67 123 4567"], "defaultCountry": "US"})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add the Actor as a tool in the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/phone-number-validator-formatter-e-164-240-countries
```

Example call input: `{"phoneNumbers": ["(202) 456-1111", "+380 67 123 4567"]}`. Bad rows come back as `valid: false` with a `reason`; the run still succeeds and they are not charged.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0005 per valid phone number) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~phone-number-validator-formatter-e-164-240-countries/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"phoneNumbers":["(202) 456-1111","+44 20 7946 0958","+380 67 123 4567"],"defaultCountry":"US"}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## What this Actor does NOT do (honest limits)

- It does **not** call or text the number and does **not** check if it is currently active, who owns it, or which carrier it was ported to. "Valid" means the number matches the official numbering plan of its country (Google's open-source libphonenumber rules).
- In the US and Canada, landlines and mobiles share number ranges, so the type is usually `fixed_line_or_mobile`.
- No WhatsApp checks and no owner lookups. If you need those, use a live-lookup Actor; run this one first to clean the list cheaply.

## Typical uses

- Clean CRM / lead / order exports before import
- Convert everything to E.164 for SMS platforms, Twilio, HubSpot, Salesforce
- Remove duplicates written in different formats
- Split mobile vs. landline vs. toll-free numbers

## Speed

Pure computation: about 50,000 numbers in under 30 seconds on the smallest memory setting.
