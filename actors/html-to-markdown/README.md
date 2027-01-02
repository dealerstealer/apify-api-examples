# Website to Markdown Crawler: RAG Chunks, Only Changed Pages

Run it on Apify: https://apify.com/dealerstealer/html-to-markdown

**$0.30 per 1,000 pages. Unchanged pages, removed pages, errors and duplicates are free. No login and no third-party keys.**

Give a website, one section of it, or its `llms.txt`, such as `https://docs.example.com`. You get every page as clean Markdown: headings, lists, tables, absolute links, title, description, language, author and date. Menus, footers and ads are left out. Switch on chunks and each page is also split into pieces for a vector database.

Run it again with **Only new and changed pages** and you get just the pages, and the chunks inside them, that are new, changed or gone. Your RAG index stays up to date without embedding the whole site again.

It also converts a list of URLs, a CSV file or Google Sheet with page addresses, raw HTML, or HTML from another Actor's dataset.

## Why use it

- **Updates down to the chunk.** Every chunk has an `id` that stays the same while its text stays the same. On a changed page, `isNew` marks the chunks to embed and `removedChunkIds` lists the ones to delete.
- **Finds pages by itself.** It reads the sitemap and `llms.txt` and follows links, stays inside the section you gave, and respects robots.txt.
- **Reads llms.txt.** Give the address of an `llms.txt` file and you get exactly the pages it lists, including the smaller lists it points to. When a listed page is empty without JavaScript or answers 404, the site's own Markdown copy (`page.md`) is used instead.
- **Chunks that make sense.** They are cut at headings, paragraphs and sentences, and carry the full heading path. A long table repeats its header row in every piece; code blocks stay fenced.
- **Documentation pages stay complete.** Reader-mode extraction is made for news and drops link cards, code panels and index lists. This Actor compares its result with the main part of the page and puts the lost blocks back. On `docs.apify.com/storage`, for example, reader mode alone leaves the section "Storage types" empty; here you get its three cards with links and text.
- **Wikis and GitBook sites too.** Wikipedia articles keep their section headings and sources, without the "[edit]" links. GitBook pages come without the site menu and with their link lists. Index pages such as the PostgreSQL manual keep their full contents list.
- **Code samples stay usable.** Highlighted code from Docusaurus, Shiki, Sphinx, Rouge and GitHub becomes a fenced block with its line breaks and language. Cells that span several rows are repeated, so every value stays in its own column.
- **One file for a chat.** `combinedFile` saves all pages as one Markdown file for ChatGPT, Claude Projects or NotebookLM, at no extra charge.
- **Cheap.** Plain HTTP requests, no browser. In our test 60 pages of the Python documentation took 10 seconds.

## Pricing

| What | Price |
|---|---|
| Page converted | **$0.0003** ($0.30 per 1,000) |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Unchanged page, removed page (with `onlyChanged`) | free |
| Download error, HTTP 403/404/500, page too large, not HTML or Markdown (PDF, RSS feed, sitemap) | free |
| Empty page, or page built only by JavaScript without a Markdown copy | free |
| Duplicate address (also with `#section` or `utm_` tags), the same crawled page under two addresses, or a page of your list that the crawl meets again | free |
| Pages already returned, when the server restarts a run | free |

| Example | Pages charged | Cost |
|---|---|---|
| First run on a 1,000-page documentation site | 1,000 | about $0.30 |
| Daily run on the same site when 20 pages changed | 20 | about $0.006 |
| A list of 50,000 URLs | 50,000 | about $15 |

Set a maximum cost per run in Apify and the Actor stops before going over it. With `onlyChanged`, pages it did not reach are returned by the next run.

## Input

Use `crawlSites`, or one of `urls`, `csvUrl`, `html`, `datasetId`.

| Field | What it does |
|---|---|
| `crawlSites` | Websites or sections to crawl. `https://example.com/help` reads only pages below `/help`; `https://example.com/llms.txt` reads the pages listed there. |
| `maxPages` | Most pages to read in one run. Default 1000. Several websites in one run get equal parts; what a small one leaves goes to the others. |
| `includePaths`, `excludePaths` | Path filters, e.g. `/blog/` or `/blog/2026-*`. |
| `discovery` | `both` (sitemap, llms.txt and links, default), `sitemap`, `links` or `llms`. |
| `wholeSite` | Read the whole domain, not only the given section. |
| `followQueryLinks` | Also open links with `?` parameters. Off by default. |
| `onlyChanged` | Return only new, changed and removed pages since the previous run. |
| `monitorName` | One name per website or index, so histories do not mix. |
| `combinedFile` | Also save all pages of the run as `all-pages.md`. |
| `mode` | `article` (main content, default) or `full` (whole body without menus). |
| `outputFormat` | `markdown` (default), `text` or `both`. |
| `keepLinks`, `keepImages` | Links are kept and images dropped by default. |
| `maxCharsPerPage` | Cut the output after N characters. 0 = no limit. |
| `chunkSize`, `chunkOverlap` | Chunks of about N characters. 0 = off. |
| `urls`, `urlsText` | Single pages or Markdown files (`page.md`) to convert; links are not followed. |
| `csvUrl` | Public link to a CSV, TSV or TXT file, a Google Sheet, Dropbox or GitHub, up to 25 MB. The address column is found by itself, or name it in `urlField`. |
| `keepColumns` | Your own columns of that list or dataset, copied into `source` of every result. `["*"]` keeps all simple ones. |
| `html`, `htmlBaseUrl` | Raw HTML you already have, and its address for relative links. |
| `datasetId`, `htmlField`, `urlField` | Convert HTML saved by another Actor. Read in portions, so large datasets work too. |
| `onlyOk` | Leave out rows of failed pages. |
| `dedupe`, `timeoutSecs`, `maxPageSizeMb`, `maxConcurrency` | Safety limits. |

Example input:

```json
{
  "crawlSites": ["https://docs.apify.com/storage"],
  "maxPages": 200,
  "chunkSize": 600,
  "onlyChanged": true,
  "monitorName": "apify-storage-docs"
}
```

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output example

One row per page. This one is from a real run, shortened:

```json
{
  "url": "https://docs.apify.com/storage/dataset",
  "finalUrl": "https://docs.apify.com/storage/dataset",
  "ok": true,
  "error": null,
  "httpStatus": 200,
  "change": "new",
  "title": "Dataset | Platform | Apify Documentation",
  "language": "en",
  "mode": "article",
  "charCount": 18123,
  "wordCount": 2169,
  "contentHash": "28d0e17443a7c03c",
  "markdown": "# Dataset\n\nDataset storage enables you to ...",
  "chunks": [
    {
      "index": 2,
      "id": "34818ca9cb051f9a",
      "heading": "Dataset schema",
      "headingPath": ["Dataset", "Dataset schema"],
      "charCount": 325,
      "text": "- `fields` - JSON Schema describing each item's structure, ...",
      "isNew": true
    }
  ],
  "removedChunkIds": []
}
```

`change` is `new`, `changed` or `removed` (the page answers 404 or 410, now redirects elsewhere, or now repeats the text of another page). When nothing changed, the run returns one free row with `change: "none"`. Failed pages have `ok: false` and a plain reason in `error`.

## Keep a RAG index up to date

1. Run once with `onlyChanged: true`, a `chunkSize` and your own `monitorName`. Store every chunk under its page address plus chunk `id`.
2. Schedule the same input daily or weekly.
3. For `new` and `changed` rows, embed the chunks with `isNew: true` and delete `removedChunkIds`. For `removed` rows, delete everything stored for that address.

Keep the content, chunk and output format settings the same between runs. If you change them, every page is returned again once. Version 0.4 returns more of a documentation page and uses the heading on the page as the title line, so the first run after that update also returns every page once. Version 0.8 writes formulas and powers differently: pages with them come back once as changed.

## Run it from code

Take your token from Apify Console, Settings, API & Integrations.

curl:

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"crawlSites":["https://docs.apify.com/storage"],"maxPages":20,"chunkSize":2000}'
```

Python (`pip install -U apify-client`, version 3 or newer):

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/html-to-markdown").call(run_input={
    "crawlSites": ["https://docs.apify.com/storage"],
    "chunkSize": 2000,
    "onlyChanged": True,
    "monitorName": "apify-storage-docs",
})
for page in client.dataset(run.default_dataset_id).iterate_items():
    print(page["change"], page["url"], len(page.get("chunks") or []))
```

Node.js (`npm install apify-client`):

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/html-to-markdown').call({
  crawlSites: ['https://docs.apify.com/storage'],
  chunkSize: 2000,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((page) => page.title));
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/html-to-markdown
```

Then ask, for example: *"Read the docs at https://docs.apify.com/storage and explain how datasets work."* To read one page, the agent sends `{"urls": ["https://example.com/post"], "keepLinks": false, "maxCharsPerPage": 30000}`.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0003 per page converted) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"crawlSites":["https://docs.apify.com/storage"],"maxPages":20}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Who uses it

- Developers who feed documentation, help centers and blogs into a RAG index
- AI agent builders who need a page or a small site as text
- Support teams that keep a chatbot in step with their help center
- Content teams that move HTML pages into Markdown

## Honest limits

- **No JavaScript.** Pages that build their text in the browser come back as a free error row, unless the site's `llms.txt` names a Markdown copy. Use a browser-based Actor for those and send its HTML here through `datasetId`.
- **No proxies and no way around blocks.** Sites that refuse automated requests return HTTP 403 or 429, free. Public pages only.
- **robots.txt is respected in crawls.** Pages it closes are left out, and the log says how many. Single `urls` are opened as you list them.
- **At most 5 pages of one website at a time.** A Crawl-delay in robots.txt is followed, up to 10 seconds. Timeouts, HTTP 429 and server errors are tried once more; when the site asks for a pause, the crawl waits up to 60 seconds.
- If a website does not answer under the address you give, it is tried once with `www.` and once without https. `finalUrl` shows the address that was read.
- If the address you give redirects to another host, such as `example.com/docs` to `docs.example.com/introduction`, the crawl reads the matching section there, not only that page.
- Main-content detection uses Mozilla Readability plus a check against the main part of the page. It can keep a bit too much or too little on unusual layouts. Try `mode: "full"` then.
- The memory for `onlyChanged` holds the latest 50,000 pages per `monitorName`. A changed link address alone does not count as a change, and neither do random sample ids that a page prints anew on every load (`ch_3Mml...` in the Stripe docs). When we improve the text extraction, a page whose text comes out differently is returned once as changed.
- For very large sites raise the run timeout. The Actor stops shortly before it and keeps what it has.

## Privacy

Pages are read only to convert them. Results go to your own dataset; with `onlyChanged`, page addresses and text fingerprints are kept in a key-value store in your account.

## More tools from us
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [Image OCR: image to text in 100+ languages](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
