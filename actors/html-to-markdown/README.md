# URL & HTML to Markdown for LLMs and RAG: Clean, Cheap, Bulk

Convert URLs, raw HTML or another Actor's dataset into clean, LLM-ready Markdown: main content only, real tables, absolute links, metadata, optional RAG chunks. Bulk lists welcome. $0.30 per 1,000 pages; failed pages are free.

**Run it on Apify:** https://apify.com/dealerstealer/html-to-markdown

[![html-to-markdown actor](https://apify.com/actor-badge?actor=dealerstealer/html-to-markdown)](https://apify.com/dealerstealer/html-to-markdown)

**$0.30 per 1,000 pages · failed pages, errors and duplicates are free · no logins or third-party keys (an Apify token is needed only for API calls) · nothing required: press Start and the prefilled example returns Markdown in a few seconds.**

Call this when you need web pages as clean Markdown for an LLM, a RAG index or search. Input: page URLs, a piece of raw HTML, or another Actor's dataset that already contains HTML. Output: one JSON item per page with the main content as Markdown (headings, lists, real tables, absolute links), plus title, description, language, author, date and optional RAG chunks. Cost: **$0.0003 per page** ($0.30 per 1,000); failed pages and bad inputs are free.

## Why use it

- **Main content only.** Menus, cookie banners, footers and ads are dropped using Mozilla Readability, the engine behind Firefox Reader View. Pages without an article (home pages, lists, tables) automatically fall back to the whole page body.
- **Tables stay tables.** HTML tables become Markdown tables: merged cells are expanded, lists inside cells are flattened, `|` characters are escaped, image-only rows are removed.
- **Convert what you already scraped.** Point `datasetId` at the output of a Cheerio, Playwright or any other scraper that saved an `html` field and get Markdown without downloading the pages again.
- **Cheap.** No browser: it uses a plain HTTP request and pure computation.

## Pricing: you pay only for pages that gave text

| What | Price |
|---|---|
| Page converted (URL, raw HTML or dataset item) | **$0.0003** |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Download error, timeout, HTTP 403/404/500, page too large | free |
| Not an HTML page (PDF, image, JSON, plain text) | free |
| Empty page or page rendered only by JavaScript | free |
| Duplicate URL in the same run | free |

Set a maximum cost per run in Apify and the Actor stops before going over it.

## Honest limits

- **No browser, no JavaScript.** Pages that build their content with JavaScript (many web apps and some online shops) come back with `ok: false` and the error "No readable text found … rendered by JavaScript". They are not charged. For those, use a browser-based Actor and send its HTML here via `datasetId`.
- **No anti-bot bypass and no proxies.** Sites that block automated requests return `HTTP 403` or `429` (free). Only public pages; no logins.
- **Readability is a heuristic.** On unusual layouts it can keep a bit too much or too little. Use `mode: "full"` to convert the whole body instead.
- Up to 5 MB of HTML per page by default (`maxPageSizeMb`, up to 50 MB).

## Input

Use one or more of `urls`, `html`, `datasetId`.

| Field | What it does |
|---|---|
| `urls` | List of page URLs. |
| `urlsText` | Same, as text with one URL per line (for pasting by hand). |
| `html` | Raw HTML (full page or fragment). `htmlBaseUrl` makes its relative links absolute. |
| `datasetId` | Dataset with HTML to convert. `htmlField` (default `html`, dots for nested fields) and `urlField` (default `url`). Items with only a URL are downloaded. |
| `mode` | `article` (main content, default) or `full` (whole body without scripts, menus, header, footer). |
| `outputFormat` | `markdown` (default), `text` or `both`. |
| `keepLinks` / `keepImages` | Links as `[text](https://…)` (default on), images as `![alt](https://…)` (default off). |
| `maxCharsPerPage` | Cut output after N characters. 0 = no limit (default). |
| `chunkSize`, `chunkOverlap` | RAG chunks of about N characters (0 = off, default). |
| `onlyOk` | Leave out rows for failed pages. Default false. |
| `dedupe` | Download each URL once. Default true. |
| `timeoutSecs`, `maxPageSizeMb`, `maxConcurrency`, `maxPages` | Safety limits (30 s, 5 MB, 10 parallel, 1,000 pages). |

Example input:

```json
{
  "urls": ["https://en.wikipedia.org/wiki/Markdown", "https://example.com/"],
  "mode": "article",
  "chunkSize": 2000
}
```

Convert another Actor's output:

```json
{ "datasetId": "YOUR_DATASET_ID", "htmlField": "html", "urlField": "url" }
```

## Output example

```json
{
  "inputIndex": 0,
  "url": "https://www.bbc.com/news/world-us-canada-33646704",
  "finalUrl": "https://www.bbc.com/news/world-us-canada-33646704",
  "ok": true,
  "error": null,
  "httpStatus": 200,
  "title": "Obama admits US gun laws are his 'biggest frustration' - BBC News",
  "description": "President Barack Obama tells the BBC his failure to pass",
  "language": "en",
  "canonicalUrl": "http://www.bbc.com/news/world-us-canada-33646704",
  "author": "BBC News",
  "publishedAt": "2015-07-24T05:36:09+01:00",
  "siteName": "BBC News",
  "mode": "article",
  "charCount": 5405,
  "wordCount": 866,
  "tableCount": 0,
  "linkCount": 6,
  "truncated": false,
  "markdown": "# Obama admits US gun laws are his 'biggest frustration'\n\nPresident Barack Obama has admitted that his failure to pass \"common sense gun safety laws\" in the US is the greatest frustration of his presidency. …",
  "text": null
}
```

A failed page looks like this and is not charged:

```json
{ "inputIndex": 3, "url": "https://example.com/missing", "ok": false, "error": "HTTP 404", "httpStatus": 404, "markdown": null, "text": null }
```

Every row has the same fields; unknown values are `null`.

## Who uses it
- RAG and LLM developers who need web pages as clean Markdown for an index
- AI agent builders passing a page to a model without HTML noise
- Content teams moving existing HTML pages into Markdown

## How much does it cost to convert web pages to Markdown?

You pay $0.0003 for each page that gave readable text, plus Apify's start fee of $0.00005 per run (1 GB memory). Failed downloads, HTTP errors, non-HTML files and duplicate URLs cost nothing.

| Example run | Pages | Cost |
|---|---|---|
| Quick test (prefilled input) | 2 | about $0.0007 |
| A documentation site | 1,000 | $0.30 |
| A RAG index refresh | 50,000 | $15.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Run it from code
Replace `YOUR_APIFY_TOKEN` with your token from Apify Console → Settings → API & Integrations.

curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://en.wikipedia.org/wiki/Markdown","https://example.com/"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/html-to-markdown").call(run_input={"urls": ["https://en.wikipedia.org/wiki/Markdown", "https://example.com/"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/html-to-markdown
```

Then ask, for example: *"Read https://example.com/blog/post and summarize it."* The agent calls the Actor with:

```json
{ "urls": ["https://example.com/blog/post"], "maxCharsPerPage": 30000, "keepLinks": false }
```

Tips for agents: `keepLinks: false` and `maxCharsPerPage` save tokens; `charCount` tells you how long the full page is; if `ok` is false with a JavaScript error, the page needs a browser.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0003 per page converted) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://en.wikipedia.org/wiki/Markdown","https://example.com/"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Privacy

Pages are downloaded only to convert them during the run and are stored nowhere except your own run's dataset. Nothing is sent to third-party services.

## FAQ

**Does it run JavaScript?** No. Pages are fetched with a plain HTTP request, which is why it is fast and cheap. Pages that only render with JavaScript come back as a free error row.

**Can I convert HTML I already have?** Yes. Put it in `html` (and optionally `htmlBaseUrl` so relative links become absolute). It is charged as one page.

**Can it read another Actor's results?** Yes. Give `datasetId` of a dataset whose items contain HTML, e.g. from a crawler.

**Do I get chunks for embeddings?** Yes, turn on RAG chunks and every item also gets a list of text chunks with their heading path.

**Is anything stored or sent elsewhere?** No. Pages are converted in the run and saved only to your own dataset.

## More tools from us
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [Image OCR: image to text in 100+ languages](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
