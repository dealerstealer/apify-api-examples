# Barcode & ISBN Validator and Converter (UPC, EAN, GTIN)

**Run it on Apify:** https://apify.com/dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin (pay per result, no subscription)

Call this when you need to check whether product or book codes are correct and convert them between formats. Input: a list of UPC (A and E) / EAN / GTIN / ISBN / ISSN codes in any format. Output: one JSON item per code with `valid`, the detected type, GTIN-14, EAN-13, UPC-A, ISBN-10/13, ISSN and the GS1 issuing country. Cost: **$0.0003 per valid code** ($0.30 per 1,000); invalid codes and duplicates are free.

It runs offline (pure math, nothing is sent anywhere), handles 100,000 codes per run, and fixes the classic spreadsheet problem where Excel drops the leading zero of a UPC.

## Why you would use it

- **Marketplace feeds** (Amazon, Google Merchant, eBay, Shopify, Walmart) reject listings with a wrong GTIN check digit. Find the bad rows before you upload.
- **Excel ate your zeros**: `36000291452` (11 digits) comes back as UPC-A `036000291452`, flagged `fixedLeadingZeros: true`. Book lists too: `306406152` comes back as ISBN `0306406152`. Only done when the check digit then matches.
- **Short UPC-E codes** from small packs (`04252614`) are expanded to the full UPC-A `042100005264`, and a UPC-A that has a short form also returns it in `upcE`.
- **One key for everything**: every barcode is also returned as a 14-digit `gtin14`, so UPC `036000291452` and EAN `0036000291452` match in your database.
- **Books**: ISBN-10 ↔ ISBN-13 both ways, including `X` check digits, plus the language/country group.
- **Cases and pallets**: a GTIN-14 like `10012345678902` also gives the single item inside (`baseItemGtin13`).

## Pricing: you pay only for valid codes

| What | Price |
|---|---|
| Valid code, returned with all formats | **$0.0003** ($0.30 per 1,000) |
| Invalid code, empty line, text that is not a code | free |
| Duplicate (same product after conversion) | free |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |

Set a max cost per run in Apify and the Actor stops when it is reached (it never returns more paid results than your limit covers).

## Input

| Field | What it does |
|---|---|
| `codes` | List of codes (you need `codes` or `codesText`; field names of other tools such as `barcodes`, `upc` or `isbns` are read too). Dashes, spaces, prefixes like `ISBN-13: ` or `UPC-A `, `="036000291452"`, GS1 text like `(01)10012345678902` and spreadsheet values like `012345678905.0` are fine. Several codes in one entry (`036000291452, 4006381333931`) are split, and a product link gives the code in it. A code with text around it (`036000291452 Coke 12 oz`, `#036000291452`, `978-0-306-40615-7 (hardcover)`) is found when the text holds exactly one full code with a correct check digit; `note` then says so. Up to 100,000 per run. |
| `type` | `auto` (default), `gtin`, `isbn` or `issn`. Use `issn` if your ISSNs have no dash (8 digits are otherwise read as EAN-8 or UPC-E). Use `gtin` for product lists: 10-digit values are then UPCs that lost two zeros, not ISBN-10. Use `isbn` for book lists: non-book barcodes are marked invalid. |
| `fixLeadingZeros` | Restore leading zeros lost in Excel (default on). One lost zero is restored in any mode; two or more only when `type` is `gtin`, `isbn` or `issn`, because short numbers such as SKUs pass a check digit by luck 1 time in 10. |
| `dedupe` | Return each product once (default on). |
| `onlyValid` | Leave invalid inputs out of the results (default off). |
| `codesText` | For people using the Apify Console: paste a spreadsheet column, one code per line. Codes on the same line share one `inputIndex`. The 3 sample codes in this box are ignored when you fill in `codes`. API users and AI agents should use `codes`. |

```json
{ "codes": ["036000291452", "36000291452", "978-0-306-40615-7", "0028-0836", "4006381333932"] }
```

## Output (one item per code)

```json
{
  "inputIndex": 2,
  "input": "978-0-306-40615-7",
  "valid": true,
  "type": "ISBN-13",
  "reason": null,
  "note": null,
  "fixedLeadingZeros": false,
  "gtin14": "09780306406157",
  "gtin13": "9780306406157",
  "upcA": null,
  "upcE": null,
  "ean8": null,
  "isbn10": "0306406152",
  "isbn13": "9780306406157",
  "issn": null,
  "ismn": null,
  "checkDigit": "7",
  "expectedCheckDigit": "7",
  "gs1Prefix": "978",
  "gs1Country": null,
  "gs1Organization": "Bookland (ISBN)",
  "isbnGroup": "0",
  "isbnArea": "English language",
  "restrictedCirculation": false,
  "packagingIndicator": null,
  "baseItemGtin13": null
}
```

Invalid example: `{ "input": "4006381333932", "valid": false, "type": "EAN-13", "reason": "Wrong check digit: got 2, expected 1.", "gtin14": null, ... }` — `expectedCheckDigit` helps you spot typos.

Every item has the same fields; missing values are `null`. Converted fields are `null` for invalid codes on purpose, so a bad code never looks usable. `inputIndex` is the position in your input list (0-based, blank rows counted; `codes` first, then `codesText` lines; a single pasted line counts code by code), for joining results back to your spreadsheet. All-zero placeholders like `000000000000`, dates, phone numbers and IP addresses are invalid and free.

The run totals (valid, invalid, duplicates, charged, not processed) are in the `SUMMARY` record of the key-value store. If Apify restarts a run, codes already in the results are not charged again.

Supported: UPC-A (12), UPC-E (8, starting with 0 or 1), EAN-13, EAN-8, GTIN-14, ISBN-10, ISBN-13 (978/979), ISMN (979-0), ISSN (and 977 ISSN barcodes). The 2- or 5-digit add-on next to a book or magazine barcode is left out and mentioned in `note`.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~barcode-isbn-validator-and-converter-upc-ean-gtin/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"codesText":"036000291452\n978-0-306-40615-7\n4006381333931"}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin").call(run_input={"codesText": "036000291452\n978-0-306-40615-7\n4006381333931"})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add the Actor as a tool in the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin
```

Example call input: `{"codes": ["036000291452", "978-0-306-40615-7"]}`. Bad rows come back as `valid: false` with a `reason`; the run still succeeds and they are not charged.

## What this Actor does NOT do (honest limits)

- It does **not** look up product names, brands, prices or book titles. "Valid" means the length and check digit are correct, not that the code was ever assigned to a real product.
- `gs1Country` is the country of the GS1 office that issued the company prefix (where the brand registered its barcodes), **not** where the product was made.
- Codes starting with 2 (UPC 2xx/4xx, EAN 200-299, EAN-8 0xx/2xx) are in-store / variable-weight codes: valid digits but not unique worldwide. They are flagged `restrictedCirculation: true`.
- An 8-digit code starting with 0 can be read as UPC-E or as an in-store EAN-8. If both check digits match, UPC-E is returned.
- ISBN group names cover the common groups only (best effort); unknown groups return `null`.
- Excel values in scientific notation (`7.61E+11`) have already lost digits and cannot be recovered; they are returned invalid with an explanation.

## Data and license

No external data. The GS1 prefix table and ISBN group names are facts from the public GS1 and International ISBN Agency lists; check-digit rules are the public GS1, ISO 2108 (ISBN) and ISO 3297 (ISSN) algorithms.

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin').call({ codes: ['036000291452', '978-0-306-40615-7'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
