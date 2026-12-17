# Word, PowerPoint & Excel to Markdown (DOCX, PPTX, XLSX, ODT)

Office file links in, clean Markdown or plain text out: headings, lists, real tables, slide notes, sheets. Optional RAG chunks. $0.002 per document; failed files are free.

**Run it on Apify:** https://apify.com/dealerstealer/office-to-markdown

## Price
**$2 per 1,000** (Document converted: $0.002 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- RAG and LLM developers turning Word, PowerPoint and Excel files into Markdown for indexing
- Knowledge-base and search teams converting document archives that are available by URL
- Automation builders (n8n, Make, Zapier) who need the text of an Office file in a workflow

## Input
| Field | Type | Description |
|---|---|---|
| `fileUrls` | array | Public links to .docx, .pptx, .xlsx, .odt, .odp or .ods files, one per item. The format is detected from the file itself, so links without an extension work too. Example: ["https://example.com/report.docx"]. Up to 5,000 per run. |
| `fileUrlsText` | string | Optional alternative for people pasting a list by hand: one URL per line. Added to fileUrls. Agents should use fileUrls. |
| `outputFormat` | string | "markdown" keeps headings, lists and tables (best for LLMs). "text" is plain text with tab-separated table cells. "both" returns both fields. Default: markdown. |
| `includeNotes` | boolean | PowerPoint: add each slide's speaker notes as a "> Notes:" line. Default: true. |
| `maxRowsPerSheet` | integer | Excel / ODS: rows returned per sheet (after the header row). Longer sheets get a note "more rows not shown". Default: 1000. |
| `maxCharsPerFile` | integer | Cut the output after this many characters (saves LLM tokens). 0 = no limit. charCount always shows the full length. Example: 20000. Default: 0. |
| `chunkSize` | integer | If above 0, also return "chunks": the Markdown split at headings and paragraphs into pieces of about this many characters, each with its heading. Example: 2000. Default: 0 (off). |
| `chunkOverlap` | integer | Characters from the end of one chunk repeated at the start of the next (max half of chunkSize). Default: 0. |
| `onlyOk` | boolean | Leave out rows for files that failed (download error, unsupported format, empty). Default: false, so you see why each URL failed. |
| `dedupe` | boolean | Process each URL once per run. Duplicates are skipped and not charged. Default: true. |
| `maxFileSizeMb` | integer | Larger files are skipped (free). Default: 25. |
| `timeoutSecs` | integer | Default: 60. |
| `maxConcurrency` | integer | How many files to process at the same time. Default: 4. |
| `maxFiles` | integer | Safety cap on the number of URLs processed. Default: 1000. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~office-to-markdown/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"fileUrls":["https://raw.githubusercontent.com/apache/poi/trunk/test-data/document/SampleDoc.docx","https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/office-to-markdown").call(run_input={"fileUrls": ["https://raw.githubusercontent.com/apache/poi/trunk/test-data/document/SampleDoc.docx", "https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/office-to-markdown').call({"fileUrls":["https://raw.githubusercontent.com/apache/poi/trunk/test-data/document/SampleDoc.docx","https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/office-to-markdown` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/office-to-markdown
