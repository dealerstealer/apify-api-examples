# Sitemap URL Extractor: All Page URLs, lastmod, Only New

Website domain or sitemap URL → every page URL with lastmod, images and hreflang, found via robots.txt, sitemap indexes and .gz files. Use it to list all pages of a site before crawling, catch newly published pages (only-new mode) or run SEO audits. $0.20 per 1,000 URLs.

**Run it on Apify:** https://apify.com/dealerstealer/sitemap-url-extractor

## Price
**$0.20 per 1,000** (URL extracted: $0.0002 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- SEO specialists listing every indexable URL of a site for an audit
- Crawler and scraper developers who need the URL list before crawling
- Content and competitor monitoring: only-new mode returns pages published since the last run

## Input
| Field | Type | Description |
|---|---|---|
| `startUrls` | array | A website (https://www.example.com – sitemaps are found via robots.txt and common paths) or a direct sitemap URL (.xml, .xml.gz, .txt, RSS/Atom). Up to 500 per run. |
| `urlsText` | string | Alternative for people: paste many websites or sitemap URLs, one per line. Merged with the list above. |
| `includePatterns` | array | Keep only URLs that match at least one pattern. Use * as a wildcard (*/blog/*) or /regex/. Empty = keep all. |
| `excludePatterns` | array | Drop URLs that match any pattern (e.g. */tag/*, */page/*). Same syntax as above. |
| `lastmodAfter` | string | Keep only URLs whose <lastmod> is on or after this date: 2026-11-01 or a period like "7 days" / "24 hours". Also skips child sitemaps whose own lastmod is older. |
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
| `useRobotsTxt` | boolean | Read Sitemap: lines from robots.txt before guessing /sitemap.xml, /sitemap_index.xml, /wp-sitemap.xml, /sitemap.txt. |
| `timeoutSecs` | integer | Download timeout for one sitemap file. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sitemap-url-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls":["https://www.python.org"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/sitemap-url-extractor").call(run_input={"startUrls": ["https://www.python.org"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/sitemap-url-extractor').call({"startUrls":["https://www.python.org"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/sitemap-url-extractor` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/sitemap-url-extractor
