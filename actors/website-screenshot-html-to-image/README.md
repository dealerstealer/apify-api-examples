# Website Screenshot API & Visual Change Monitor, $0.50/1K

Website screenshot API: links or HTML → PNG, JPEG, WebP or PDF, on several devices in one run. Compare mode shows what changed on a page since your last run: changed %, area and a picture with changes in red. Full page or one element, no cookie banners. $0.50 per 1,000 images, failed pages free.

**Run it on Apify:** https://apify.com/dealerstealer/website-screenshot-html-to-image

[![website-screenshot-html-to-image actor](https://apify.com/actor-badge?actor=dealerstealer/website-screenshot-html-to-image)](https://apify.com/dealerstealer/website-screenshot-html-to-image)

**$0.50 per 1,000 screenshots or PDFs · failed pages, timeouts and duplicates are free · no login · nothing required: press Start and the prefilled page comes back as an image link in seconds.**

Give it links or HTML and get pictures or PDFs back. Three jobs in one tool:

1. **Screenshots in bulk**: first screen, full page or one element, on desktop, tablet and mobile in the same run.
2. **What changed on this page?** Run it on a schedule with `compareWithPrevious` and every row says if the page looks different, by how many percent and where, with a picture that shows the changes in red.
3. **HTML to image or PDF**: social cards, order badges, charts, email previews, saved web pages.

Input: a list of links and/or HTML, a CSV file, a Google Sheet, or a dataset. Output: one row per image with a direct link, its size and the page status. Cost: $0.0005 per image or PDF ($0.50 per 1,000); bad input, pages that fail to load and duplicates are free.

## What it does

- **Links and HTML, mixed freely**: `https://example.com`, bare domains like `example.com`, and HTML snippets or full HTML documents. Plain strings are detected automatically.
- **Real Chrome rendering** (headless Chromium): CSS, web fonts, SVG, JavaScript charts and lazy-loaded images all work.
- **Viewport, full page or one element**: `fullPage: true` for the whole scrolling page (it scrolls first so lazy images load; very long pages are cut at `maxFullPageHeight` with a note), or `selector: "#pricing"` for one part of the page.
- **HTML snippets are cut to their own size**: `<div class="card">...</div>` gives an image of just the card — handy for social images, badges, receipts and charts made from templates. Full HTML documents use the viewport (use `device: "og-image"` for 1200×630 social previews).
- **Several devices in one run**: `devices: ["desktop", "mobile"]` gives one image per page and device. Presets: desktop, laptop, desktop-hd, tablet, mobile (iPhone size and user agent), og-image; or one device with your own `width`/`height`. Retina with `deviceScaleFactor: 2` or `3`.
- **Visual change monitoring**: `compareWithPrevious: true` compares each screenshot pixel by pixel with the one kept from your earlier run (see below).
- **PDF**: `format: "pdf"` saves the page with selectable text, as one long page or as A4 / Letter pages (`pdfPaper`).
- **Clean shots**: common cookie/consent banners and chat bubbles are hidden with CSS (nothing is clicked or accepted); hide more with `hideSelectors`, add your own `css`, dark mode with `darkMode: true`, transparent background for PNG/WebP.
- **No ads, no trackers**: known ad and tracking services are not loaded (`blockAds: false` keeps them), so pages open faster and the picture shows the page, not the banners.
- **Waits until the page looks finished**, not until its network is silent: pictures on the first screen are loaded, the content has stopped changing, fade-ins are at their last frame.
- **Bulk**: up to 10,000 items per run from a list, a CSV file, a Google Sheet or another Actor's dataset (e.g. one screenshot per website found by a scraper), several pages in parallel. Your own file names via `fileName` or `datasetFileNameField`. Identical items are captured once.
- **Images are stored for you** in the run's key-value store; every row has a ready `imageUrl` that opens without a token. Small images can also be returned inline as base64 (`inlineBase64MaxKb`) for AI agents that cannot open links.
- **Runs inside the Actor** — no outside screenshot service. Pages may load images and fonts from the public web, but never local files or private network addresses.
- **Honest billing**: you pay only for images actually delivered. Empty items, 404s, file downloads, JSON/API links, missing elements, timeouts, blank pages, "Access Denied" and "Robot or human?" pages, bot checks and blocked links are free rows with a plain-English `error`. Your "max cost per run" is respected: money is reserved before each shot, so the Actor never delivers more than you allowed. If Apify restarts a run, finished pages are not captured or charged again. If a long list does not fit into the run time limit, the run stops cleanly before it and tells you how many pages are left.
- **Does not give up easily**: one more try after a network error, HTTP 429 or 5xx; a tracker that never answers does not cost you the page (it is captured without it, with a note); an empty first screen gets a second look; if `example.com` does not answer at all, `www.example.com` and the address without https are tried, and the row says which one opened.

## Monitor a page for visual changes

Save this input as a Task and put it on a schedule (hourly, daily, weekly):

```json
{
  "urls": ["https://news.ycombinator.com", "https://example.com"],
  "devices": ["desktop", "mobile"],
  "compareWithPrevious": true,
  "minChangePercent": 2,
  "monitorName": "competitors"
}
```

- The first run saves the starting screenshots (`changed` is null). Later runs return `changed`, `changedPercent`, `changedArea` (the box around all changes, in screen pixels), `diffImageUrl` (the page in grey with changes in red), `previousImageUrl` and `previousDate`.
- The kept screenshot is replaced only when a change is reported, so a page that drifts slowly is noticed too.
- Very small colour differences are ignored. `minChangePercent` hides small changes; raise it for pages with rotating banners or ads, or watch one part of the page with `selector: "#pricing"`.
- If new content at the top pushes the page down, everything below counts as changed. For long pages, watch one element.
- Every screenshot is charged, changed or not. Kept screenshots live in the key-value store `website-screenshot-monitor` in your account.

## Input example

```json
{
  "items": [
    "https://example.com",
    { "url": "https://example.com/pricing", "selector": "main", "fileName": "pricing" },
    { "html": "<div style='width:600px;padding:32px;background:#1d3557;color:#fff;font:32px sans-serif'>Order #42 has shipped</div>", "fileName": "order-42" }
  ],
  "format": "webp",
  "device": "mobile",
  "fullPage": true
}
```

One screenshot per row of a Google Sheet (shared as "Anyone with the link") or a CSV file: `{"csvUrl": "https://docs.google.com/spreadsheets/d/<id>/edit", "datasetFileNameField": "Company"}`. The column with the addresses is found by itself; name it in `datasetField` to choose another one.

One screenshot per dataset item (e.g. websites from a Google Maps scrape): `{"datasetId": "<id>", "datasetFileNameField": "title"}`. In Google Maps results the field `website` is used, not the link to the map. The sample items of the form are left out when you give a file, a dataset, `urls` or `html`.

## Output example

One row per item:

```json
{
  "inputIndex": 0,
  "source": "url",
  "url": "https://example.com",
  "finalUrl": "https://example.com/",
  "httpStatus": 200,
  "fileName": "example.com.webp",
  "ok": true,
  "error": null,
  "imageUrl": "https://api.apify.com/v2/key-value-stores/<storeId>/records/example.com-0.webp",
  "key": "example.com-0.webp",
  "format": "webp",
  "device": "mobile",
  "width": 1170,
  "height": 2532,
  "pdfPages": null,
  "sizeBytes": 48211,
  "title": "Example Domain",
  "changed": null,
  "changedPercent": null,
  "changedArea": null,
  "diffImageUrl": null,
  "previousImageUrl": null,
  "previousDate": null,
  "base64": null
}
```

With `compareWithPrevious` a changed page looks like this (from our test page, where the price block changed):

```json
{ "changed": true, "changedPercent": 2.03, "changedArea": { "x": 0, "y": 162, "width": 340, "height": 63 } }
```

A failed item is one row with `ok: false`, e.g. `"error": "HTTP 404. Not charged."`, `"error": "Element \"#pricing\" not found or not visible on the page. Not charged."` or `"error": "The link is a file download (PDF, ZIP, ...), not a web page. Not charged."` (free; hide these with `onlyOk: true`). `width`/`height` are real pixels (viewport × pixel density). Run totals are saved in the key-value store as `OUTPUT`.

Images stay in the run's default key-value store for your account's data-retention period; download them or copy them to your own storage if you need them longer.

## Pricing

| Event | Price | When |
|---|---|---|
| Screenshot created | $0.0005 | One image or PDF made and saved. Two devices = two images. The comparison and the red picture are included |

Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. 1,000 images = $0.50. Speed in our test on 27 December 2026: 60 big home pages (Stripe, BBC, Apple, Notion, Zoom, IKEA...) took 4 min 43 s with 4 GB of memory (the default for lists); 47 came back as clean pictures, 13 refused automated visits, asked for a human check or did not load, and were free. HTML snippets are much faster, about 0.2 s each.

## Who uses it
- Developers rendering HTML snippets into images (order cards, social cards, receipts)
- Marketing teams watching competitor pricing and landing pages for visual changes
- QA teams and agencies checking their sites on desktop and mobile after a release
- Teams that archive web pages as PDF or images
- Automation builders who need a picture of a page inside a workflow or an AI agent

## All input fields
| Field | Type | Description |
|---|---|---|
| `items` | array | Main input. Each item becomes one image. An item is a string (an http(s) link, a bare domain like "example.com", or HTML — detected automatically) or an object: {"url": "https://example.com", "fileName": "home", "selector":… |
| `urls` | array | Web pages to capture, one per line. Example: ["https://example.com/pricing"]. Pages that fail to load are free. With no input at all, one sample page is captured for free. |
| `html` | string | Shortcut for one image: paste HTML here. Snippets are cut to their own size; full pages (<html>...</html>) use the viewport. Example: "<div style='padding:20px;background:#eee'>Hello</div>". |
| `fileName` | string | Name of the image made from "html" above. Example: "banner-black-friday". |
| `csvUrl` | string | Public link to a list of pages: Google Sheet, CSV, TSV, TXT, Dropbox or GitHub, up to 25 MB. One image per row, at most `maxItems`. |
| `datasetId` | string | One image per item of another run's dataset. Example: "aBcD1234efGH". The run gets read-only access to just this dataset. |
| `datasetField` | string | Column or field (dot path allowed for datasets) with the link or HTML. Default "url": found by itself. |
| `datasetFileNameField` | string | Optional column or field used as the image file name. Example: "sku". |
| `format` | string | png (sharp, supports transparency), jpeg (small, photos), webp (smallest, supports transparency) or pdf (selectable text). Example: "webp". Default "png". |
| `pdfPaper` | string | Only for format pdf. single-page (one long page), a4 or letter. Default "single-page". |
| `quality` | integer | 1–100, ignored for PNG. Example: 70 for small files. Default 80. |
| `device` | string | Screen preset: desktop 1366×768, laptop 1440×900, desktop-hd 1920×1080, tablet 768×1024 @2x, mobile 390×844 @3x (iPhone user agent), og-image 1200×630 (social preview size). Example: "mobile". Default "desktop". |
| `devices` | array | Several screens in one run: one image per page and device. Example: ["desktop", "mobile"]. Empty = use the single `device`. |
| `width` | integer | Overrides the device width, 200–3840. Example: 1280. |
| `height` | integer | Overrides the device height, 200–4000. Example: 800. |
| `deviceScaleFactor` | integer | 1, 2 or 3. 2 = retina: the image has twice the pixels of the viewport. Example: 2. Default comes from the device (desktop 1, mobile 3). |
| `fullPage` | boolean | Capture the whole scrolling page instead of the first screen. Example: true. Default false. |
| `maxFullPageHeight` | integer | Very long pages are cut at this height (the row gets a note). Example: 8000. Default 10000. The image never exceeds 16,000 real pixels per side. |
| `scrollToLoad` | boolean | For full-page shots: scroll down first so lazy-loaded images appear. Example: false to save time. Default true. |
| `selector` | string | Capture only this element on every page (per-item "selector" wins). Example: "#pricing-table" or "header". A missing element is a free error row. |
| `compareWithPrevious` | boolean | Compare each screenshot with the one kept from your earlier run. Default false. Not for PDF. |
| `minChangePercent` | integer | `changed` is true when at least this share of the picture is different. 0 = any visible difference. Default 0. |
| `monitorName` | string | Keeps separate histories, for example "competitors" and "my-site". Default "default". |
| `htmlClip` | string | "content": an HTML snippet is cut to its own size (a card, a badge, a chart). "viewport": the snippet is shown on a full screen. Full HTML documents always use the viewport. Example: "viewport". Default "content". |
| `transparentBackground` | boolean | PNG/WebP with a transparent background where the page has none (great for HTML badges and logos). Ignored for JPEG. Example: true. Default false. |
| `darkMode` | boolean | Ask the page for its dark theme (prefers-color-scheme: dark). Example: true. Default false. |
| `hideCookieBanners` | boolean | Hide common consent banners (OneTrust, Cookiebot, Usercentrics, Didomi, Quantcast, ...) and chat widgets with CSS. Nothing is clicked or accepted. Example: false to keep them. Default true. |
| `blockAds` | boolean | Do not load known ad and tracking services. Example: false to capture a page with its ads. Default true. |
| `hideSelectors` | array | CSS selectors to make invisible before the shot. Example: [".ad-slot", "#newsletter-popup"]. |
| `css` | string | CSS added to every page before the shot. Example: "body{font-size:18px}". |
| `waitUntil` | string | When a page counts as loaded: networkidle (safest, default), load, or domcontentloaded (fastest). Example: "load". |
| `waitForSelector` | string | Wait until this element appears before the shot (e.g. a chart). Example: ".chart-ready". Not found = free error row. |
| `delayMs` | integer | Wait this long after loading, for animations. Example: 1000. Default 0. |
| `timeoutSecs` | integer | Max seconds to load one page. If the page itself does not answer in time, the row is free; if only some of its files are late, it is captured without them (with a note). Example: 60. Default 30. |
| `javascript` | boolean | Let pages run their scripts. Example: false for faster, static shots. Default true. |
| `locale` | string | Language the browser reports to sites. Example: "de-DE". Default "en-US". |
| `inlineBase64MaxKb` | integer | Images up to this size are also put into the row as data:image/...;base64 (for AI agents that cannot open links). 0 = off. Example: 300. Default 0. |
| `maxImageSizeMb` | integer | Bigger images are not saved (free error row). Example: 10. Default 20. |
| `maxItems` | integer | Safety cap on items per run. Example: 500. Default 1000, max 10000. |
| `maxConcurrency` | integer | How many pages to capture at once. Example: 4. Default: picked from memory (6 websites at once at 4 GB, 3 at 2 GB). More than that makes pages time out. |
| `dedupe` | boolean | The same link/HTML (with the same element) is captured once and charged once. Example: false to capture repeats. Default true. |
| `onlyOk` | boolean | Leave failed items out of the dataset (they are free anyway). Example: true. Default false. |

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## How much does it cost to take website screenshots?

You pay $0.0005 for each image saved, plus Apify's start fee per run: $0.0001 for up to 4 images (2 GB of memory), $0.0002 for longer lists, files and datasets (4 GB). The memory is picked from your input; you can set another value in the run options. Pages that fail to load, blocked links, missing elements, timeouts and duplicates cost nothing.

| Example run | Screenshots | Cost |
|---|---|---|
| Quick test (prefilled input: one page, one HTML card) | 2 | about $0.0011 |
| Daily check of 10 pages on desktop and mobile, one month | 600 | about $0.30 |
| 1,000 pages once | 1,000 | $0.50 |
| Thumbnails for a directory | 10,000 | $5.00 |

Add `maxTotalChargeUsd` to cap one run.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~website-screenshot-html-to-image/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":["https://example.com"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/website-screenshot-html-to-image").call(run_input={"items": ["https://example.com"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```


Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/website-screenshot-html-to-image').call({ items: ['https://example.com'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

Add the tool to any MCP client (Claude, ChatGPT, Cursor, ...) with `https://mcp.apify.com?tools=dealerstealer/website-screenshot-html-to-image`. Example input an agent can send:

```json
{ "items": ["https://example.com"], "format": "jpeg", "quality": 70, "inlineBase64MaxKb": 300 }
```

The row's `base64` field holds the image directly, so a vision model can look at it without downloading anything.

## Limits — please read

- The default run time limit is 10 minutes, enough for about 100 heavy websites at 4 GB. For longer lists raise **Timeout** in the run options (or `timeout` in the API call); more memory also makes the run faster.
- Sites that block automated browsers (strong bot protection, logins, CAPTCHAs) give a free error row; the common bot-check pages (Cloudflare, AWS WAF, Akamai, DataDome, Imperva, PerimeterX, Fastly) are recognised and never charged, an unknown one may come back as a picture. This Actor uses no proxies and does not log in.
- Cookie banners are hidden by a list of known banner selectors; an unknown banner may still show — add it to `hideSelectors`.
- PDF works for whole pages and HTML, not for a single `selector`.
- Full-page images are capped at 16,000 real pixels per side (a browser limit) and at `maxFullPageHeight`. On `mobile` (density 3) that is 5,333 CSS px; set `deviceScaleFactor: 1` for longer pages.
- Only public web pages: links to `localhost`, private IP ranges and cloud metadata addresses are refused.
- You are responsible for having the right to capture and use the pages you screenshot.

## FAQ

**Can I get an alert when a page changes?** Schedule the run with `compareWithPrevious` and connect an Apify integration (Slack, email, webhook, Make, n8n). Act on rows where `changed` is true; the `OUTPUT` record also lists `changedPages`.

**PDF of a web page?** Yes, `format: "pdf"`. It looks like the page on the screen, not like its print version.

**Full page or just the first screen?** Both; choose full page, viewport or one CSS element.

**Mobile screenshots?** Yes, pick a mobile device size; retina (2x) and dark mode are options too.

**Can I turn HTML into an image?** Yes. Put the HTML in the input, e.g. for social cards, badges or email previews.

**Where is the image?** Each dataset row has a direct link to the file in the run's key-value store, plus width, height and page status.

**Sites behind login or strong bot protection?** Not supported. They give a free error row (an unknown block page may come back as a picture); no proxies or logins are used.

## More tools from us
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [Image OCR: image to text in 100+ languages](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
