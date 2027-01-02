# Website Tech Stack Detector: BuiltWith & Wappalyzer Alternative

**$1 per 1,000 websites · invalid URLs, duplicates, sites that fail to load or show a bot challenge, and sites with nothing detected are free · no login, no API key · press Start: the prefilled example checks 3 sites (WordPress, Shopify, Next.js) in seconds.**

Call this to find out what a list of websites is built with: CMS, ecommerce platform, analytics, ad pixels, CDN, hosting, JavaScript frameworks, payment and chat widgets, and the company's email provider. Input: domains or URLs, **a link to a CSV file or Google Sheet**, or another Actor's dataset; your own columns (company, city...) come back in the result. Keep only sites that use (or do not use) a technology, or run it on a schedule and get **only what changed**. Output: one row per website with ready columns (`cms`, `ecommercePlatform`, `analytics`, `cdn`, `hosting`, `emailProvider`), the site's **tracking IDs** (GTM, GA4, Google Ads, Meta Pixel...) and the full `technologies` list (name, version, confidence, categories), from ~7,700 open Wappalyzer-style fingerprints plus an optional DNS check. Cost: **$0.001 per website analyzed** ($1 per 1,000) plus Apify's start fee of $0.00005 per GB of memory, once per run.

## Who uses it
- Sales and lead-gen teams building lists of Shopify, WordPress or HubSpot users
- Agencies auditing a prospect's stack before a pitch
- Market researchers measuring technology adoption across thousands of domains
- Sales teams watching for a trigger: a prospect dropped a competitor's tool or moved to Shopify
- Investigators and agencies finding sites that share one Google Tag Manager, Analytics or AdSense ID
- AI agents answering "what does example.com use for analytics?"

## What it does

- Loads each page once (plain HTTP, no browser) and matches it against **~7,700 open technology fingerprints** (the community [webappanalyzer](https://github.com/enthec/webappanalyzer) set that continues the original open-source Wappalyzer rules).
- Checks response headers, cookies, `<meta>` tags, script URLs, inline scripts, page HTML, CSS selectors and the URL.
- **Tracking IDs in the page source:** Google Tag Manager, GA4, Universal Analytics, Google Ads, AdSense, Meta Pixel, TikTok, LinkedIn, Microsoft Ads, Hotjar and Clarity. The same ID on two sites usually means the same company or agency.
- Optional DNS check (on by default): the **email provider** (Google Workspace, Microsoft 365, Zoho and about 25 more), a mail filter in front of it (Proofpoint, Mimecast, Barracuda...), the DNS host and tools verified on the domain (Stripe, Atlassian, HubSpot, Slack...). For `shop.example.co.uk` the mail records of `example.co.uk` are read.
- **Spreadsheet mode:** `outputFormat: "technology"` gives one row per website and technology. The price stays per website.
- **Your list as it is:** give a link to a CSV file or a Google Sheet in `csvUrl`. The website column is found by itself (in a Google Maps export `website`, not the map link), and `keepColumns` copies your own columns into each row as `source`.
- **Filters:** `mustUse: ["Shopify", "Klaviyo"]` returns only sites that use them, `mustNotUse: ["HubSpot"]` leaves out sites that do. Sites that do not match are free.
- **Change monitoring:** `onlyChanges: true` compares every site with its previous check and returns only sites where a technology was added, removed or changed version. Unchanged sites are free.
- Adds implied technologies the way Wappalyzer does (WordPress → PHP + MySQL; Shopify theme → Shopify).
- Versions when the site exposes them (e.g. `WordPress 6.4.2`, `Nginx 1.25.3`, `PHP 8.2.1`).
- Bulk: up to 10,000 sites per run, 10 in parallel by default. In our test on 100 well-known sites (27 Dec 2026, default settings) 82 were read in 49 seconds; the other 18 blocked the request, returned an error or timed out and were free.

Good for: lead lists ("all Shopify stores in this list", "who uses HubSpot"), competitor research, agency audits, enriching Google Maps / directory scrapes, and AI agents that need a quick "what is this site built on?".

## Input

```json
{
  "urls": ["wordpress.org/news", "www.allbirds.com", "https://vercel.com"],
  "categories": ["CMS", "Ecommerce", "Analytics"],
  "minConfidence": 50,
  "checkDns": true
}
```

| Field | Default | What it does |
|---|---|---|
| `urls` | — | Domains or URLs. `https://` is added if missing; if the address does not answer, `www.` and `http://` are tried too. Emails work too (the domain is checked). |
| `csvUrl` | — | Public link to a CSV, TSV or TXT file, a Google Sheet (shared as "Anyone with the link"), Dropbox or GitHub, up to 25 MB. Excel files: save as CSV first. |
| `keepColumns` | — | Columns of your file or dataset to return in `source`, e.g. `["Company", "City"]`; `["*"]` keeps all simple columns. |
| `categories` | all | Only return these categories (case-insensitive). A site with nothing in them is free. |
| `mustUse` | — | Return only sites that use at least one of these technologies or categories (exact names, case-insensitive). |
| `mustUseMode` | any | `any` = one match is enough, `all` = the site must use every name in `mustUse`. |
| `mustNotUse` | — | Leave out sites that use any of these. |
| `onlyChanges` | false | Return only sites whose stack changed since the last run. The first run returns every site. |
| `monitorName` | default | Separate history for each list you monitor. |
| `outputFormat` | site | `site` = one row per website, `technology` = one row per website and technology. Same price. |
| `minConfidence` | 50 | Hide weak hints below this score (0–100). |
| `checkDns` | true | Find the email provider, mail filter, DNS host and verified tools from public DNS records. |
| `includeEvidence` | false | Add where each technology was found (`header:server`, `scriptSrc`, `meta:generator`, `dns:MX`...). |
| `includeWebsite` | false | Add each technology's homepage URL. |
| `datasetId` | — | Read websites from another actor's dataset (read-only access). |
| `urlField` | found by itself | Column of the file or field of the dataset with the website, e.g. `website` or `company.domain`. Set it only to choose another one. |
| `maxConcurrency` | 10 | Sites loaded in parallel (1–30; at most 10 per GB of run memory). |
| `timeoutSecs` | 20 | Per-site timeout; timeouts are free. |

Field names common in other Actors work too (`startUrls`, `url`, `domains`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output (one item per website, values illustrative)

```json
{
  "inputIndex": 0,
  "input": "wordpress.org/news",
  "url": "https://wordpress.org/news",
  "finalUrl": "https://wordpress.org/news/",
  "httpStatus": 200,
  "ok": true,
  "cms": "WordPress",
  "ecommercePlatform": null,
  "analytics": ["Google Analytics"],
  "cdn": null,
  "hosting": null,
  "emailProvider": "Google Workspace",
  "emailSecurity": null,
  "mxHosts": ["aspmx.l.google.com"],
  "technologyNames": ["WordPress", "Nginx", "PHP"],
  "trackingIds": { "googleTagManager": ["GTM-XXXXXXX"] },
  "technologiesCount": 9,
  "technologies": [
    { "name": "WordPress", "version": "6.4.2", "confidence": 100, "categories": ["CMS", "Blogs"] },
    { "name": "Nginx", "version": null, "confidence": 100, "categories": ["Web servers", "Reverse proxies"] },
    { "name": "PHP", "version": null, "confidence": 100, "categories": ["Programming languages"] }
  ],
  "byCategory": { "CMS": ["WordPress"], "Web servers": ["Nginx"], "Programming languages": ["PHP"] },
  "error": null
}
```

### Example: a CSV list, with your own columns kept

```json
{ "csvUrl": "https://github.com/cisagov/dotgov-data/blob/main/current-federal.csv", "keepColumns": ["Organization name", "City"] }
```

Each row then also has `"source": { "Organization name": "Access Board", "City": "Washington" }`. This public list has over 1,000 websites: set a max cost per run to try only some of them.

### Example: find Shopify stores without Klaviyo

```json
{ "urls": ["www.allbirds.com", "wordpress.org/news"], "mustUse": ["Shopify"], "mustNotUse": ["Klaviyo"] }
```

### Example: get only changes, for scheduled runs

```json
{ "urls": ["competitor-one.com", "competitor-two.com"], "onlyChanges": true, "monitorName": "competitors" }
```

A changed site adds these fields to its row (values illustrative):

```json
{
  "changeType": "changed",
  "added": ["Stripe"],
  "removed": ["Shopify"],
  "versionChanges": [{ "name": "WordPress", "from": "6.4.2", "to": "6.8" }],
  "previousCheck": "2026-12-17T08:00:00.000Z"
}
```

Rows that are not charged have `ok: false` (or `technologiesCount: 0`) and a plain-English `error`, e.g. `"Domain does not resolve (no DNS record)."`, `"Blocked by Cloudflare bot challenge; the real page could not be read. Not charged."`, `"No known technology detected (free)."`. The run itself never fails because of one bad site.

## Pricing

| Event | Price |
|---|---|
| Website analyzed (page loaded with HTTP 2xx/3xx and ≥1 technology found) | $0.001 |
| Invalid URL, duplicate, timeout, DNS error, bot challenge, HTTP error, nothing detected, site does not match your filters, site unchanged (with `onlyChanges`) | free |

Apify adds a start charge of $0.00005 per GB of memory ($0.0001 per run with the default 2 GB). The actor respects your "Max cost per run": it reserves budget before loading sites, so it never returns more paid rows than you allowed. Sites that fail do not use up the budget: the run goes on to the next ones.

## How much does it cost to detect the tech stack of websites?

You pay $0.001 for each unique website that loaded and had at least one technology detected, plus Apify's start fee ($0.00005 per GB of memory, once per run). Everything else is free.

| Example run | Websites | Cost |
|---|---|---|
| Quick test (prefilled input) | 3 | about $0.003 |
| A lead list from a directory scrape | 1,000 | $1.00 |
| Weekly check of 500 competitors with `onlyChanges`, 20 changed | 500 checked, 20 returned | $0.02 |
| Market research across many domains | 10,000 | $10.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Honest limits

- **No browser.** Technologies that can only be seen by running JavaScript (some single-page apps, tags injected later by a tag manager) may be missed. Most popular CMS, shop platforms, analytics, CDNs and servers are found from HTML, headers and script URLs. In exchange it is fast and cheap.
- **Tracking IDs come from the page source.** IDs that a tag manager adds later in the browser are not seen.
- `cms`, `hosting` and `emailProvider` are `null` when the site does not show them. Large companies often hide their hosting behind a CDN.
- **Run time limit:** the run stops cleanly before its timeout and says how many websites were not checked (free). For long lists raise the run timeout. A run that Apify restarts continues where it stopped and does not charge a website twice.
- Only the page you give is loaded (the homepage if you give a domain). Shop and blog subpages sometimes reveal more.
- Sites behind aggressive bot protection (Cloudflare challenge, DataDome, Akamai...) return an error row and are **not charged**. No proxies are used.
- Detection quality follows the open fingerprint set; it is the same rule format as Wappalyzer, but not Wappalyzer's paid service.
- **Change monitoring compares what the page shows.** A site that runs A/B tests or loads a tag on only some visits can report that tag as added and later removed. Changing `categories`, `minConfidence` or `checkDns` starts a new history.
- Very large pages: regexes run on the first ~110 KB and last ~50 KB of HTML and the DOM on the first 300 KB + last 100 KB, as signals live in `<head>` and at the end of `<body>`.

## Run it from code
curl (returns the rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~website-tech-stack-detector/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["wordpress.org/news","www.allbirds.com","vercel.com"]}'
```

Python:
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/website-tech-stack-detector").call(run_input={"urls":["wordpress.org/news","www.allbirds.com","vercel.com"]})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row.get("url"), [t["name"] for t in row.get("technologies", [])][:10])
```

## Use with AI agents (MCP)

Add the actor as a tool: `https://mcp.apify.com?tools=dealerstealer/website-tech-stack-detector`

Example input for one site: `{"urls": ["stripe.com"], "checkDns": false}` → one item with `byCategory` you can read directly.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.001 per website analyzed) plus Apify's start fee ($0.0001 with the default 2 GB). Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~website-tech-stack-detector/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["wordpress.org/news","www.allbirds.com","vercel.com"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Categories you can filter on

CMS, Ecommerce, Analytics, Tag managers, Advertising, Retargeting, Marketing automation, CRM, Live chat, Payment processors, Buy now pay later, JavaScript frameworks, JavaScript libraries, UI frameworks, Web frameworks, Static site generator, Page builders, Programming languages, Web servers, Reverse proxies, CDN, Caching, PaaS, IaaS, Hosting, Security, Cookie compliance, Email, Webmail, Font scripts, A/B Testing, Reviews, SEO, Shopify apps, Shopify themes, WordPress plugins, WordPress themes, Form builders, Search engines, Video players, Maps, Customer data platform, Personalisation, Feature management, Authentication, Accessibility, Translation, Artificial Intelligence, and ~60 more (109 total, same names as Wappalyzer).

## FAQ

**Which sites are free?** Invalid URLs, duplicates, sites that time out, do not resolve, return an HTTP error or a bot challenge, and sites where nothing known was detected. You get a row with a plain-English `error`, but no charge.

**Does it run JavaScript?** No. It reads HTML, headers, cookies, script URLs and DNS. That keeps it fast and cheap; tags injected only by JavaScript can be missed.

**Can I get only Shopify (or WordPress) sites?** Yes: set `mustUse` to `["Shopify"]`. Sites that do not use it are not returned and not charged.

**What happens to a monitored site that stops using the technology in `mustUse`?** You get it as a change with the technology in `removed`. A tracked site is never filtered away silently.

**How do I enrich a list I already scraped?** Pass that run's dataset with `datasetId`, or a CSV file or Google Sheet with `csvUrl`. The website column is found by itself, `keepColumns` returns your own columns next to the result. For a column with emails set `urlField`: the domain is checked.

**Is this the paid Wappalyzer service?** No. It uses the open community fingerprint set in the same rule format, pinned at build time.

## Data source and license

Fingerprints: [enthec/webappanalyzer](https://github.com/enthec/webappanalyzer) (GPL-3.0), pinned to a fixed commit and downloaded when the actor is built. This actor only fetches public pages and public DNS records; it does not collect personal data.

## More tools from us
- [Domain Availability Checker with optional DNS and SSL](https://apify.com/dealerstealer/domain-pack-rdap-dns-ssl) – $0.49 per 1,000 domains
- [Page Metadata Extractor: Open Graph, Twitter Card, JSON-LD](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages
- [Website Screenshot & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000 screenshots
- [URL Status & Redirect Checker](https://apify.com/dealerstealer/url-status-redirect-checker) – $0.30 per 1,000 URLs
