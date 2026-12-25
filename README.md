# Data APIs on Apify: ready-to-run examples

Small, cheap, pay-per-result data APIs. No subscriptions, no API keys for the data sources, errors are free. Each one runs with a single HTTP call and returns clean JSON. Built for developers, automations and AI agents (all work with the Apify MCP server).

**Try free in 30 seconds:** open any actor below and press *Start* with an empty input: email validator, HTML to Markdown and tech stack detector return free demo rows, no setup.

Cheaper alternatives, priced per 1,000 results:
- **Email validation** (ZeroBounce / NeverBounce pre-filter): $0.20 per 1,000 emails, MX + disposable + typo check, no emails sent.
- **HTML / web page to Markdown for RAG and LLMs** (Jina Reader / Firecrawl style): $0.30 per 1,000 pages.
- **Website tech stack lookup** (BuiltWith / Wappalyzer alternative): $1 per 1,000 sites.
- **VIN decoder with NHTSA recalls and complaints**: $1.10 per 1,000 VINs, invalid VINs free.
- **Company career page jobs** (Greenhouse, Lever, Ashby, Workday and 10 more ATS): from $1 per 1,000 jobs.

## Guides

- [URL to Markdown for RAG and LLMs (Jina Reader / Firecrawl alternative, $0.30/1K)](guides/url-to-markdown-for-rag.md)
- [Bulk email validation as a ZeroBounce / NeverBounce pre-filter ($0.20/1K)](guides/bulk-email-validation-before-zerobounce.md)
- [Bulk VIN recall check for car dealers: inventory CSV in, report CSV out ($1.10/1K)](guides/vin-bulk-recall-check-for-dealers.md)
- [n8n templates, import in 1 click: lead list cleanup, web pages to Markdown knowledge base, PDF to RAG chunks](n8n/README.md)

## The APIs

| API | What you get | Price |
|---|---|---|
| [Greenhouse, Lever & Ashby Jobs Scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs) | Open jobs from any company on Greenhouse, Lever or Ashby: title, department, location, remote flag, posted date and apply link. Only-new mode for job alerts. | $1.29 per 1,000 (job) |
| [Workable, Recruitee & SmartRecruiters Jobs](https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters) | Open jobs from company career pages hosted on Workable, Recruitee or SmartRecruiters as JSON. | $1.00 per 1,000 (job) |
| [Remote Jobs Feed (5 boards)](https://apify.com/dealerstealer/remote-jobs-feed-5-boards) | Fresh remote jobs from five public job boards in one clean feed. | $0.80 per 1,000 (job) |
| [VIN Report: Specs, Recalls & Complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa) | Decode any VIN with official free NHTSA data: specs, safety recalls and owner complaints in one clean JSON row per VIN. No API keys, built for LLM agents and automations. Invalid VINs are free. For used-car dealers, buyers, repair shops and fleets. | $1.10 per 1,000 (VIN report) |
| [Car Shipping Cost Estimator (US, ZIP to ZIP)](https://apify.com/dealerstealer/car-shipping-cost-estimator-us-zip-to-zip) | Estimate auto transport cost and transit days between US ZIP codes or cities: road miles, price range, open or enclosed trailer, inoperable vehicles. Honest estimate, not a quote. Clean JSON, no API keys, built for LLM agents. For dealers, brokers and buyers. | $10.00 per 1,000 (Shipping estimate) |
| [Business Days & Public Holidays Calculator (200+ Countries)](https://apify.com/dealerstealer/business-days-public-holidays-calculator-200-countries) | Add or count business days, check if a date is a working day, list public holidays for 200+ countries. Clean JSON, no API key, fast, built for LLM agents and automations. Errors are free. For logistics, payroll and scheduling tools. | $0.50 per 1,000 (Calculation) |
| [Product Recalls Search: CPSC + FDA (Food, Drugs, Devices)](https://apify.com/dealerstealer/product-recalls-search-cpsc-fda-food-drugs-devices) | Keyword, brand, UPC/model or date range → US product recalls from CPSC and FDA (food, drugs, devices) with product, company, hazard, remedy and official link. Use it to check whether a product or brand was recalled, or to monitor new recalls for retail, import and safety teams. | $2.00 per 1,000 (Recall record) |
| [SEC Company Report: Insider Trades, 8-K Events, Financials](https://apify.com/dealerstealer/sec-company-report-insider-trades-8-k-events-financials) | One clean report per ticker or CIK from SEC EDGAR: recent Form 4 insider trades, 8-K events in plain words, key financials (revenue, net income, cash, debt, TTM). Clean JSON, no API keys, built for LLM agents. Bad tickers are free. For investors and analysts. | $15.00 per 1,000 (Company report) |
| [NHTSA Recall Feed - New US Vehicle, Tire & Child Seat Recalls](https://apify.com/dealerstealer/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls) | Official NHTSA safety recalls (vehicles, equipment, tires, child seats) by date, manufacturer, component or keyword. onlyNew mode for daily alerts. Clean JSON, no API keys, built for LLM agents. Pay per recall. For dealers, fleets, insurers and repair shops. | $1.00 per 1,000 (Recall delivered) |
| [Phone Number Validator & Formatter (E.164, 240 countries)](https://apify.com/dealerstealer/phone-number-validator-formatter-e-164-240-countries) | Validate and normalize phone numbers in bulk: E.164 and national formats, country and line type. Clean JSON, offline, no API key, built for LLM agents and automations. Pay only for valid numbers. For CRMs, marketers and developers. | $0.50 per 1,000 (Valid phone number) |
| [Barcode & ISBN Validator and Converter (UPC, EAN, GTIN)](https://apify.com/dealerstealer/barcode-isbn-validator-and-converter-upc-ean-gtin) | Validate UPC, EAN, GTIN-14, ISBN-10/13 and ISSN codes, fix check digits and Excel-damaged codes, convert between formats. Clean JSON, no API keys, instant, built for LLM agents. Pay only for valid codes. For sellers, librarians and data teams. | $0.30 per 1,000 (Code validated) |
| [Shopify App Store Tracker: Ratings, Reviews, Pricing, Ranks](https://apify.com/dealerstealer/shopify-app-store-tracker) | Shopify apps: rating, review count, pricing plans and category ranks, with changes since your last run. | $1.00 per 1,000 (app) |
| [Y Combinator Companies Scraper](https://apify.com/dealerstealer/dataset-cleaner-converter) | YC startups by batch, industry, status, location or hiring flag: one-liner, website, team size, tags, launch date. | $0.89 per 1,000 (company) |
| [Email Validator: MX/DNS, Disposable & Typo Check](https://apify.com/dealerstealer/email-validator-mx-check) | Emails → valid/risky/invalid with MX provider, disposable and role flags and typo fixes. No emails sent. | $0.20 per 1,000 (email) |
| [URL Status & Redirect Checker: Bulk HTTP Codes, Chains](https://apify.com/dealerstealer/url-status-redirect-checker) | Bulk-check URLs: HTTP status, every redirect hop, loops, 404s, DNS/TLS errors, response time. Verify old->new redirect maps for migrations. $0.30 per 1,000. | $0.30 per 1,000 (URL checked) |
| [Website Tech Stack Detector: BuiltWith & Wappalyzer Alternative](https://apify.com/dealerstealer/website-tech-stack-detector) | BuiltWith & Wappalyzer alternative: find what any list of websites is built with: CMS, ecommerce platform, analytics, CDN, frameworks, email provider. 7,700 fingerprints, no browser. $1 per 1,000 sites, failed sites free. | $1.00 per 1,000 (Website analyzed) |
| [ATS Jobs Scraper: Company Career Pages, 13 ATS](https://apify.com/dealerstealer/ats-jobs-scraper-company-careers) | Company names or career page URLs → all open jobs with full descriptions from 13 ATS (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday and more). ATS auto-detect, one schema, only-new mode. | $1.00 per 1,000 (job) |
| [App Store Top Charts Tracker: Ranks & Daily Changes](https://apify.com/dealerstealer/app-store-top-charts-tracker) | Apple App Store top free, paid and grossing charts for any country and category, with rank change since your last run, new entries and drop-outs. Official Apple RSS. | $0.30 per 1,000 (chart row) |
| [Sitemap URL Extractor: All Page URLs, lastmod, Only New](https://apify.com/dealerstealer/sitemap-url-extractor) | Website domain or sitemap URL → every page URL with lastmod, images and hreflang, found via robots.txt, sitemap indexes and .gz files. Use it to list all pages of a site before crawling, catch newly published pages (only-new mode) or run SEO audits. $0.20 per 1,000 URLs. | $0.20 per 1,000 (URL extracted) |
| [SEO Audit Tool: Score, Fixes & AI Readiness](https://apify.com/dealerstealer/seo-audit-on-page-ai-readiness-checker-api) | URLs → SEO score, prioritized issues with fixes, and which AI crawlers robots.txt blocks. | $2.00 per 1,000 (page) |
| [URL & HTML to Markdown](https://apify.com/dealerstealer/html-to-markdown) | Web pages → clean Markdown for LLMs and RAG, optional chunks. | $0.30 per 1,000 (page) |
| [PDF to Text](https://apify.com/dealerstealer/pdf-to-text-extractor) | PDF links → text, page count, title, author and dates. | $2.00 per 1,000 (PDF) |
| [Telegram Channel Scraper](https://apify.com/datatools_lab/bluesky-posts-monitor) | Public channels → posts with text, date, views and media. Only-new mode, no login. | $0.50 per 1,000 (post) |
| [Substack New Posts Monitor](https://apify.com/datatools_lab/hacker-news-monitor) | List of newsletters → only the posts you have not seen, full text of free posts. | $0.30 per 1,000 (post) |
| [YC Startup Jobs](https://apify.com/datatools_lab/keyword-suggest-expander) | Open jobs at YC startups with salary, equity %, visa and remote as clean fields. | $0.30 per 1,000 (job) |
| [Product Hunt Launches Monitor](https://apify.com/datatools_lab/sports-scores-multi-league) | New launches by category from the official public feeds, only-new mode. | $0.80 per 1,000 (launch) |
| [Google Play App Tracker](https://apify.com/datatools_lab/crypto-prices-market-cap-api) | Installs, rating, last update, What's new, plus changes since your last run. | $0.50 per 1,000 (app) |
| [Chrome Web Store Tracker](https://apify.com/datatools_lab/kalshi-prediction-markets-odds) | Extension users, rating and version, plus changes since your last run. | $0.50 per 1,000 (extension) |
| [UK Companies House Lookup](https://apify.com/datatools_lab/apple-podcasts-search-episodes-charts) | UK company status, address, SIC codes, filing deadlines and overdue flags. | $1.00 per 1,000 (company) |

Some store addresses keep an older slug from a previous version of the actor; the title and the description on the page are the current ones.

## Run any of them with one call

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~ACTOR-NAME/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ ...input from the actor page... }'
```

`ACTOR-NAME` is the last part of the actor URL. If the URL starts with `apify.com/datatools_lab/`, use `datatools_lab~ACTOR-NAME`. The Input tab on each actor page shows the fields and a ready example.

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/vin-report-specs-recalls-complaints-nhtsa").call(run_input={"vins": ["1HGCM82633A004352"]})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row)
```

## Full example

- Jobs API with curl, Python and Node.js: https://github.com/dealerstealer/greenhouse-lever-ashby-jobs-api

## More examples

- [AI Image Upscaler API: Real-ESRGAN 2x/4x, Bulk, from $0.006](actors/ai-image-upscaler/README.md)
- [App Store Keyword Rank Tracker & iOS App Search API](actors/app-store-keyword-rank-tracker/README.md)
- [App Store Reviews Scraper: iOS Reviews by Country, Filter by Stars](actors/app-store-reviews-scraper/README.md)
- [App Store Top Charts Tracker: Ranks & Daily Changes](actors/app-store-top-charts-tracker/README.md)
- [ATS Jobs Scraper: company career pages from 13 ATS](actors/ats-jobs-scraper-company-careers/README.md)
- [Barcode & ISBN Validator and Converter (UPC, EAN, GTIN)](actors/barcode-isbn-validator-and-converter-upc-ean-gtin/README.md)
- [Business Days & Public Holidays Calculator (200+ Countries)](actors/business-days-public-holidays-calculator-200-countries/README.md)
- [Car Shipping Cost Estimator (US, ZIP to ZIP)](actors/car-shipping-cost-estimator-us-zip-to-zip/README.md)
- [Google Trends Trending Now: many countries in one run, only new trends](actors/kalshi-prediction-markets-odds/README.md)
- [Domain Availability Checker + WHOIS (RDAP)](actors/domain-pack-rdap-dns-ssl/README.md)
- [Email Validator: MX/DNS, Disposable & Typo Check](actors/email-validator-mx-check/README.md)
- [Google News Scraper & Monitor: Keyword Alerts, Only New Articles](actors/google-news-monitor/README.md)
- [Google Play App Tracker API (installs, rating, update date, What's new)](actors/crypto-prices-market-cap-api/README.md)
- [Greenhouse, Lever & Ashby Jobs Search: by title, no company list needed](actors/greenhouse-lever-ashby-jobs/README.md)
- [Image OCR: Image to Text Extractor API (100+ Languages, Bulk)](actors/image-ocr-text-extractor/README.md)
- [Mastodon Scraper: Hashtag & Account Monitor, $0.49/1K Posts](actors/mastodon-hashtag-posts-monitor/README.md)
- [NHTSA Recall Feed - New US Vehicle, Tire & Child Seat Recalls](actors/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls/README.md)
- [Page Metadata Extractor: Open Graph, Twitter Card, JSON-LD](actors/page-metadata-extractor/README.md)
- [PDF to Text & Markdown Extractor: page-cited chunks for RAG](actors/pdf-to-text-extractor/README.md)
- [Phone Number Validator & Formatter (E.164, 240 countries)](actors/phone-number-validator-formatter-e-164-240-countries/README.md)
- [Product Hunt Launches Monitor by Category](actors/sports-scores-multi-league/README.md)
- [Product Recalls Search: CPSC + FDA (Food, Drugs, Devices)](actors/product-recalls-search-cpsc-fda-food-drugs-devices/README.md)
- [Remote Jobs Scraper: RemoteOK, Remotive, Jobicy — $0.80/1K](actors/remote-jobs-feed-5-boards/README.md)
- [RSS Feed Reader & Scraper: RSS/Atom to JSON — $1 per 1K Feeds](actors/rss-atom-feed-reader/README.md)
- [SEC Company Report: Insider Trades, 8-K Events, Financials](actors/sec-company-report-insider-trades-8-k-events-financials/README.md)
- [SEO Audit Tool: On-Page Score, Fixes & AI Readiness, $2/1K](actors/seo-audit-on-page-ai-readiness-checker-api/README.md)
- [Shopify App Store Tracker: ratings, reviews, pricing plans and category ranks](actors/shopify-app-store-tracker/README.md)
- [Shopify Products Scraper & Price Monitor, $0.40/1K](actors/shopify-store-products-scraper/README.md)
- [Sitemap URL Extractor: All Page URLs, lastmod, Only New](actors/sitemap-url-extractor/README.md)
- [Substack Scraper: New Posts Monitor (only new posts, full text of free posts)](actors/hacker-news-monitor/README.md)
- [Telegram Scraper API: channel posts and keyword search, $0.50 / 1,000 posts](actors/bluesky-posts-monitor/README.md)
- [UK Companies House Lookup: company profiles, SIC codes and overdue filings](actors/apple-podcasts-search-episodes-charts/README.md)
- [Website to Markdown Crawler: RAG Chunks, Only Changed Pages](actors/html-to-markdown/README.md)
- [URL Status & Redirect Checker: Bulk HTTP Codes, Chains, Migrations](actors/url-status-redirect-checker/README.md)
- [VIN Decoder & Report API: specs, recalls and complaints (NHTSA)](actors/vin-report-specs-recalls-complaints-nhtsa/README.md)
- [Website Screenshot API & Visual Change Monitor, $0.50/1K](actors/website-screenshot-html-to-image/README.md)
- [Website Tech Stack Detector: BuiltWith & Wappalyzer Alternative](actors/website-tech-stack-detector/README.md)
- [Word, PowerPoint & Excel to Markdown (DOCX, PPTX, XLSX, ODT)](actors/office-to-markdown/README.md)
- [Workable Jobs Scraper & API + Recruitee, SmartRecruiters](actors/smb-ats-jobs-workable-recruitee-smartrecruiters/README.md)
- [Y Combinator Companies Scraper: YC Startup Directory API](actors/dataset-cleaner-converter/README.md)
- [YC Startup Jobs API (Work at a Startup jobs as JSON)](actors/keyword-suggest-expander/README.md)

## Use with AI agents

Add the Apify MCP server to Claude, Cursor or any MCP client and ask for the actor by name, for example `dealerstealer/greenhouse-lever-ashby-jobs`. The agent reads the input schema and calls it for you.

Missing an API you need? Open an issue and describe the data you want.
