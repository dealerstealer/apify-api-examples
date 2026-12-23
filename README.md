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
| [Shopify App Store Tracker: Ratings, Reviews, Pricing, Ranks](https://apify.com/dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword) | Shopify apps: rating, review count, pricing plans and category ranks, with changes since your last run. | $1.00 per 1,000 (app) |
| [Dataset Cleaner & Converter (CSV, JSON, Excel)](https://apify.com/dealerstealer/dataset-cleaner-converter) | Messy CSV/JSON/Excel → deduplicated, trimmed, normalized rows; convert between formats. | $0.20 per 1,000 (clean row) |
| [Email Validator: MX/DNS, Disposable & Typo Check](https://apify.com/dealerstealer/email-validator-mx-check) | Emails → valid/risky/invalid with MX provider, disposable and role flags and typo fixes. No emails sent. | $0.20 per 1,000 (email) |
| [URL Status & Redirect Checker: Bulk HTTP Codes, Chains](https://apify.com/dealerstealer/url-status-redirect-checker) | Bulk-check URLs: HTTP status, every redirect hop, loops, 404s, DNS/TLS errors, response time. Verify old->new redirect maps for migrations. $0.30 per 1,000, no start fee. | $0.30 per 1,000 (URL checked) |
| [Website Tech Stack Detector: BuiltWith & Wappalyzer Alternative](https://apify.com/dealerstealer/website-tech-stack-detector) | BuiltWith & Wappalyzer alternative: find what any list of websites is built with: CMS, ecommerce platform, analytics, CDN, frameworks, email provider. 7,700 fingerprints, no browser. $1 per 1,000 sites, failed sites free. | $1.00 per 1,000 (Website analyzed) |
| [ATS Jobs Scraper: Company Career Pages, 13 ATS](https://apify.com/dealerstealer/obd2-trouble-code-lookup) | Company names or career page URLs → all open jobs with full descriptions from 13 ATS (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday and more). ATS auto-detect, one schema, only-new mode. | $1.00 per 1,000 (job) |
| [App Store Top Charts Tracker: Ranks & Daily Changes](https://apify.com/dealerstealer/tax-id-validator) | Apple App Store top free, paid and grossing charts for any country and category, with rank change since your last run, new entries and drop-outs. Official Apple RSS. | $0.30 per 1,000 (chart row) |
| [Sitemap URL Extractor: All Page URLs, lastmod, Only New](https://apify.com/dealerstealer/sitemap-url-extractor) | Website domain or sitemap URL → every page URL with lastmod, images and hreflang, found via robots.txt, sitemap indexes and .gz files. Use it to list all pages of a site before crawling, catch newly published pages (only-new mode) or run SEO audits. $0.20 per 1,000 URLs. | $0.20 per 1,000 (URL extracted) |

## Run any of them with one call

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~ACTOR-NAME/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ ...input from the actor page... }'
```

`ACTOR-NAME` is the last part of the actor URL. The Input tab on each actor page shows the fields and a ready example.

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

- [ai-image-upscaler](actors/ai-image-upscaler/README.md)
- [app-store-keyword-rank-tracker](actors/app-store-keyword-rank-tracker/README.md)
- [app-store-reviews-scraper](actors/app-store-reviews-scraper/README.md)
- [app-store-top-charts-tracker](actors/app-store-top-charts-tracker/README.md)
- [apple-podcasts-search-episodes-charts](actors/apple-podcasts-search-episodes-charts/README.md)
- [ats-jobs-scraper-company-careers](actors/ats-jobs-scraper-company-careers/README.md)
- [barcode-isbn-validator-and-converter-upc-ean-gtin](actors/barcode-isbn-validator-and-converter-upc-ean-gtin/README.md)
- [bluesky-posts-monitor](actors/bluesky-posts-monitor/README.md)
- [business-days-public-holidays-calculator-200-countries](actors/business-days-public-holidays-calculator-200-countries/README.md)
- [car-shipping-cost-estimator-us-zip-to-zip](actors/car-shipping-cost-estimator-us-zip-to-zip/README.md)
- [chrome-web-store-extension-tracker](actors/chrome-web-store-extension-tracker/README.md)
- [crypto-prices-market-cap-api](actors/crypto-prices-market-cap-api/README.md)
- [dataset-cleaner-converter](actors/dataset-cleaner-converter/README.md)
- [domain-pack-rdap-dns-ssl](actors/domain-pack-rdap-dns-ssl/README.md)
- [email-validator-mx-check](actors/email-validator-mx-check/README.md)
- [fda-food-recalls](actors/fda-food-recalls/README.md)
- [federal-register-watch-new-us-rules-notices-by-keyword](actors/federal-register-watch-new-us-rules-notices-by-keyword/README.md)
- [google-news-monitor](actors/google-news-monitor/README.md)
- [greenhouse-lever-ashby-jobs](actors/greenhouse-lever-ashby-jobs/README.md)
- [hacker-news-monitor](actors/hacker-news-monitor/README.md)
- [hail-storm-history-by-address-and-date-noaa](actors/hail-storm-history-by-address-and-date-noaa/README.md)
- [html-to-markdown](actors/html-to-markdown/README.md)
- [image-ocr-text-extractor](actors/image-ocr-text-extractor/README.md)
- [kalshi-prediction-markets-odds](actors/kalshi-prediction-markets-odds/README.md)
- [keyword-suggest-expander](actors/keyword-suggest-expander/README.md)
- [mastodon-hashtag-monitor](actors/mastodon-hashtag-monitor/README.md)
- [mastodon-hashtag-posts-monitor](actors/mastodon-hashtag-posts-monitor/README.md)
- [nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls](actors/nhtsa-recall-feed-new-us-vehicle-tire-child-seat-recalls/README.md)
- [obd2-trouble-code-lookup](actors/obd2-trouble-code-lookup/README.md) (now: ATS jobs scraper)
- [office-to-markdown](actors/office-to-markdown/README.md)
- [page-metadata-extractor](actors/page-metadata-extractor/README.md)
- [pdf-to-text-extractor](actors/pdf-to-text-extractor/README.md)
- [phone-number-validator-formatter-e-164-240-countries](actors/phone-number-validator-formatter-e-164-240-countries/README.md)
- [product-recalls-search-cpsc-fda-food-drugs-devices](actors/product-recalls-search-cpsc-fda-food-drugs-devices/README.md)
- [remote-jobs-feed-5-boards](actors/remote-jobs-feed-5-boards/README.md)
- [rss-atom-feed-reader](actors/rss-atom-feed-reader/README.md)
- [sec-company-report-insider-trades-8-k-events-financials](actors/sec-company-report-insider-trades-8-k-events-financials/README.md)
- [seo-audit-on-page-ai-readiness-checker](actors/seo-audit-on-page-ai-readiness-checker/README.md)
- [shopify-store-products-scraper](actors/shopify-store-products-scraper/README.md)
- [sitemap-url-extractor](actors/sitemap-url-extractor/README.md)
- [smb-ats-jobs-workable-recruitee-smartrecruiters](actors/smb-ats-jobs-workable-recruitee-smartrecruiters/README.md)
- [sports-scores-multi-league](actors/sports-scores-multi-league/README.md)
- [substack-new-posts-monitor](actors/substack-new-posts-monitor/README.md)
- [tax-id-validator](actors/tax-id-validator/README.md) (now: App Store top charts tracker)
- [telegram-channel-posts-scraper](actors/telegram-channel-posts-scraper/README.md)
- [url-status-redirect-checker](actors/url-status-redirect-checker/README.md)
- [vin-report-specs-recalls-complaints-nhtsa](actors/vin-report-specs-recalls-complaints-nhtsa/README.md)
- [website-screenshot-html-to-image](actors/website-screenshot-html-to-image/README.md)
- [website-tech-stack-detector](actors/website-tech-stack-detector/README.md)
- [workday-jobs-scraper](actors/workday-jobs-scraper/README.md)
- [youtube-channel-new-videos-monitor](actors/youtube-channel-new-videos-monitor/README.md)

## Use with AI agents

Add the Apify MCP server to Claude, Cursor or any MCP client and ask for the actor by name, for example `dealerstealer/greenhouse-lever-ashby-jobs`. The agent reads the input schema and calls it for you.

Missing an API you need? Open an issue and describe the data you want.
