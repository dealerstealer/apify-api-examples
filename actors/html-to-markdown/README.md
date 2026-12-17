# URL & HTML to Markdown for LLMs and RAG: Clean, Cheap, Bulk

Convert URLs, raw HTML or another Actor's dataset into clean, LLM-ready Markdown: main content only, real tables, absolute links, metadata, optional RAG chunks. Bulk lists welcome. $0.30 per 1,000 pages; failed pages are free.

**Run it on Apify:** https://apify.com/dealerstealer/html-to-markdown

## Price
**$0.30 per 1,000** (Page converted: $0.0003 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- RAG and LLM developers who need web pages as clean Markdown for an index
- AI agent builders passing a page to a model without HTML noise
- Content teams moving existing HTML pages into Markdown

## Input
| Field | Type | Description |
|---|---|---|
| `urls` | array | Web pages to convert, one per item. Example: ["https://en.wikipedia.org/wiki/Markdown"]. Pages are fetched with a plain HTTP request (no browser, no JavaScript). Use this, or html, or datasetId. |
| `urlsText` | string | Optional alternative for people pasting a list by hand: one URL per line. Added to urls. Agents should use urls. |
| `html` | string | HTML you already have (a full page or a fragment). Converted without any download. Charged as one page. |
| `htmlBaseUrl` | string | Optional: the page address of the raw HTML, used to turn relative links like /about into full links. |
| `datasetId` | string | Apify dataset whose items contain HTML (for example the output of a Cheerio or Playwright scraper). Each item with HTML in htmlField is converted; items with only a URL in urlField are downloaded. Read-only access is granted just… |
| `htmlField` | string | Field name with the HTML in each dataset item. Dots for nested fields, e.g. "page.html". Default: html. |
| `urlField` | string | Field name with the page URL in each dataset item (used for absolute links, or downloaded when there is no HTML). Default: url. |
| `mode` | string | "article" uses Mozilla Readability (the Firefox Reader View engine) to keep only the main content; pages without an article (home pages, lists, tables) automatically fall back to the whole body. "full" converts the whole body… |
| `outputFormat` | string | "markdown" keeps headings, lists, links and tables (best for LLMs). "text" is plain text. Default: markdown. |
| `keepLinks` | boolean | Keep links as [text](https://...) with absolute URLs. Turn off to save LLM tokens. Default: true. |
| `keepImages` | boolean | Keep images as ![alt](https://...). Default: false. |
| `maxCharsPerPage` | integer | Cut the output after this many characters (saves LLM tokens). 0 = no limit. charCount always shows the full length. Default: 0. |
| `chunkSize` | integer | If above 0, also return "chunks": the Markdown split at headings and paragraphs into pieces of about this many characters, each with its heading. Example: 2000. Default: 0 (off). |
| `chunkOverlap` | integer | Characters from the end of one chunk repeated at the start of the next (max half of chunkSize). Default: 0. |
| `onlyOk` | boolean | Leave out rows for pages that failed. Default: false, so you see why each page failed. |
| `dedupe` | boolean | Download each URL once per run. Duplicates are skipped and not charged. Default: true. |
| `timeoutSecs` | integer | Default: 30. |
| `maxPageSizeMb` | integer | Larger pages are skipped (free). Default: 5. |
| `maxConcurrency` | integer | How many pages to process at the same time. Default: 10. |
| `maxPages` | integer | Safety cap on the number of pages processed. Default: 1000. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://en.wikipedia.org/wiki/Markdown","https://example.com/"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/html-to-markdown").call(run_input={"urls": ["https://en.wikipedia.org/wiki/Markdown", "https://example.com/"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/html-to-markdown').call({"urls":["https://en.wikipedia.org/wiki/Markdown","https://example.com/"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/html-to-markdown` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/html-to-markdown
