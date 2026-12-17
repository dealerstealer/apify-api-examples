# Website Tech Stack Detector: BuiltWith & Wappalyzer Alternative

**Run it on Apify:** https://apify.com/dealerstealer/website-tech-stack-detector  
**Price:** $0.001 per website analyzed ($1.00 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

**What it does:** finds out what a list of websites is built with: CMS, ecommerce platform, analytics, ad pixels, CDN, hosting, JavaScript frameworks, payment and chat widgets, and the company's email provider.

**What you get:** one JSON row per website with `technologies` (name, version, confidence, categories) and `byCategory`, from ~7,700 open Wappalyzer-style fingerprints plus an optional DNS check.

**What it costs: $1 per 1,000 websites ($0.001 per website analyzed), plus Apify's $0.00005 start charge per run.** Invalid URLs, duplicates, sites that fail to load or show a bot challenge, and sites with nothing detected are free.

## Who uses it
- Sales and lead-gen teams building lists of Shopify, WordPress or HubSpot users
- Agencies auditing a prospect's stack before a pitch
- Market researchers measuring technology adoption across thousands of domains
- AI agents answering "what does example.com use for analytics?"

## What it does

- Loads each page once (plain HTTP, no browser) and matches it against **~7,700 open technology fingerprints** (the community [webappanalyzer](https://github.com/enthec/webappanalyzer) set that continues the original open-source Wappalyzer rules).
- Checks response headers, cookies, `<meta>` tags, script URLs, inline scripts, page HTML, CSS selectors and the URL.
- Optional DNS check (on by default): MX/TXT/NS/SOA/CNAME records reveal the **email provider** (Google Workspace, Microsoft 365, Zoho...), DNS host and SaaS verifications.
- Adds implied technologies the way Wappalyzer does (WordPress → PHP + MySQL; Shopify theme → Shopify).
- Versions when the site exposes them (e.g. `WordPress 6.4.2`, `Nginx 1.25.3`, `PHP 8.2.1`).
- Bulk: up to 10,000 sites per run, 10 in parallel by default. About 3 sites per second with the default 1 GB memory (CPU-bound matching).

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
| `urls` | — | Domains or URLs. `https://` is added if missing; falls back to `http://` if HTTPS fails. Emails work too (the domain is checked). |
| `categories` | all | Only return these categories (case-insensitive). A site with nothing in them is free. |
| `minConfidence` | 50 | Hide weak hints below this score (0–100). |
| `checkDns` | true | Detect email provider / DNS host from DNS records. |
| `includeEvidence` | false | Add where each technology was found (`header:server`, `scriptSrc`, `meta:generator`, `dns:MX`...). |
| `includeWebsite` | false | Add each technology's homepage URL. |
| `datasetId` + `urlField` | — / `url` | Read websites from another actor's dataset (read-only access). |
| `maxConcurrency` | 10 | Sites loaded in parallel (1–30). |
| `timeoutSecs` | 20 | Per-site timeout; timeouts are free. |

## Output (one item per website, values illustrative)

```json
{
  "inputIndex": 0,
  "input": "wordpress.org/news",
  "url": "https://wordpress.org/news",
  "finalUrl": "https://wordpress.org/news/",
  "httpStatus": 200,
  "ok": true,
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

Rows that are not charged have `ok: false` (or `technologiesCount: 0`) and a plain-English `error`, e.g. `"Domain does not resolve (no DNS record)."`, `"Blocked by Cloudflare bot challenge; the real page could not be read. Not charged."`, `"No known technology detected (free)."`. The run itself never fails because of one bad site.

## Pricing

| Event | Price |
|---|---|
| Website analyzed (page loaded with HTTP 2xx/3xx and ≥1 technology found) | $0.001 |
| Invalid URL, duplicate, timeout, DNS error, bot challenge, HTTP error, nothing detected | free |

Apify adds a $0.00005 start charge per run. The actor respects your "Max cost per run": it reserves budget before loading sites, so it never returns more paid rows than you allowed.

## Honest limits

- **No browser.** Technologies that can only be seen by running JavaScript (some single-page apps, tags injected later by a tag manager) may be missed. Most popular CMS, shop platforms, analytics, CDNs and servers are found from HTML, headers and script URLs. In exchange it is fast and cheap.
- Only the page you give is loaded (the homepage if you give a domain). Shop and blog subpages sometimes reveal more.
- Sites behind aggressive bot protection (Cloudflare challenge, DataDome, Akamai...) return an error row and are **not charged**. No proxies are used.
- Detection quality follows the open fingerprint set; it is the same rule format as Wappalyzer, but not Wappalyzer's paid service.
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
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/website-tech-stack-detector").call(run_input={"urls":["wordpress.org/news","www.allbirds.com","vercel.com"]})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row.get("url"), [t["name"] for t in row.get("technologies", [])][:10])
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/website-tech-stack-detector').call({"urls":["wordpress.org/news","www.allbirds.com","vercel.com"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

Add the actor as a tool: `https://mcp.apify.com?tools=dealerstealer/website-tech-stack-detector`

Example input for one site: `{"urls": ["stripe.com"], "checkDns": false}` → one item with `byCategory` you can read directly.

## Categories you can filter on

CMS, Ecommerce, Analytics, Tag managers, Advertising, Retargeting, Marketing automation, CRM, Live chat, Payment processors, Buy now pay later, JavaScript frameworks, JavaScript libraries, UI frameworks, Web frameworks, Static site generator, Page builders, Programming languages, Web servers, Reverse proxies, CDN, Caching, PaaS, IaaS, Hosting, Security, Cookie compliance, Email, Webmail, Font scripts, A/B Testing, Reviews, SEO, Shopify apps, Shopify themes, WordPress plugins, WordPress themes, Form builders, Search engines, Video players, Maps, Customer data platform, Personalisation, Feature management, Authentication, Accessibility, Translation, Artificial Intelligence, and ~60 more (109 total, same names as Wappalyzer).

## Data source and license

Fingerprints: [enthec/webappanalyzer](https://github.com/enthec/webappanalyzer) (GPL-3.0), pinned to a fixed commit and downloaded when the actor is built. This actor only fetches public pages and public DNS records; it does not collect personal data.
