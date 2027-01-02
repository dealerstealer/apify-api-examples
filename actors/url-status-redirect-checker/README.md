# Broken Link Checker & URL Status Checker: Crawl, Sitemap or Bulk

**$0.30 per 1,000 URLs · invalid input and duplicate URLs are free · no login, no API key · press Start: the prefilled example checks 4 URLs (a 200, a redirect, a 404 and a 3-hop chain) in seconds.**

Call this to find broken links on a website, to see what a list of URLs or a sitemap really returns, to verify an old URL -> new URL redirect map after a site migration, or to watch a list and get only what changed. Input: URLs, a website to crawl, a sitemap, redirect-map lines, or another Actor's dataset. Output: one JSON row per unique URL with the final `statusCode`, a simple `result` (ok, client_error, redirect_loop...), every redirect hop, `finalUrl`, response time and a plain-English `issues` list. Cost: **$0.0003 per URL checked** ($0.30 per 1,000) plus Apify's $0.00005 start charge per run.

## Who uses it
- SEO teams verifying 301 maps after a site migration
- Developers and QA finding 404s, redirect loops and broken links in bulk
- Marketers checking that campaign and affiliate links still land on the right page
- AI agents that must confirm a URL is live before citing it

## Pricing: $0.30 per 1,000 URLs

| What | Price |
|---|---|
| Unique, well-formed URL checked (any answer: 200, redirect, 404, 5xx, DNS/TLS error, timeout) | **$0.0003** |
| Invalid input (not a URL, `ftp://`, `mailto:`, broken redirect-map line) | free |
| Duplicate URL in the same run | free |
| Pages opened in a crawl to look for links (`crawlUrl`) | free |
| With `onlyProblems: true`: clean URLs left out of the output | free |
| With `onlyChanges: true`: URLs that are the same as in the last run | free |
| Run start (Apify platform charge, once per run) | $0.00005 |

A run of 20 URLs costs $0.006. Set "Max cost per run" in Apify and the Actor stops cleanly when it is reached: a list longer than your limit is not checked in vain, and the last line of the run says how many inputs were left.

## What you get for each URL

- **Final status code** and a simple **result**: `ok`, `client_error`, `server_error`, `error`, `redirect_loop`, `too_many_redirects`, `redirect_without_location`.
- **Full redirect chain**: every hop with its status (301/302/303/307/308), the `Location` it points to and the time it took. Relative `Location` headers are resolved.
- **Network errors in plain words**: `dns` (domain does not resolve), `tls` (certificate problem), `timeout`, `connection_refused`, `connection_reset`.
- **Issues you can act on**, for example:
  - `Redirect chain of 3 hops (one hop is best for SEO and speed).`
  - `Temporary redirect (302/307) used; use 301/308 if the move is permanent.`
  - `Redirect downgrades HTTPS to HTTP.`
  - `Broken: 404 Not Found.` / `Server error 503.` / `Redirect loop.`
  - `Server error 522 (Cloudflare: connection to the origin timed out).` (Cloudflare 520–526/530 codes are explained)
  - `Page is set to noindex.` / `Canonical tag points to another URL.` (with page signals)
  - `Slow: 4.2 s total.`
- `problem: true/false` for easy filtering, plus `responseTimeMs`, `contentType`, `contentLength`, `server`, `X-Robots-Tag` and HSTS.
- Optional **page signals** (`includePageSignals: true`): title, canonical URL, meta robots and meta-refresh redirects, read from the first 512 KB of the final page.

## Find broken links on a website

Give a homepage in `crawlUrl`. The Actor opens up to `maxCrawlPages` pages of that site, collects every link in them, checks each unique link once (also links to other websites) and tells you where to fix it: `foundOnPage`, `linkText`, `foundOnCount` and up to 10 source pages in `foundOn`.

```json
{ "crawlUrl": "https://example.com", "maxCrawlPages": 200, "onlyProblems": true }
```

With `onlyProblems: true` you pay only for the links that have a problem. Part of a result row:

```json
{
  "url": "https://example.com/old-guide",
  "statusCode": 404,
  "result": "client_error",
  "issues": ["Broken: 404 Not Found."],
  "foundOnPage": "https://example.com/blog/start-here",
  "linkText": "Read the guide",
  "linkType": "link",
  "foundOnCount": 3,
  "foundOn": [{ "page": "https://example.com/blog/start-here", "text": "Read the guide" }]
}
```

The site's `robots.txt` is respected: links it disallows on the crawled site are neither opened nor checked. Add `checkAssets: true` to test images, scripts and stylesheets too.

## Check a whole website from its sitemap

Give a homepage or a sitemap URL. For a homepage, the sitemaps listed in `robots.txt` are read (or `/sitemap.xml`). Sitemap indexes and `.xml.gz` files are opened too.

```json
{ "sitemapUrl": "https://example.com", "maxSitemapUrls": 2000, "onlyProblems": true }
```

## Watch URLs and get only changes

Put the Actor on a schedule with `onlyChanges: true`. The first run returns every URL (`change: "first_check"`). Later runs return, and charge, only URLs whose status code, result, final URL or error is different, with `previousStatusCode`, `previousResult` and `previousFinalUrl` next to the new values. If nothing changed, the output is empty and only the $0.00005 start charge applies.

```json
{ "sitemapUrl": "https://example.com", "onlyChanges": true, "monitorName": "my-site" }
```

## Verify a redirect map (site migrations)

Give the old URLs with the new URLs you expect. Each old URL is followed to the end; `matchesExpected` is `true` only when it ends at the expected URL with a 2xx status. Upper/lower case in the host, default ports and one trailing slash are ignored when comparing.

```json
{
  "redirectMap": [
    "https://example.com/old-pricing -> https://example.com/pricing",
    "https://example.com/blog/2019/post, https://example.com/blog/post"
  ],
  "onlyProblems": true
}
```

With `onlyProblems: true` you only get (and pay for) the redirects that are wrong.

## Input

| Field | What it does |
|---|---|
| `urls` | URLs to check. `https://` is added if missing. Up to 50,000 per run. |
| `sitemapUrl` | A sitemap (`.xml`, `.xml.gz`, index) or a homepage. Every page URL in it is checked. |
| `maxSitemapUrls` | Max page URLs taken from the sitemap. Default 1,000. |
| `crawlUrl` | A website to crawl for broken links. |
| `maxCrawlPages` / `maxCrawlLinks` | Pages opened (default 50, max 1,000) and unique links collected (default 2,000, max 20,000). |
| `checkExternalLinks` / `checkAssets` | Check links to other sites (default on); images, scripts and stylesheets (default off). |
| `redirectMap` | Lines `old -> new` (also `old,new` or tab-separated) to verify. |
| `includePageSignals` | Also read title, canonical, meta robots, meta refresh. Default off. |
| `onlyProblems` | Return (and charge) only URLs with an issue. Default off. |
| `onlyChanges` | Return (and charge) only URLs that changed since the last run. Up to 5,000 URLs per run. Default off. |
| `monitorName` | Name of the watch list, so several lists keep separate memory. |
| `method` | `auto` (HEAD, retried with GET when the server rejects HEAD), `HEAD` or `GET`. Default `auto`. |
| `followRedirects` / `maxRedirects` | Follow hops, up to 10 by default. |
| `timeoutSecs` | Per request, default 15. |
| `datasetId` + `urlField` | Read URLs from another Actor's dataset (for example a crawler or sitemap extractor). |
| `maxConcurrency` / `maxConcurrencyPerHost` | Default 20 in total and 4 per website, to stay polite. |
| `userAgent` | Optional. Default is a current desktop Chrome User-Agent. |
| `csvUrl` | URLs from a public CSV, TSV or TXT link, a Google Sheet, Dropbox or GitHub (up to 25 MB). The column with the links is found by itself, or name it in `urlField`. |
| `urlsText` / `redirectMapText` | For people in the Apify Console: paste one per line. |

Field names common in other Actors work too (`startUrls`, `url`, `maxItems`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output example

```json
{
  "inputIndex": 1,
  "input": "http://github.com",
  "url": "http://github.com/",
  "finalUrl": "https://github.com/",
  "statusCode": 200,
  "result": "ok",
  "problem": false,
  "issues": [],
  "redirected": true,
  "redirectCount": 1,
  "redirectChain": [
    { "url": "http://github.com/", "statusCode": 301, "location": "https://github.com/", "ms": 38 },
    { "url": "https://github.com/", "statusCode": 200, "location": null, "ms": 121 }
  ],
  "redirectLoop": false,
  "responseTimeMs": 159,
  "contentType": "text/html; charset=utf-8",
  "contentLength": null,
  "server": "github.com",
  "xRobotsTag": null,
  "hsts": true,
  "expectedUrl": null,
  "matchesExpected": null,
  "error": null,
  "errorMessage": null,
  "methodUsed": "HEAD",
  "checkedAt": "2026-12-03T07:45:00.000Z"
}
```

An invalid input line is returned free, like this:

```json
{ "inputIndex": 2, "input": "https://example.com/old-page", "result": "invalid", "note": "Redirect map line must look like \"old URL -> new URL\". Not charged." }
```

## Run it from code
curl (returns the rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~url-status-redirect-checker/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://apify.com","http://github.com","https://www.wikipedia.org/this-page-does-not-exist"]}'
```

Python:
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/url-status-redirect-checker").call(run_input={"urls":["https://apify.com","http://github.com","https://www.wikipedia.org/this-page-does-not-exist"]})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row.get("url"), row.get("statusCode"), row.get("result"), row.get("finalUrl"))
```

Node.js:
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/url-status-redirect-checker').call({ crawlUrl: 'https://example.com', maxCrawlPages: 100, onlyProblems: true });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.url, row.statusCode, row.foundOnPage, row.linkText);
```

## Use with AI agents (MCP)

Add this Actor as a tool in any MCP client: `https://mcp.apify.com?tools=dealerstealer/url-status-redirect-checker`

Example input an agent can send: `{"urls": ["https://example.com/old-page", "example.com/pricing"], "onlyProblems": true}`

Runs are light (512 MB by default), make no browser calls and usually finish in seconds, so they fit synchronous calls (`run-sync-get-dataset-items`). The Actor runs with limited permissions.

## How much does it cost to check URLs in bulk?

You pay $0.0003 for each unique, well-formed URL that got a definite answer (200, redirect, 404, 5xx, DNS/TLS error, timeout), plus Apify's start fee of $0.00005 per run. Invalid lines and duplicates are free; with `onlyProblems: true` clean URLs are left out and free, and with `onlyChanges: true` unchanged URLs are.

| Example run | URLs | Cost |
|---|---|---|
| Quick test (prefilled input) | 4 | about $0.0013 |
| Redirect map after a site migration | 2,000 | $0.60 |
| Weekly check of every URL in a sitemap | 50,000 | $15.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.0003 per URL checked) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~url-status-redirect-checker/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://apify.com","http://github.com"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Honest limits

- **Plain HTTP only, no browser**: JavaScript redirects (`window.location`) are not followed. Meta-refresh redirects are reported (with page signals) but not followed.
- **Bot protection**: some sites (Cloudflare challenges, Akamai, Amazon) answer automated requests with 403, 429 or 503 even though the page works in a browser. These are flagged in `issues` with a hint; check them by hand. No proxies are used.
- **HEAD vs GET**: in `auto` mode a HEAD error is re-checked with GET, so a 404 or 405 you see was confirmed with a real GET.
- **One snapshot**: results reflect the moment of the check. Schedule the Actor with `onlyChanges: true` to monitor URLs over time.
- **The crawl reads HTML only**: links that a page adds with JavaScript are not seen. For such a site use its sitemap, or feed a browser crawler's output via `datasetId`.
- **Page anchors** (`#section`) are not verified, only the page itself.

## FAQ

**Why is a page I can open in my browser reported as 403?** The site blocks requests that do not come from a real browser. Try another `userAgent`; if it stays 403, it is bot protection, not a broken page.

**Is a 404 charged?** Yes: a well-formed URL with a definite answer (including 404, 5xx, DNS and TLS errors) is charged. Only invalid input and duplicates are free, or clean URLs when `onlyProblems` is on.

**Does it follow redirects to other domains?** Yes, every hop is followed and recorded, up to `maxRedirects`.

**Can I check every URL of a website?** Yes. If the site has a sitemap, put the homepage in `sitemapUrl` and raise `maxSitemapUrls` above 1,000 if needed. To also catch dead links inside the pages, use `crawlUrl`.

**Can I cap the cost of a run?** Yes. Set "Max cost per run" (`maxTotalChargeUsd` in the API); the Actor stops cleanly when it is reached.

## More tools from us
- [Sitemap URL Extractor: every page URL of a site](https://apify.com/dealerstealer/sitemap-url-extractor) – $0.20 per 1,000 URLs
- [Page Metadata Extractor: Open Graph, Twitter Card, JSON-LD](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages
- [Website Screenshot & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000 screenshots
- [Domain pack: RDAP/WHOIS, DNS and SSL in one row](https://apify.com/dealerstealer/domain-pack-rdap-dns-ssl) – $3 per 1,000 domains

## Repository layout

```
.actor/actor.json          Actor metadata (title, SEO, storages)
.actor/input_schema.json   Input form and validation
.actor/dataset_schema.json Output fields
.actor/output_schema.json  Output links
.actor/pay_per_event.json  Pay-per-event pricing
src/main.js                Actor entry point
src/core.js                Fetching and parsing logic
src/crawl.js               Broken-link crawl, robots.txt rules
src/sitemap.js             Sitemap and robots.txt reader
src/changes.js             Only-changes mode
Dockerfile, package.json   Build
```

## Run locally

```bash
npm install -g apify-cli
npm install
apify run --input='{"urls":["https://apify.com","http://github.com","https://www.wikipedia.org/this-page-does-not-exist","https://httpbin.org/redirect/3"]}'
```

Published on Apify Store: https://apify.com/dealerstealer/url-status-redirect-checker
