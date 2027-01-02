# Shopify Products Scraper & Price Monitor, $0.40/1K

**Run it on Apify:** https://apify.com/datatools_lab/shopify-store-products-scraper

[![shopify-store-products-scraper actor](https://apify.com/actor-badge?actor=datatools_lab/shopify-store-products-scraper)](https://apify.com/datatools_lab/shopify-store-products-scraper)

**$0.40 per 1,000 products · turn on "Only what changed" and unchanged products are free · no login, no API key · press Start and the prefilled store returns its catalog in seconds.**

Shopify scraper for any public Shopify store. It does two jobs:

1. **Catalog export.** Store, collection or product links in, clean JSON, CSV or Excel out: title, price, compare-at price, on-sale flag, real discount in percent, variants with SKU, barcode and stock count, vendor, type, tags, images and description.
2. **Price and stock monitor.** Run it on a schedule with `onlyChanges` on and get only price drops, price increases, back in stock, sold out, new and removed products, each with the old and the new price. You do not pay for products that stayed the same.

It reads the public product data that Shopify stores publish and respects each store's robots.txt. No browser and no proxy needed.

**Price: $0.0004 per returned row ($0.40 per 1,000).** Error rows, the first check of a monitor, unchanged products, repeated products and empty results are free. If a run is interrupted and restarted, rows already in its dataset are not charged again.

**Included in the price, no add-on fees:** barcodes (UPC, EAN, GTIN) and exact stock counts where the store publishes them, prices and currency for the country you choose, and stores with their own front end (Shopify Hydrogen).

## Who uses it
- **Shop owners:** know the same day when a competitor cuts a price or runs out of stock
- **Dropshippers and product researchers:** export full catalogs with variants, SKUs and images
- **Resellers and buyers:** back-in-stock alerts for a list of exact product links
- **Brands:** check that resellers keep the agreed price
- **AI agents and developers:** product data for RAG, price comparison and alerts

## Input
| Field | Default | Notes |
|---|---|---|
| `stores` | required | One per line: a store (`allbirds.com`), a collection (`https://store.com/collections/sale`) or one product (`https://store.com/products/classic-tee`). Mix them freely |
| `collection` | empty | Collection handle applied to every store, e.g. `sale` |
| `maxProductsPerStore` | 250 | Up to 25,000. For a monitor set it above the size of the catalog |
| `onlyChanges` | `false` | Return only what changed since the last run. The first run remembers the products and is free. Up to 50 stores per run |
| `changeTypes` | all | Any of `price_drop`, `price_increase`, `back_in_stock`, `sold_out`, `new_product`, `new_variant`, `removed` |
| `minPriceChangePercent` | 0 | Ignore smaller price moves. Slow drift is still reported once it adds up to this value |
| `monitorName` | `default` | Give each separate schedule its own name, so they keep separate memory |
| `onSaleOnly` | `false` | Catalog export: only products where a variant costs less than its own compare-at price. Together with `inStockOnly` that same variant must also be in stock |
| `inStockOnly` | `false` | Catalog export: only products in stock |
| `keywords` | empty | Catalog export: only products with one of these words in title, type, vendor or tags, e.g. `hoodie`. Whole words. Products that do not match are free |
| `includeBarcodesAndStock` | `false` | Add `barcode` and `inventoryQuantity` to every variant and `totalInventory` to the product. No extra charge, but slower: about one product per second. Product links always include them |
| `country` | store default | Prices for shoppers from this country: `GB`, `DE` or `Germany`. A link like `https://store.com/en-gb/collections/sale` sets it by itself. Stock is also the stock for that country: a store can have 34 pieces for the UK and 5 for Germany |
| `rowPerVariant` | `false` | One row per size or color instead of one row per product |
| `includeDescription` | `true` | Plain-text product description |
| `failIfEmpty` | `false` | Mark the run as failed when nothing could be read (for pipelines) |

### Example: export a catalog
```json
{ "stores": ["allbirds.com", "https://colourpop.com/collections/best-sellers"], "maxProductsPerStore": 100 }
```

### Example: stock counts and barcodes, prices for Germany
```json
{ "stores": ["passenger-clothing.com"], "maxProductsPerStore": 50, "keywords": ["hoodie"], "includeBarcodesAndStock": true, "country": "DE" }
```

### Example: daily price drop and restock alerts
```json
{ "stores": ["allbirds.com"], "maxProductsPerStore": 5000, "onlyChanges": true, "changeTypes": ["price_drop", "back_in_stock"], "minPriceChangePercent": 5, "monitorName": "competitors" }
```

## Output
Values below are illustrative.

One changed product (`onlyChanges: true`):
```json
{ "store": "example-store.com", "productId": "7234567890", "title": "Classic Tee", "url": "https://example-store.com/products/classic-tee", "price": 20, "compareAtPrice": 25, "onSale": true, "available": true, "changeTypes": ["price_drop", "back_in_stock"], "oldPrice": 25, "newPrice": 20, "priceChangePercent": -20, "changes": [{ "type": "price_drop", "variantId": "41234567", "variantTitle": "S", "sku": "TEE-S", "oldPrice": 25, "newPrice": 20, "changePercent": -20 }, { "type": "back_in_stock", "variantId": "41234568", "variantTitle": "M", "sku": "TEE-M", "oldPrice": null, "newPrice": 20, "changePercent": null }], "previousCheckAt": "2026-12-22T09:00:00.000Z", "valid": true, "scrapedAt": "2026-12-23T09:00:00.000Z", "storeCurrency": "USD", "currency": "USD", "priceCountry": "US" }
```
The row also carries every catalog field shown below. `oldPrice`, `newPrice` and `priceChangePercent` describe the variant with the biggest price move; `changes` lists every changed variant.

One catalog product (`onlyChanges: false`):
```json
{ "store": "example-store.com", "productId": "7234567890", "title": "Classic Tee", "handle": "classic-tee", "url": "https://example-store.com/products/classic-tee", "vendor": "Example", "productType": "T-Shirts", "tags": ["cotton", "new"], "price": 20, "priceMax": 22, "compareAtPrice": 25, "onSale": true, "discountPercent": 20, "available": true, "variantsCount": 2, "options": [{ "name": "Size", "values": ["S", "M"] }], "image": "https://cdn.shopify.com/.../tee.jpg", "images": ["https://cdn.shopify.com/.../tee.jpg"], "createdAt": "2026-10-01T10:00:00-04:00", "updatedAt": "2026-12-10T08:30:00-05:00", "publishedAt": "2026-10-02T09:00:00-04:00", "description": "Soft cotton tee.", "variants": [{ "variantId": "41234567", "variantTitle": "S", "sku": "TEE-S", "price": 20, "compareAtPrice": 25, "available": true, "option1": "S", "option2": null, "option3": null, "grams": 150, "requiresShipping": true }], "valid": true, "scrapedAt": "2026-12-14T21:00:00.000Z", "storeCurrency": "USD", "currency": "USD", "priceCountry": "US" }
```

`onSale` is true only when a variant costs less than its own compare-at price; `discountPercent` is the biggest such discount in the product (`null` when nothing is on sale). `price` is the lowest and `compareAtPrice` the highest value across variants, so take the discount from `discountPercent`, not from those two. In a catalog export a product that appears in several of your links or collections is returned and charged once. In a monitor the same change found through two links (a store and its sale collection) is also charged once.

Free rows have `valid: false`: an `error` with the reason, or `status` = `baseline_saved` (first check), `no_changes` or `duplicates_skipped`. Filter on `valid: true` to keep products only.

`currency` is the currency of the prices in the row and `priceCountry` the country they are for, as the store reports them. `storeCurrency` is the store's own default currency, which can be a different one. Each is `null` when the store does not tell.

`available` is the in-stock flag the store publishes. With `includeBarcodesAndStock`, `inventoryQuantity` is the count the store publishes for a variant: `null` when it hides the number or does not track stock, and it can be negative for oversold items. Product links do not carry `updatedAt`.

## How to get price drop alerts every day
1. Put your competitors in `stores`, turn on `onlyChanges` and set `maxProductsPerStore` above their catalog size.
2. Press Start once. This first check is free and remembers every price and stock flag.
3. Save it as a task and add a daily schedule in Apify.
4. In the task's Integrations tab connect Slack, Gmail, Make, Zapier or a webhook.

Each run compares with the last one per variant, so a price drop on one size is not missed. A product counts as removed only after the whole catalog was read and its own page answers 404 (for a collection: when it is no longer listed there; if the store still counts more products than it listed, the product is reported only after the next run confirms it).

**Wrong link, no charge:** a link to a blog post, an info page or the cart, or a collection link whose only filter cannot be read, gives one free row that says what to paste instead. It is never read as the whole store.

## How much does it cost to scrape a Shopify store?
$0.0004 per returned row, plus Apify's start fee of $0.00005 per run (256 MB memory).

| Example | Rows returned | Cost |
|---|---|---|
| Quick test, 250 products | 250 | about $0.10 |
| Full export of a 2,000-product store | 2,000 | $0.80 |
| Daily monitor of 2,000 products, 30 of them changed | 30 | about $0.012 per day |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~shopify-store-products-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"stores":["allbirds.com"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/shopify-store-products-scraper").call(
    run_input={"stores": ["allbirds.com"], "maxProductsPerStore": 5000, "onlyChanges": True}
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    if item["valid"]:
        print(item["title"], item["changeTypes"], item["oldPrice"], item["newPrice"])
    else:
        print(item.get("message") or item.get("error"))  # first check, no changes, errors
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/shopify-store-products-scraper').call({ stores: ['allbirds.com'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.filter((p) => p.valid));
```

## Use with AI agents / MCP

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

MCP server URL with this actor preselected: `https://mcp.apify.com?tools=datatools_lab/shopify-store-products-scraper`.

Flat input and predictable rows, so an agent can call it as a tool: "what is on sale and in stock at allbirds.com?" becomes `{ "stores": ["allbirds.com"], "onSaleOnly": true, "inStockOnly": true, "includeDescription": false }`. Check `valid` on each row.

## FAQ
**Do I need the store's API key?** No. It reads the public product data that Shopify stores publish.

**Can I track only a few products?** Yes. Put product links in `stores`, up to 500 per run.

**What happens on the first monitor run?** Nothing is charged per product. You get one free row per store that says how many products were remembered.

**Can I see how many units a store has left?** Yes, when the store publishes the number: turn on `includeBarcodesAndStock`. Many stores do, some hide it, then the field is `null`.

**Why did the monitor say the currency changed?** The store showed prices for another country than last time. Set `country` in a monitor, so every check compares the same prices.

**What if a store is not on Shopify or blocks it?** You get a free row with `valid: false` and the reason: not Shopify, password-protected, public catalog closed or not allowed by robots.txt.

**Is a large catalog slow?** It reads 250 products per request and pauses between requests. For very large catalogs raise the run timeout. Barcodes and stock counts are slower, about one product per second, because stores limit how fast they can be read: the default 10-minute run covers about 600 products. If the time runs out, the remaining products come without these two fields and a free row says how many.

## More tools from us
- [Google Play App Tracker](https://apify.com/datatools_lab/crypto-prices-market-cap-api) – installs, rating and update changes
- [Google News Scraper & Monitor](https://apify.com/datatools_lab/google-news-monitor) – only new articles by keyword
- [App Store Reviews Scraper](https://apify.com/datatools_lab/app-store-reviews-scraper) – iOS reviews by country
