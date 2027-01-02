# Sitemap URL Extractor: All Page URLs, lastmod, Only New

**$0.20 per 1,000 URLs · duplicates, filtered-out URLs, already-seen URLs and failed sitemaps are free · can also read sites without a sitemap · no login, no API key · only one field needed: press Start and the prefilled example (apify.com) lists its sitemap URLs.**

Call this when you need every page URL of a website before crawling, for an SEO audit, or to catch new pages. Input: a website or a sitemap URL (sitemaps are found via robots.txt, nested indexes and .gz files are followed; with `crawlIfNoSitemap: true` a site without a sitemap is read by following its links). Output: one JSON row per page URL with `lastmod`, `changefreq`, `priority`, image URLs and hreflang alternates. Cost: **$0.0002 per URL** ($0.20 per 1,000) plus Apify's start fee of $0.00005 per GB of memory, once per run. Turn on **Only new URLs** and schedule it daily to be told about every new page, product or article a site publishes.

## What it does

- **Finds the sitemaps for you.** Reads `Sitemap:` lines from `robots.txt`; if there are none, tries `/sitemap.xml`, `/sitemap_index.xml`, `/sitemap-index.xml`, `/wp-sitemap.xml` and `/sitemap.txt`. Or give a sitemap URL directly. Give a section (`https://site.com/blog/` or `https://site.com/blog`) and you get only the URLs under `/blog/` (sitemaps inside that folder are tried first, then files named after it: for `https://www.ikea.com/us/en/` the `en-US` files are read before the other countries).
- **Follows the whole tree.** Sitemap indexes inside indexes (up to 5 levels), gzip files (`.xml.gz`, with or without the right headers), plain-text sitemaps, and RSS/Atom feeds used as sitemaps.
- **No sitemap? Let it follow links.** Many small and older sites have no sitemap. Turn on `crawlIfNoSitemap` and the Actor opens the start page, follows the links on the same website and returns every page that really opens (up to `maxCrawlPages`, 200 by default), with `sitemapType: "crawl"` and the page the link was `foundOn`. robots.txt is obeyed, dead links are not returned and not charged.
- **Reads the extra tags.** Google image (`<image:image>`), news (`<news:title>`, publication date), video (count) and `xhtml:link` hreflang alternates.
- **Filters before you pay.** Include/exclude patterns (`*/blog/*`, `/blog/`, `*.pdf` or a `/regex-\d+/`), "changed after" a date or a period ("7 days", "24 hours", "2 weeks"; a `lastmod` without a time counts as the whole day), same host only (`www.` and non-`www` count as one host). Child sitemaps whose own lastmod is older than your date are not even downloaded.
- **Only new URLs.** Remembers the URLs of earlier runs (per site, per memory name). Next runs return only what is new. URLs already seen are free. Option: first run only remembers (free baseline). If a sitemap file could not be read during that first run, its URLs are remembered for free later instead of being returned as "new". A sitemap file that was simply empty is not an error: its first pages are returned as new.
- **Pure HTTP, no browser, no proxy needed.** Fast and cheap: 100,000 URLs in a few minutes. In a long list, the sitemaps of the next sites are looked up while the current one is read.

## Input example

```json
{
  "startUrls": ["https://apify.com", "https://example.com/sitemap_index.xml"],
  "excludePatterns": ["*/tag/*", "*/page/*"],
  "lastmodAfter": "30 days",
  "maxUrls": 50000
}
```

Daily monitoring of new pages:

```json
{
  "startUrls": ["https://shop.example.com"],
  "onlyNew": true,
  "skipFirstRun": true,
  "memoryName": "shop-new-products"
}
```

## Output example

```json
{
  "url": "https://www.example.com/blog/how-to-x",
  "lastmod": "2026-11-20T08:00:00.000Z",
  "changefreq": "weekly",
  "priority": 0.8,
  "imageCount": 1,
  "images": ["https://www.example.com/img/x.jpg"],
  "alternates": [{ "hreflang": "de", "url": "https://www.example.com/de/blog/how-to-x" }],
  "videoCount": 0,
  "newsTitle": null,
  "sitemapUrl": "https://www.example.com/post-sitemap.xml",
  "sitemapType": "urlset",
  "site": "https://www.example.com",
  "input": "https://www.example.com/"
}
```

If a site gives no URLs at all (blocked, no answer, 404), you get one free row with `url: null` and an `error` explaining why. A per-site report (how sitemaps were found, files read, files that failed and why) is saved in the `SUMMARY` record of the run's key-value store.

## Pricing

Pay per event: **$0.0002 per extracted URL** ($0.20 per 1,000). You pay only for unique URLs written to the dataset after your filters.

Free: duplicate URLs, filtered-out URLs, URLs already seen ("only new" mode), the first baseline run with "First run: only remember", failed sitemap files, sites without a sitemap (unless you turn on `crawlIfNoSitemap`), dead links, and invalid input. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. The Actor respects your "Max cost per run": it stops cleanly when the limit is reached, and in "only new" mode the URLs it could not return come back in the next run.

## Who uses it
- SEO specialists listing every indexable URL of a site for an audit
- Crawler and scraper developers who need the URL list before crawling
- Content and competitor monitoring: only-new mode returns pages published since the last run

## All input fields
| Field | Type | Description |
|---|---|---|
| `startUrls` | array | A website (https://www.example.com – sitemaps are found via robots.txt and common paths) or a direct sitemap URL (.xml, .xml.gz, .txt, RSS/Atom). Up to 500 per run. |
| `urlsText` | string | Alternative for people: paste many websites or sitemap URLs, one per line. Merged with the list above. |
| `csvUrl` + `urlField` | string | Websites from a public CSV, TSV or TXT link, a Google Sheet, Dropbox or GitHub (up to 25 MB). The column with the links is found by itself, or name it in `urlField`. |
| `includePatterns` | array | Keep only URLs that match at least one pattern. Use * as a wildcard (*/blog/*, *.pdf), a plain path (/blog/) or a /regex/. Empty = keep all. |
| `excludePatterns` | array | Drop URLs that match any pattern (e.g. */tag/*, */page/*). Same syntax as above. |
| `lastmodAfter` | string | Keep only URLs whose <lastmod> is on or after this date: 2026-11-01 (or 01.11.2026) or a period like "7 days" / "24 hours" / "last month" / "yesterday". A lastmod without a time counts as the whole day. Also skips child sitemaps whose own lastmod is older. |
| `keepUrlsWithoutLastmod` | boolean | With "Changed after": keep URLs that have no lastmod at all (on many sites most URLs have none). |
| `restrictToInputPath` | boolean | If a start URL is a section like https://site.com/blog/, keep only URLs under /blog/ (sitemaps in that folder are tried first). Turn off to get the whole site. |
| `sameHostOnly` | boolean | Drop URLs on another host than the start URL (e.g. a CDN or a sister site listed in the sitemap). |
| `onlyNew` | boolean | Return only URLs not seen in earlier runs with the same memory name. Schedule the Actor daily to get new pages/products/articles. URLs already seen are free. |
| `skipFirstRun` | boolean | With "Only new": the very first run per site just remembers the current URLs and outputs nothing (free). Later runs return what is new. |
| `memoryName` | string | Name of the memory for "Only new" (letters, digits, dashes). Use different names for different monitoring tasks. |
| `maxUrls` | integer | Stop after this many URLs in total. |
| `maxUrlsPerSite` | integer | 0 = no per-site limit. |
| `maxSitemapsPerSite` | integer | Safety limit for huge sitemap trees. |
| `includeImages` | boolean | Return up to 50 image URLs per page from <image:image> tags (the count is always returned). |
| `crawlIfNoSitemap` | boolean | Off by default. Turn on to read websites without a sitemap by following the links on their pages, at the same price per URL. |
| `maxCrawlPages` | integer | Only for websites without a sitemap: how many pages to open per website (200 by default, up to 5,000). |
| `useRobotsTxt` | boolean | Read Sitemap: lines from robots.txt before guessing /sitemap.xml, /sitemap_index.xml, /wp-sitemap.xml, /sitemap.txt. |
| `timeoutSecs` | integer | Download timeout for one sitemap file. |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sitemap-url-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls":["https://apify.com"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/sitemap-url-extractor").call(run_input={"startUrls": ["https://apify.com"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/sitemap-url-extractor').call({ startUrls: ['https://apify.com'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

Add it as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/sitemap-url-extractor
```

Example tool input: `{"startUrls": ["https://docs.example.com"], "includePatterns": ["*/docs/*"], "maxUrls": 500}`. Good for: "list all docs pages of this site", "what did this site publish this week", or seeding a crawler with the right URLs.

## How much does it cost to extract all URLs from a sitemap?

You pay $0.0002 for each unique URL written to your dataset after your filters, plus Apify's start fee ($0.00005 per GB of memory, once per run). Failed files, dead links, duplicates and filtered-out URLs cost nothing.

| Example run | URLs returned | Cost |
|---|---|---|
| Quick test (prefilled input, `maxUrls: 20`) | 20 | about $0.004 |
| A blog or docs site | 2,000 | $0.40 |
| A large online shop | 50,000 | $10.00 |
| Daily "only new" monitoring of one site, ~30 new pages a day | ~900 a month | about $0.18 a month + start fees |

Add `maxTotalChargeUsd` to any API call (or set "Max cost per run" in the Console) to cap what one run can cost.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0002 per URL extracted) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sitemap-url-extractor/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls":["https://apify.com"],"maxUrls":100}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Good to know (honest limits)

- When a site has a sitemap, only the sitemap is read: pages missing from it are not found.
- With `crawlIfNoSitemap`, plain HTML links are followed, without a browser: links that JavaScript adds later and links with a `?` are not followed, and a website gets at most 5 minutes. With "Only new", set `maxCrawlPages` above the size of the site, otherwise pages opened for the first time later look new. If robots.txt asks for more than 10 seconds between pages, the site is not opened.
- `lastmod` is whatever the site writes. Many sites omit it or set every page to today. "Keep URLs without lastmod" is on by default for that reason.
- The Actor identifies itself honestly as a bot. Sites that refuse bots (HTTP 403, Cloudflare bot check) are not worked around: they appear as failed in `SUMMARY` and are free. Temporary errors (429, 5xx) are retried twice, after the pause the site asks for, and such files and timeouts get one more try at the end. A site that does not answer at all is skipped after two attempts. If only some sitemap files fail, the list is incomplete and the log says so.
- Limits per run: 500 start URLs, 1,000 sitemap files per site (configurable up to 10,000), 60 MB per sitemap file, 2,000,000 URLs. "Only new" memory keeps the last 2,000,000 URLs per site.
- Only public sitemaps are read. No login, no personal data.

## FAQ

**Does it check if each URL is alive?** Not the URLs of a sitemap, it only lists them (that keeps it at $0.20/1,000). Pass the result to an HTTP status checker if you need status codes.

**Can I give it a sitemap index directly?** Yes, any sitemap URL works: index, urlset, .gz, .txt or an RSS/Atom feed.

**How do I monitor several sites separately?** Use one run with many start URLs (memory is kept per site), or use different `memoryName` values for different tasks.

**What if a site has no sitemap?** You get one free row that says so. Turn on `crawlIfNoSitemap` and the Actor follows the links on its pages and returns the pages that open, at the same price per URL.

**What if a run is moved to another server or resurrected?** URLs already in the dataset are not written or charged a second time.

**Can I cap the cost of a run?** Yes. Set `maxUrls`, and "Max cost per run" (`maxTotalChargeUsd` in the API). The Actor stops cleanly at the limit; in "only new" mode the URLs it could not return come back next run.

## More tools from us
- [URL Status & Redirect Checker](https://apify.com/dealerstealer/url-status-redirect-checker) – $0.30 per 1,000 URLs
- [Page Metadata Extractor: Open Graph, Twitter Card, JSON-LD](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Website Tech Stack Detector](https://apify.com/dealerstealer/website-tech-stack-detector) – $1 per 1,000 sites


## Repository layout

```
.actor/actor.json          Actor metadata (title, SEO, storages)
.actor/input_schema.json   Input form and validation
.actor/dataset_schema.json Output fields
.actor/output_schema.json  Output links
.actor/pay_per_event.json  Pay-per-event pricing
src/main.js                Actor entry point
src/core.js                Fetching and parsing logic
src/crawl.js               Sites without a sitemap: follow links
Dockerfile, package.json   Build
```

## Run locally

```bash
npm install -g apify-cli
npm install
apify run --input='{"startUrls":["https://apify.com"]}'
```

Published on Apify Store: https://apify.com/dealerstealer/sitemap-url-extractor
