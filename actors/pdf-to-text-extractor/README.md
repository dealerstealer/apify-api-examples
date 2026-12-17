# PDF to Text Extractor & Parser: Bulk PDF URLs, LLM-ready

Bulk PDF parser: PDF links in, clean text out. Full text or chosen pages, page count, title, author and dates per PDF. arXiv and paper pages are followed to the PDF. $2 per 1,000 PDFs, not per page; failed or scanned PDFs are free.

**Run it on Apify:** https://apify.com/dealerstealer/pdf-to-text-extractor

## Price
**$2 per 1,000** (PDF extracted: $0.002 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- RAG and LLM developers who need the text of PDFs for an index
- Analysts and researchers extracting text from reports and papers
- Automation builders processing invoices, manuals and forms that are available by URL

## Input
| Field | Type | Description |
|---|---|---|
| `pdfUrls` | array | Links to PDF files, one per item. Direct .pdf links work best. arXiv /abs/ pages and paper pages with a citation_pdf_url tag are followed to their PDF. Example: ["https://arxiv.org/abs/1706.03762"]. Up to 5,000 per run. Provide… |
| `pdfUrlsText` | string | Optional alternative for people pasting a list by hand: one URL per line. Added to pdfUrls. Agents should use pdfUrls. |
| `pageRange` | string | Which pages to extract, e.g. "1-3,5,10-" ("10-" means page 10 to the end). Empty = all pages. Default: all pages. |
| `maxCharsPerPdf` | integer | Cut the text after this many characters (saves tokens for LLM use). 0 = no limit. Example: 20000. Default: 0. charCount always shows the full length. |
| `includePages` | boolean | Also return a "pages" array with the text of each page separately. Default: false. |
| `onlyOk` | boolean | Skip rows for URLs that failed (download error, not a PDF, no text layer). Default: false, so you see why each URL failed. |
| `dedupe` | boolean | Process each URL once per run. Duplicates are skipped and not charged. Default: true. |
| `password` | string | Password for encrypted PDFs (used for all URLs in the run). Leave empty for normal PDFs. |
| `maxPdfSizeMb` | integer | Larger files are skipped (free). Default: 25. |
| `timeoutSecs` | integer | Default: 60. |
| `maxConcurrency` | integer | How many PDFs to process at the same time. Default: 4. |
| `maxPdfs` | integer | Safety cap on the number of URLs processed. Default: 1000. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~pdf-to-text-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"pdfUrls":["https://arxiv.org/abs/1706.03762"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/pdf-to-text-extractor").call(run_input={"pdfUrls": ["https://arxiv.org/abs/1706.03762"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/pdf-to-text-extractor').call({"pdfUrls":["https://arxiv.org/abs/1706.03762"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/pdf-to-text-extractor` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/pdf-to-text-extractor
