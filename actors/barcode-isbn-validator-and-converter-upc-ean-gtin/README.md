# Barcode & ISBN Validator and Converter (UPC, EAN, GTIN)

Validate UPC, EAN, GTIN-14, ISBN-10/13 and ISSN codes, fix check digits and Excel-damaged codes, convert between formats. Clean JSON, no API keys, instant, built for LLM agents. Pay only for valid codes. For sellers, librarians and data teams.

**Run it on Apify:** https://apify.com/dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin

## Price
**$0.30 per 1,000** (Code validated: $0.0003 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- **Marketplace feeds** (Amazon, Google Merchant, eBay, Shopify, Walmart) reject listings with a wrong GTIN check digit. Find the bad rows before you upload.
- **Excel ate your zeros**: `36000291452` (11 digits) comes back as UPC-A `036000291452`, flagged `fixedLeadingZeros: true`. Only done when the check digit then matches.
- **One key for everything**: every barcode is also returned as a 14-digit `gtin14`, so UPC `036000291452` and EAN `0036000291452` match in your database.
- **Books**: ISBN-10 ↔ ISBN-13 both ways, including `X` check digits, plus the language/country group.

## Input
| Field | Type | Description |
|---|---|---|
| `codes` | array | Product or book codes in any common format: UPC-A (12 digits), EAN-13, EAN-8, GTIN-14, ISBN-10, ISBN-13, ISSN. Dashes, spaces and prefixes like "ISBN " are fine, e.g. ["036000291452", "978-0-306-40615-7", "0028-0836"]. Up to… |
| `type` | string | Default "auto". Set "issn" when your list has ISSNs written without a dash (8 digits would otherwise be read as EAN-8). Set "gtin" to read 10-character values as barcodes, not ISBN-10. Set "isbn" to mark non-book barcodes as… |
| `fixLeadingZeros` | boolean | If a code is too short (e.g. 11 digits instead of a 12-digit UPC), add the missing leading zeros when the check digit then matches. Such items have fixedLeadingZeros: true. Default: true. |
| `dedupe` | boolean | Codes that are the same after conversion (e.g. UPC "036000291452" and EAN "0036000291452") are returned once. Duplicates are not charged. Default: true. |
| `onlyValid` | boolean | If true, invalid inputs are left out of the dataset (they are never charged either way). Default: false. |
| `codesText` | string | Human-only alternative to codes: paste a spreadsheet column, one code per line (semicolons, commas and tabs also split). API users and AI agents: use codes. You need codes or codesText (or both). |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~barcode-isbn-validator-and-converter-upc-ean-gtin/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"codesText":"036000291452\n978-0-306-40615-7\n4006381333931"}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin").call(run_input={"codesText": "036000291452\n978-0-306-40615-7\n4006381333931"})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin').call({"codesText":"036000291452\n978-0-306-40615-7\n4006381333931"});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin
