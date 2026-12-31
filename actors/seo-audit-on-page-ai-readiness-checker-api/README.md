# SEO Audit Tool: On-Page Score, Fixes & AI Readiness, $2/1K

**Run it on Apify:** https://apify.com/dealerstealer/seo-audit-on-page-ai-readiness-checker-api

**$2.00 per 1,000 pages ($0.002 per page), report included. Pages that fail to load, broken pages, bot-check pages and bad input are free. Apify adds its standard $0.00005 run-start fee.**

Give it a list of pages, one website address, a sitemap, or a link to a CSV file or Google Sheet. You get:

- **A row per page**: SEO score 0–100 and grade, issues sorted by priority with a plain-English fix for each, title, description, headings, canonical, word count, images, links, structured data, response time.
- **A report for the whole run**, free: average score, what to fix first and on how many pages, broken pages with the page that links to them, titles and descriptions used on several pages. Print it, save it as PDF or send it to a client with your name on it.
- **What changed since the last audit** (optional, same price): score before and now, new and fixed problems, changed titles, pages that stopped working. With `onlyChanges` you pay only for new and changed pages.
- **AI readiness**: which of 12 AI crawlers (GPTBot, ClaudeBot, PerplexityBot and others) your `robots.txt` blocks, and whether `llms.txt` and a sitemap exist.

It reads the HTML your server sends, without a browser, so it is fast and works in bulk.

## Audit a whole site

```json
{ "urls": ["example.com"], "crawlPages": 200, "reportBrandName": "Bright SEO Agency" }
```

`crawlPages` is the number of extra pages per site, up to 1,000. They are found through the links of the site and its sitemap. When the site has more, the last line of the run and the report say so, with the number of pages found but not opened (`foundOverCrawlLimit` in `SUMMARY`). The report is in the **Output** tab, its link is also in the log. As JSON the same facts are in the `SUMMARY` record of the run's key-value store.

Only a part of the site: `"includeUrlPatterns": ["/blog/"]`. Leave out noise: `"excludeUrlPatterns": ["/tag/", "?page="]`. A pattern is a part of the address, `*` stands for any text. The pages in `urls` are always audited.

## A list from a file, a Google Sheet or a sitemap

```json
{ "csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit", "keepColumns": ["Company", "City"] }
```

- `csvUrl` takes a Google Sheet (shared as "Anyone with the link"), a CSV, TSV or TXT file, a Dropbox or GitHub link. `datasetId` takes the output of another Actor, for example a Google Maps scraper.
- The address column is found by itself. To choose another one, name it in `urlField`.
- `keepColumns` copies your own columns into each result as `source`, so scores and company names stay together.
- A sitemap address in `urls` (`example.com/sitemap.xml`) stands for the pages in it: the first 100, or as many as `crawlPages` says.
- A site that answers only as `www.example.com`, or only without https, is audited there; `finalUrl` shows the address that worked.

## Weekly check: what changed since the last audit

```json
{ "urls": ["example.com"], "crawlPages": 200, "onlyChanges": true, "auditName": "example-weekly" }
```

The first run audits every page and remembers it. Later runs return only new and changed pages; **unchanged pages are free** and still count in the report. Put it on an Apify schedule, or run it before and after a release or a client fix.

- Each row gets `change` (`first audit`, `new page`, `changed`, `unchanged`), `previousSeoScore`, `scoreChange`, `newIssues`, `fixedIssues` and `changedFields` (title, meta description, H1, canonical, indexing).
- A page that worked last time and now answers with an error or does not load is a free row with `change: "stopped working"`.
- The report and `SUMMARY` get a section with the changes, and the last line of the run says it in one sentence.
- A new robots.txt, sitemap or llms.txt is listed in the report, but does not make every page a changed page. A file that the site refused to show us is `null` in the results, never "missing". Server speed varies from run to run, so it can move a score by a few points and is never listed as a change.
- To get all pages again with the comparison, use `"compareWithPreviousAudit": true` instead of `onlyChanges`.

The memory is a small key-value store named `seo-audit-memory` in your own Apify account.

## Pricing and cost examples

You pay per audited page: **$0.002 per page = $2.00 per 1,000 pages**. Pages that cannot be loaded, broken pages (HTTP 4xx/5xx), empty pages, non-HTML URLs, pages blocked by robots.txt, pages filtered out by `onlyPagesWithIssues`, unchanged pages with `onlyChanges` and bad input are free. Apify adds its standard run-start fee.

| Run | Pages audited | Cost |
|---|---|---|
| One landing page | 1 | $0.002 |
| Home page + 50 crawled pages | 51 | $0.10 |
| Audit of 1,000 product pages | 1,000 | $2.00 |
| Weekly check of the same 1,000 pages, 40 of them changed, `onlyChanges` | 40 | $0.08 |

## Why use it

- **Fixes, not just data** — every issue has a severity and a one-line fix you can hand to a developer or a client.
- **AI search ready** — see at a glance whether GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot and 6 more can read the page, and whether `llms.txt` exists.
- **Bulk or whole site** — paste thousands of URLs, or set `crawlPages` to audit a site from its address.
- **One flat row per page** — ready for Google Sheets, CSV, a dashboard or an AI agent.
- **Pay only for audited pages** — use `onlyPagesWithIssues` to pay only for pages that need work.

## Who uses it

- SEO agencies and freelancers: fast audits for prospects and monthly client reports that show what was fixed
- Site owners and marketers: check pages before and after a release
- Lead generation: score a list of prospect websites and pitch the ones with a low score
- AI agents: "audit this page and tell me what to fix"

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `urls` | array of strings | – | Pages to audit. `example.com` works too, also several in one line, or a sitemap address. |
| `csvUrl` | string | – | Link to a list: Google Sheet, CSV, TSV or TXT, up to 25 MB and 10,000 addresses |
| `datasetId` | string | – | Read the addresses from an Apify dataset |
| `urlField` | string | url | Column or field with the address. Found by itself when left alone |
| `keepColumns` | array of strings | – | Your columns to copy into the result as `source`, `["*"]` = all simple ones |
| `crawlPages` | integer | 0 | Also audit up to N more pages of each site, found by links and sitemap (max 1,000) |
| `includeUrlPatterns` | array of strings | – | Crawl only addresses that contain one of these parts, `*` = any text |
| `excludeUrlPatterns` | array of strings | – | Leave these addresses out of the crawl |
| `compareWithPreviousAudit` | boolean | false | Say for every page what changed since the last run |
| `onlyChanges` | boolean | false | Return and charge only new and changed pages (turns the comparison on) |
| `auditName` | string | – | Runs with the same name are compared. Without it: runs with the same `urls` |
| `htmlReport` | boolean | true | Free HTML report of the whole run |
| `reportTitle` | string | – | Headline of the report |
| `reportBrandName` | string | – | Adds "Prepared by ..." to the report |
| `includeAiChecks` | boolean | true | AI crawler access, llms.txt, AI-readiness score |
| `onlyPagesWithIssues` | boolean | false | Return and charge only pages with critical issues or warnings |
| `maxConcurrency` | integer | 10 | Pages checked in parallel over all sites, never more than 4 of one site |
| `failIfEmpty` | boolean | false | Fail the run when nothing was audited |

### Example input

```json
{
  "urls": ["https://example.com", "https://example.com/pricing"],
  "crawlPages": 10
}
```

### Example output (one page, shortened)

```json
{
  "url": "https://example.com/pricing",
  "finalUrl": "https://example.com/pricing",
  "status": 200,
  "seoScore": 67,
  "grade": "C",
  "aiReadinessScore": 62,
  "criticalCount": 1,
  "warningCount": 2,
  "noticeCount": 3,
  "issues": [
    {"id": "h1-missing", "severity": "critical", "message": "No H1 heading", "fix": "Add exactly one H1 that states the page topic"},
    {"id": "schema-missing", "severity": "warning", "message": "No structured data (JSON-LD / schema.org)", "fix": "Add JSON-LD for Organization, Product, Article, FAQPage or what fits the page"},
    {"id": "ai-crawlers-blocked", "severity": "notice", "message": "robots.txt blocks AI crawlers: GPTBot, CCBot", "fix": "Allow them if you want to be cited in ChatGPT, Claude, Perplexity and AI Overviews"}
  ],
  "title": "Pricing – Example",
  "titleLength": 17,
  "metaDescription": null,
  "h1": null,
  "h1Count": 0,
  "wordCount": 412,
  "canonical": "https://example.com/pricing",
  "indexable": true,
  "images": 8,
  "imagesMissingAlt": 3,
  "internalLinks": 24,
  "externalLinks": 2,
  "schemaTypes": [],
  "https": true,
  "redirects": 0,
  "responseTimeMs": 310,
  "htmlBytes": 48211,
  "compression": "br",
  "robotsTxtFound": true,
  "sitemapFound": true,
  "llmsTxtFound": false,
  "aiCrawlers": {"GPTBot": "blocked", "ClaudeBot": "allowed", "PerplexityBot": "allowed", "Google-Extended": "allowed", "CCBot": "blocked"},
  "blockedAiCrawlers": ["GPTBot", "CCBot"],
  "checkedAt": "2026-12-15T16:00:00.000Z"
}
```

A page that could not be audited returns a free row: `{"valid": false, "url": "...", "error": "..."}`. Bot-check and "Access denied" pages, and pages whose HTML has no title and no text, are free rows too. Broken pages also carry `status` (for example 404) and, when found with `crawlPages`, `foundOn` — the page that links to them, so a crawl doubles as a free broken-link check. Linked pages that redirect to another site or to a page already audited in the run are skipped and not charged.

## What is checked

| Area | Checks |
|---|---|
| Content | title (missing, too short, too long), meta description, H1 (missing, multiple), H2 structure, thin content, images without alt |
| Indexing | noindex (meta and X-Robots-Tag), canonical (missing, points elsewhere), robots.txt blocking Googlebot, XML sitemap |
| Technical | HTTPS, mixed content, redirect chains, server response time, HTML size, compression, viewport, lang, charset, favicon |
| Sharing & rich results | Open Graph, Twitter card, JSON-LD / schema.org types, invalid JSON-LD, hreflang count |
| AI readiness | robots.txt rules for 12 AI crawlers, llms.txt, structured data and content depth |

**Scoring:** each page starts at 100; a critical issue costs 15 points, a warning 6, a notice 2. Grades: A 90+, B 80+, C 65+, D 50+, F below 50.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~seo-audit-on-page-ai-readiness-checker-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://example.com"],"crawlPages":10}'
```

**Python**

```python
# pip install "apify-client<3"
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/seo-audit-on-page-ai-readiness-checker-api").call(run_input={
    "urls": ["https://example.com"],
    "crawlPages": 20,
})
for page in client.dataset(run["defaultDatasetId"]).iterate_items():
    if page.get("valid") is False:
        continue
    print(page["seoScore"], page["grade"], page["url"])
    for issue in page["issues"]:
        print("  -", issue["severity"], issue["message"], "->", issue["fix"])
```

## Use with AI agents / MCP

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`, `sitemapUrl`): they are read as the matching field here (next to a file or dataset, a limit means rows of the list), and the last line of the run says how each one was read.

Add the actor to any MCP client (Claude, Cursor, ChatGPT agents) through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/seo-audit-on-page-ai-readiness-checker-api
```

Then ask: *"Audit https://example.com and list the three most important SEO fixes."* The agent gets a compact JSON row with scores and ready-made fixes — no HTML parsing and no extra tokens.

## FAQ

**Does it render JavaScript?** No. It audits the HTML the server sends, which is what most crawlers — and all current AI crawlers — read. If your content only appears after JavaScript runs, the audit reports thin content, and that is exactly the problem to fix. A page whose HTML has neither a title nor text is a free row.

**Does it measure Core Web Vitals?** No. It measures server response time, HTML size, compression and redirects. Use Google PageSpeed Insights for lab performance metrics.

**Is it gentle to the site?** Yes. At most 4 pages of one site at a time, about 10 per second at most, and it slows down when the site answers "too many requests".

**Does it respect robots.txt?** Yes. If a site's robots.txt disallows crawlers on a URL, the page is not fetched and you get a free row that says so. The same happens when robots.txt itself answers with a server error twice.

**Can I audit a whole site?** Yes. Set `crawlPages` up to 1,000 per site. For a bigger site pass the page addresses as `urls`. A run stops cleanly at its time limit (600 seconds by default) and says how many pages are left, the same when your cost limit is reached; for many pages give the run a longer timeout.

**Node.js**

```js
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: "YOUR_APIFY_TOKEN" });
const run = await client.actor("dealerstealer/seo-audit-on-page-ai-readiness-checker-api").call({ urls: ["https://example.com"], crawlPages: 20 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const page of items) if (page.valid !== false) console.log(page.seoScore, page.grade, page.url);
const summary = await client.keyValueStore(run.defaultKeyValueStoreId).getRecord("SUMMARY");
console.log(summary?.value.issues);
```
