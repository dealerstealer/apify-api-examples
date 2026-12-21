# Shopify Products Scraper: Prices, Variants & Stock, $0.40/1K

Shopify store URLs → the full product catalog as JSON: title, price, compare-at price, on-sale flag, variants with SKU and stock status, vendor, tags, images and description. Whole store or one collection. No API key, no proxy, respects robots.txt. $0.40 per 1,000 products.

**Run it on Apify:** https://apify.com/datatools_lab/shopify-store-products-scraper

[![shopify-store-products-scraper actor](https://apify.com/actor-badge?actor=datatools_lab/shopify-store-products-scraper)](https://apify.com/datatools_lab/shopify-store-products-scraper)

**$0.40 per 1,000 products · errors, non-Shopify stores and empty results are free · no login, no API key · press Start and the prefilled store returns its catalog in seconds.**

Shopify products scraper for any public Shopify store: give store URLs and get the whole product catalog as clean JSON - title, price, compare-at price, on-sale flag, variants with SKU and stock status, vendor, product type, tags, images and plain-text description. Works with a whole store or one collection. No API key, no login, no browser, no proxy: it reads the store's public `/products.json` catalog and respects each store's robots.txt.

**Price: $0.40 per 1,000 products ($0.0004 per row).** Error rows, non-Shopify stores and empty results are free.

## What you can use it for
- Competitor price monitoring: schedule a daily run and compare `price`, `compareAtPrice` and `available`
- Product research and dropshipping: export a full catalog with variants, SKUs and images to CSV or Excel
- Restock and new-product alerts: watch `available`, `createdAt` and `updatedAt`
- Feeding product data to AI agents, RAG or a price-comparison tool

## Input
| Field | Notes |
|---|---|
| `stores` | Store domains or URLs, e.g. `allbirds.com` (required). A collection URL such as `https://store.com/collections/sale` scrapes only that collection |
| `collection` | Optional collection handle applied to every store, e.g. `sale` |
| `maxProductsPerStore` | Default 250, up to 25,000 |
| `rowPerVariant` | `true` = one row per variant (size/color) instead of one row per product |
| `includeDescription` | Plain-text product description, default `true` |
| `failIfEmpty` | `true` = mark the run as failed instead of returning a free error row (useful in pipelines), default `false` |

Example input:
```json
{ "stores": ["allbirds.com", "https://colourpop.com/collections/best-sellers"], "maxProductsPerStore": 100 }
```

## Output
One row per product (values below are illustrative):
```json
{ "store": "example-store.com", "productId": "7234567890", "title": "Classic Tee", "handle": "classic-tee", "url": "https://example-store.com/products/classic-tee", "vendor": "Example", "productType": "T-Shirts", "tags": ["cotton", "new"], "price": 20, "priceMax": 22, "compareAtPrice": 25, "onSale": true, "available": true, "variantsCount": 2, "options": [{ "name": "Size", "values": ["S", "M"] }], "image": "https://cdn.shopify.com/.../tee.jpg", "images": ["https://cdn.shopify.com/.../tee.jpg"], "createdAt": "2026-10-01T10:00:00-04:00", "updatedAt": "2026-12-10T08:30:00-05:00", "publishedAt": "2026-10-02T09:00:00-04:00", "description": "Soft cotton tee.", "variants": [{ "variantId": "41234567", "variantTitle": "S", "sku": "TEE-S", "price": 20, "compareAtPrice": 25, "available": true, "option1": "S", "option2": null, "option3": null, "grams": 150, "requiresShipping": true }], "valid": true, "scrapedAt": "2026-12-14T21:00:00.000Z" }
```
With `rowPerVariant: true` each variant becomes its own flat row with the product fields plus `variantId`, `variantTitle`, `sku`, `price`, `compareAtPrice`, `available` and `option1-3` - handy for spreadsheets.

Prices are in the store's default currency (the catalog endpoint does not name the currency). `available` is the in-stock flag the store publishes; exact inventory counts are not public and are not returned.

## Stores that return nothing
A store that is not on Shopify, is password-protected, has closed its public catalog or disallows it in robots.txt gives one free row with `valid: false` and the reason. You are never charged for these rows.

## How much does it cost to scrape a Shopify store?

You pay $0.0004 per product row, plus Apify's start fee of $0.00005 per run (256 MB memory). Error rows, non-Shopify stores and empty results are free.

| Example run | Products | Cost |
|---|---|---|
| Quick test (prefilled store, 250 products) | 250 | about $0.10 |
| A mid-size store | 2,000 | $0.80 |
| 10 competitor stores | 25,000 | $10.00 |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~shopify-store-products-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"stores":["allbirds.com"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/shopify-store-products-scraper").call(run_input={"stores": ["allbirds.com"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents / MCP
MCP server URL with this actor preselected: `https://mcp.apify.com?tools=datatools_lab/shopify-store-products-scraper`.

Flat input and predictable rows, so an agent can call it as a tool through the Apify MCP server: "what does allbirds.com sell under $100 and what is in stock?" becomes `{ "stores": ["allbirds.com"], "maxProductsPerStore": 250, "includeDescription": false }`. Check `valid` on each row; error rows carry `error` and are free.

## Pricing
Pay per result: **$0.0004 per row** ($0.40 per 1,000 products, or per 1,000 variant rows with `rowPerVariant`). Error rows, non-Shopify stores and empty results are free. Example: a 2,000-product catalog = $0.80. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies.

The actor paces itself (about one request per second per store, 250 products per request) and stops politely if a store rate-limits it, keeping what it already collected.

## FAQ

**Do I need the store's API key?** No. It reads the public `/products.json` catalog that Shopify stores publish.

**Can I scrape only one collection?** Yes, give a collection URL or set `collection`, e.g. `sale`.

**One row per size or color?** Turn on `rowPerVariant`; each variant becomes its own row with SKU, price and stock.

**How do I monitor prices daily?** Save the input as a task, add a daily schedule and compare `price`, `compareAtPrice` and `available`.

**What if a store is not on Shopify or blocks it?** You get a free row with `valid: false` and the reason.

## More tools from us
- [Google News Scraper & Monitor (only new articles)](https://apify.com/datatools_lab/google-news-monitor) – $1.50 per 1,000 articles
- [App Store Reviews Scraper](https://apify.com/datatools_lab/app-store-reviews-scraper) – $0.09 per 1,000 reviews
- [Google, YouTube & Amazon Autocomplete keywords](https://apify.com/datatools_lab/keyword-suggest-expander) – $0.30 per 1,000
- [Substack New Posts Monitor](https://apify.com/datatools_lab/hacker-news-monitor)
- [Telegram Channel Scraper](https://apify.com/datatools_lab/bluesky-posts-monitor)
