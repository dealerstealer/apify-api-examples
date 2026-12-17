# Website Screenshot API & HTML to Image – $0.50 per 1,000

Website screenshot API: page URLs or HTML snippets → PNG, JPEG or WebP images. Full page, first screen or one element, desktop or mobile, retina, dark mode, cookie banners hidden. $0.50 per 1,000 screenshots, failed pages are free.

**Run it on Apify:** https://apify.com/dealerstealer/website-screenshot-html-to-image

## Price
**$0.50 per 1,000** (Screenshot created: $0.0005 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Developers rendering HTML snippets into images (order cards, social cards, receipts)
- Marketing and QA teams capturing pages as PNG, JPEG or WebP
- Automation builders who need a picture of a page inside a workflow or an AI agent

## Input
| Field | Type | Description |
|---|---|---|
| `items` | array | Main input. Each item becomes one image. An item is a string (an http(s) link, a bare domain like "example.com", or HTML — detected automatically) or an object: {"url": "https://example.com", "fileName": "home", "selector":… |
| `urls` | array | Web pages to capture, one per line. Example: ["https://example.com/pricing"]. Pages that fail to load are free. |
| `html` | string | Shortcut for one image: paste HTML here. Snippets are cut to their own size; full pages (<html>...</html>) use the viewport. Example: "<div style='padding:20px;background:#eee'>Hello</div>". |
| `fileName` | string | Name of the image made from "html" above. Example: "banner-black-friday". |
| `datasetId` | string | Make one image per item of another run's dataset. Example: "aBcD1234efGH". Use "datasetField" to say which field holds the link or HTML. Pick it from your Apify storages or paste its ID; the run gets read-only access to just this… |
| `datasetField` | string | Field (dot path allowed) that holds the link or HTML in each dataset item. Example: "website" or "page.url". Default "url". |
| `datasetFileNameField` | string | Optional field used as the image file name. Example: "sku". |
| `format` | string | png (sharp, supports transparency), jpeg (small, photos) or webp (smallest, supports transparency). Example: "webp". Default "png". |
| `quality` | integer | 1–100, ignored for PNG. Example: 70 for small files. Default 80. |
| `device` | string | Screen preset: desktop 1366×768, laptop 1440×900, desktop-hd 1920×1080, tablet 768×1024 @2x, mobile 390×844 @3x (iPhone user agent), og-image 1200×630 (social preview size). Example: "mobile". Default "desktop". |
| `width` | integer | Overrides the device width, 200–3840. Example: 1280. |
| `height` | integer | Overrides the device height, 200–4000. Example: 800. |
| `deviceScaleFactor` | integer | 1, 2 or 3. 2 = retina: the image has twice the pixels of the viewport. Example: 2. Default comes from the device (desktop 1, mobile 3). |
| `fullPage` | boolean | Capture the whole scrolling page instead of the first screen. Example: true. Default false. |
| `maxFullPageHeight` | integer | Very long pages are cut at this height (the row gets a note). Example: 8000. Default 10000. The image never exceeds 16,000 real pixels per side. |
| `scrollToLoad` | boolean | For full-page shots: scroll down first so lazy-loaded images appear. Example: false to save time. Default true. |
| `selector` | string | Capture only this element on every page (per-item "selector" wins). Example: "#pricing-table" or "header". A missing element is a free error row. |
| `htmlClip` | string | "content": an HTML snippet is cut to its own size (a card, a badge, a chart). "viewport": the snippet is shown on a full screen. Full HTML documents always use the viewport. Example: "viewport". Default "content". |
| `transparentBackground` | boolean | PNG/WebP with a transparent background where the page has none (great for HTML badges and logos). Ignored for JPEG. Example: true. Default false. |
| `darkMode` | boolean | Ask the page for its dark theme (prefers-color-scheme: dark). Example: true. Default false. |
| `hideCookieBanners` | boolean | Hide common consent banners (OneTrust, Cookiebot, Usercentrics, Didomi, Quantcast, ...) and chat widgets with CSS. Nothing is clicked or accepted. Example: false to keep them. Default true. |
| `hideSelectors` | array | CSS selectors to make invisible before the shot. Example: [".ad-slot", "#newsletter-popup"]. |
| `css` | string | CSS added to every page before the shot. Example: "body{font-size:18px}". |
| `waitUntil` | string | When a page counts as loaded: networkidle (safest, default), load, or domcontentloaded (fastest). Example: "load". |
| `waitForSelector` | string | Wait until this element appears before the shot (e.g. a chart). Example: ".chart-ready". Not found = free error row. |
| `delayMs` | integer | Wait this long after loading, for animations. Example: 1000. Default 0. |
| `timeoutSecs` | integer | Max seconds to load one page; slower pages are skipped (free). Example: 60. Default 30. |
| `javascript` | boolean | Let pages run their scripts. Example: false for faster, static shots. Default true. |
| `locale` | string | Language the browser reports to sites. Example: "de-DE". Default "en-US". |
| `inlineBase64MaxKb` | integer | Images up to this size are also put into the row as data:image/...;base64 (for AI agents that cannot open links). 0 = off. Example: 300. Default 0. |
| `maxImageSizeMb` | integer | Bigger images are not saved (free error row). Example: 10. Default 20. |
| `maxItems` | integer | Safety cap on items per run. Example: 500. Default 1000, max 10000. |
| `maxConcurrency` | integer | How many pages to capture at once. Example: 4. Default: picked from memory (about 6 at 2 GB). |
| `dedupe` | boolean | The same link/HTML (with the same element) is captured once and charged once. Example: false to capture repeats. Default true. |
| `onlyOk` | boolean | Leave failed items out of the dataset (they are free anyway). Example: true. Default false. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~website-screenshot-html-to-image/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":["https://example.com"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/website-screenshot-html-to-image").call(run_input={"items": ["https://example.com"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/website-screenshot-html-to-image').call({"items":["https://example.com"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/website-screenshot-html-to-image` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/website-screenshot-html-to-image
