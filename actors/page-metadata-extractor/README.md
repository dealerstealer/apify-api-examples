# Page Metadata Extractor: Open Graph, Twitter Card, JSON-LD

**$0.50 per 1,000 pages · failed pages, errors and duplicates are free · no login, no API key · press Start: the prefilled example returns metadata for 2 pages in a few seconds.**

**Call this when you need the title, description, preview image, author, dates or structured data of a list of web pages.** It reads URLs, bare domains, raw HTML or another Actor's dataset and pulls out all their metadata.

**What you get:** one clean JSON row per page: title, description, canonical URL, language, author, dates, preview image, favicon, Open Graph, Twitter Card, schema.org JSON-LD, hreflang and RSS feeds.

**What it costs: $0.50 per 1,000 pages ($0.0005 per page with metadata), plus Apify's $0.00005 start charge per run.** Download errors, HTTP errors (403/404/5xx), non-HTML files, empty pages, anti-bot pages and duplicate URLs are free.

## Who uses it
- Developers building link previews and bookmark tools
- SEO teams auditing titles, descriptions, canonicals and Open Graph at scale
- Content and RAG pipelines that need clean titles, dates and authors for each URL
- AI agents that need a quick summary card for a link

## What you get for each page

| Field | What it is |
|---|---|
| `title`, `titleTag` | Best title (`<title>`, else og:title / twitter:title / first H1) and the exact `<title>` |
| `description` | Meta description, else og:description / twitter:description |
| `canonicalUrl` | Absolute canonical URL (from the page or the `Link` HTTP header) |
| `language`, `siteName` | `<html lang>` / content-language / og:locale; og:site_name |
| `author`, `publishedAt`, `modifiedAt` | From meta tags, JSON-LD, parse.ly or `<time datetime>` (dates exactly as written on the page). Reviewers, commenters and list entries are not mistaken for the page's own author or date; several authors are joined with commas |
| `image` | Absolute preview image (og:image → twitter:image → JSON-LD image) |
| `favicon`, `icon` | Declared favicon (or `/favicon.ico`) and the largest declared icon |
| `openGraph`, `twitter` | The main og:* and twitter:* values |
| `jsonLdTypes`, `jsonLd` | Every schema.org `@type` found (Product, NewsArticle, Organization…) and the parsed JSON-LD blocks |
| `hreflang`, `feeds` | Language alternates and RSS/Atom/JSON feeds |
| `keywords`, `robots`, `themeColor`, `h1` | Other useful tags |
| `issues` | Plain-English problems: missing title or description, title > 60 chars, description > 160 chars, no og:title, no og:image, no twitter:card, no canonical, no page language, `noindex` (robots or googlebot tag, or the X-Robots-Tag HTTP header), invalid JSON-LD |
| `ok`, `error`, `httpStatus`, `finalUrl` | Status of each page; failed pages say why |

Example output (shortened):

```json
{
  "url": "https://www.theverge.com/23752959/apple-vision-pro-headset-hands-on-demo-impressions",
  "ok": true,
  "title": "Apple’s Vision Pro hands-on: the Retina display moment for headsets - The Verge",
  "description": "I tried Apple’s new Vision Pro headset, and just like the introduction of the iPhone 4 over a decade ago, there’s no going back from here.",
  "canonicalUrl": "https://www.theverge.com/23752959/apple-vision-pro-headset-hands-on-demo-impressions",
  "language": "en",
  "author": "Alex Heath",
  "publishedAt": "2023-06-07T20:54:26.829Z",
  "image": "https://cdn.vox-cdn.com/thumbor/.../DSC00889.jpg",
  "jsonLdTypes": ["NewsArticle", "Person", "Organization", "ImageObject"],
  "issues": ["Title is 79 characters (search engines usually show ~60)."]
}
```

## Input

- `urls` — list of page links or domains (main field for API and AI agents). Several links in one line, with a comma or a space between them, are split.
- `urlsText` — the same, pasted one per line or separated by spaces or commas (handy in the Console).
- `html` + `htmlBaseUrl` — HTML you already have; nothing is downloaded.
- `csvUrl` — pages from a public CSV, TSV or TXT link, a Google Sheet, Dropbox or GitHub (up to 25 MB). The column with the links is found by itself, or name it in `urlField`.
- `datasetId` (+ `htmlField`, `urlField`) — read pages from another Actor's dataset. Items with HTML are processed directly; items with only a URL are downloaded.
- Options: `includeJsonLd` (default on), `includeRawTags` (every meta tag as found), `onlyOk`, `dedupe`, `maxPages`, `maxConcurrency`, `timeoutSecs`, `maxPageSizeMb`.

```json
{ "urls": ["https://www.theverge.com/23752959/apple-vision-pro-headset-hands-on-demo-impressions"] }
```

## How it works and honest limits

- Plain HTTP download, **no browser and no proxy** — fast and cheap (about 5 ms of parsing per page; 256 MB memory is enough).
- Pages that build their metadata only with JavaScript, or that block bots (Cloudflare challenge, 403/429), return `ok: false` and are **free**. Use your own browser-based crawler for those and pass its HTML via `datasetId`.
- Only the first `maxPageSizeMb` (default 3 MB) of a page is read; metadata is almost always near the top.
- Dates are returned exactly as the page writes them, not reformatted.
- A page that answers with HTTP 5xx or 429, or drops the connection, is tried once more. A bare domain that has no HTTPS is also tried over `http://`.
- Rows arrive in the order pages finish; `inputIndex` gives the position in your input.
- Safe restarts: if Apify moves the run to another server, it continues where it stopped and does not charge delivered rows again.
- For thousands of pages, set a longer run timeout (for example 3,600 seconds). If the time runs out, you keep what was read plus a free note row; resurrect the run to continue.
- The Actor reads only what the page publishes for search engines and link previews. It does not collect personal data.
- Your "maximum cost per run" is respected exactly: the run stops before it would go over.

## Pricing: you pay only for pages with metadata

| What | Price |
|---|---|
| Page with metadata extracted (URL, raw HTML or dataset item) | **$0.0005** |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Download error, timeout, HTTP 403/404/429/5xx | free |
| Not an HTML page (PDF, image, JSON, RSS feed, XML sitemap) | free |
| Empty page or bot-challenge page | free |
| Duplicate URL in the same run | free |

Set a maximum cost per run in Apify and the Actor stops before going over it.

A failed page looks like this and is not charged:

```json
{ "inputIndex": 1, "url": "https://example.com/missing", "finalUrl": "https://example.com/missing", "ok": false, "error": "HTTP 404", "httpStatus": 404, "title": null, "description": null }
```

## How much does it cost to extract page metadata?

You pay $0.0005 for each page that returned metadata, plus Apify's start fee of $0.00005 per run (256 MB memory is enough, so usually one start event). Failed downloads, HTTP errors, non-HTML files and duplicate URLs cost nothing.

| Example run | Pages | Cost |
|---|---|---|
| Quick test (prefilled input) | 2 | about $0.001 |
| Link previews for a newsletter archive | 1,000 | $0.50 |
| SEO audit of a large site | 20,000 | $10.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Run it from code
curl (returns the rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~page-metadata-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://www.theguardian.com/international","https://apify.com"]}'
```

Python:
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/page-metadata-extractor").call(run_input={"urls":["https://www.theguardian.com/international","https://apify.com"]})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row.get("url"), row.get("title"), row.get("image"))
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

This Actor works as a tool in Claude, Cursor and other MCP clients via the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/page-metadata-extractor
```

Then ask, for example: *"Get the title, description and preview image for these 20 links."* The agent calls the Actor with:

```json
{ "urls": ["https://example.com/article"], "includeJsonLd": false }
```

Tips for agents: `includeJsonLd: false` keeps rows small; `issues` is a ready-made SEO checklist; if `ok` is false, `error` says why (free).

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0005 per page metadata extracted) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~page-metadata-extractor/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://www.theguardian.com/international","https://apify.com"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Typical uses

- Link previews / unfurling for chat apps, CMSs and newsletters.
- SEO audits at scale: missing titles, descriptions, canonicals, og:image, invalid structured data.
- Enrich a list of URLs from another scraper with titles, images and publish dates.
- Find which schema.org types (Product, Recipe, JobPosting, Event…) a site publishes.

## FAQ

**Does it run JavaScript?** No. Pages are fetched with a plain HTTP request, which is why it is fast and cheap. Most sites put their metadata in the HTML for search engines and link previews, so this covers the large majority of pages.

**Can I use HTML I already have?** Yes. Put it in `html` (and `htmlBaseUrl` so relative links become absolute), or point `datasetId` at another Actor's dataset with an `html` field. Nothing is downloaded then.

**What does the `issues` field check?** Missing title or description, titles over 60 and descriptions over 160 characters, no og:title or og:image, no twitter:card, no canonical, no page language, `noindex` (also when it is sent only as an HTTP header) and invalid JSON-LD.

**Are dates normalized?** No. `publishedAt` and `modifiedAt` are returned exactly as the page writes them.

**How do I cap the cost?** Set a maximum cost per run in Apify, or add `maxTotalChargeUsd` to the API call. The run stops before it would go over.

## More tools from us
- [URL & HTML to Markdown for LLMs](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Website Screenshot: URL or HTML to image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000 screenshots
- [Sitemap URL Extractor](https://apify.com/dealerstealer/sitemap-url-extractor) – $0.20 per 1,000 URLs
- [URL Status & Redirect Checker](https://apify.com/dealerstealer/url-status-redirect-checker) – $0.30 per 1,000 URLs
- [Website Tech Stack Detector](https://apify.com/dealerstealer/website-tech-stack-detector) – $1 per 1,000 sites

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/page-metadata-extractor').call({ urls: ['https://stripe.com', 'apify.com'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
