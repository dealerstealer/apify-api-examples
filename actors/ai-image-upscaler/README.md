# AI Image Upscaler — Real-ESRGAN 2x/3x/4x, bulk, no API key

**Run it on Apify:** https://apify.com/dealerstealer/ai-image-upscaler (pay per result, no subscription)

Call this when you need small or blurry images made bigger and sharper — product photos for a marketplace, old or compressed web images, thumbnails for print, anime and illustrations. **Input:** a list of direct image links or base64 images (up to 2.1 megapixels each — Full HD 1920×1080 fits). **Output:** one JSON row per image with a download link to the upscaled PNG/JPG/WebP and its new size. **Cost:** $0.006 per started 0.25 megapixel of *input* (500×500 → $0.006, 1000×1000 → $0.024, 1920×1080 Full HD → $0.054); bad links, non-images, too-large images and duplicates are free. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies.

## What it does

- Upscales with **Real-ESRGAN** neural networks running **inside the Actor** — no third-party API, your images are not sent anywhere else.
- **2x, 3x or 4x** (any scale 1.5–4). The network works at 4x; smaller scales are a Lanczos downscale of the 4x result, the same way the official Real-ESRGAN script does it.
- Two models: **general** for photos, products, scans; **anime** for anime, cartoons, illustrations and line art.
- **Denoise level** (general model): `low` keeps grain and texture, `medium` is the official default, `high` cleans heavy JPEG artifacts.
- **Transparency is kept** (PNG/WebP output) and cut-outs keep clean edges, without a dark fringe; grayscale images stay grayscale; EXIF rotation is applied.
- Bulk: up to 2,000 images per run; identical images are processed once and charged once.
- If Apify moves or restarts a run, finished images are not repeated and not charged again.

## Price examples

| input size | units | price |
|---|---|---|
| 300×300, 500×500 (≤ 0.25 MP) | 1 | $0.006 |
| 640×480 | 2 | $0.012 |
| 1000×1000 | 4 | $0.024 |
| 1600×1200 (1.92 MP) | 8 | $0.048 |
| 1920×1080 Full HD (2.07 MP, the limit is 2.1 MP) | 9 | $0.054 |

The scale, model and output format do not change the price. With "Max cost per run" set in run options, the Actor stops before an image it can no longer afford (that image and the rest are free, and are saved as a ready-to-run input, see below).

## Input example

```json
{
  "images": [
    "https://example.com/photos/product-small.jpg",
    { "url": "https://example.com/p/sku-123.png", "id": "sku-123" },
    { "base64": "data:image/jpeg;base64,/9j/4AAQ...", "id": "upload-1" }
  ],
  "model": "general",
  "scale": 4,
  "denoise": "medium",
  "outputFormat": "png"
}
```

Only `images` is required. Defaults: `general`, 4x, `medium` denoise, PNG.

Field names common in other Actors work too: `imageUrls`, `urls`, `startUrls` and `image` are read as `images`, `maxItems` and `limit` as `maxImages`. The last line of the run says how each one was read.

Accepted images: JPEG, PNG, WebP, AVIF, GIF (first frame), TIFF; up to 25 MB file, **2.1 megapixels** and 4000 px per side of input (Full HD 1920×1080 fits; 1920×1200 does not). Links must point **directly to the image file** (not to a web page that shows it) and to a public address.

## Output example

One row per input image, in input order:

```json
{
  "inputIndex": 1,
  "id": "sku-123",
  "source": "https://example.com/p/sku-123.png",
  "ok": true,
  "error": null,
  "imageUrl": "https://api.apify.com/v2/key-value-stores/<storeId>/records/upscaled-0001-4ddbd2f88e.png",
  "key": "upscaled-0001-4ddbd2f88e.png",
  "format": "png",
  "model": "general",
  "denoise": "medium",
  "scale": 4,
  "width": 2000, "height": 2000,
  "inputWidth": 500, "inputHeight": 500,
  "inputMegapixels": 0.25,
  "chargedUnits": 1,
  "transparent": false,
  "grayscale": false,
  "sizeBytes": 5123456,
  "ms": 7900
}
```

Failed items have `"ok": false`, a plain-English `error` ending with "Not charged.", and `chargedUnits: null`. The run's totals are saved as `OUTPUT` in the key-value store. If the run stops at your cost limit, at its time limit or at `maxImages`, the images that were not started are free and are saved as `REMAINING_INPUT` in the same store: paste it as the input of the next run. Upscaled files stay in the run's key-value store for your account's data-retention period — download them if you need them longer.

## Speed and file size

On the default 4 GB memory (1 CPU core): about **30 seconds per input megapixel** with the general model, about 17 s with the anime model (a 500×500 photo takes ~8 s, a Full HD 1920×1080 frame about 1 minute, plus a few seconds to start). A 4x PNG of a 1000×1000 photo is about 40 MB — use `"outputFormat": "jpg"` (~5 MB) or `"webp"` for smaller files.

**Big batches need a longer Timeout.** The default run timeout is 10 minutes, enough for roughly 18 input megapixels with the general model (about 70 photos of 500×500, or 18 of 1000×1000). For more, raise *Timeout* in run options: about 35 seconds per input megapixel. If the time is not enough, the Actor stops cleanly shortly before the limit and lists what is left.

## Run it from code

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~ai-image-upscaler/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"images":["https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/inputs/0014.jpg"],"outputFormat":"jpg"}'
```

This call waits up to 5 minutes, so keep it to about 8 input megapixels; start larger batches as a normal run.

```js
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/ai-image-upscaler').call(
    { images: ['https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/inputs/0014.jpg'] },
    { timeout: 3600 }, // seconds
);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) console.log(item.imageUrl, item.error);
```

## Use with AI agents (MCP)

Add `https://mcp.apify.com?tools=dealerstealer/ai-image-upscaler` to your MCP client. Smallest useful input:

```json
{ "images": ["https://example.com/small.jpg"], "scale": 2, "outputFormat": "jpg" }
```

The Actor runs with limited permissions (it only writes its own dataset and key-value store) and has no Standby mode, so it works with Apify agentic payments.

## Limits and honest notes

- This makes images **larger and sharper-looking**, it does not recover real detail that was never captured. Faces, small text and logos can come out "painted"; check results before publishing.
- Inputs over 2.1 MP are rejected (free) — upscaling an already large photo rarely helps, and CPU time grows with size.
- The alpha channel (transparency) is resized with Lanczos, not by the network.
- No face restoration, no GPU models (Real-ESRGAN x4plus, diffusion upscalers) in this version.

## Models and license

- Models: **realesr-general-x4v3** + **realesr-general-wdn-x4v3** (blended for the denoise level, like the official `denoise_strength`) and **realesr-animevideov3** from [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) by Xintao Wang et al., **BSD 3-Clause License**, Copyright (c) 2021, Xintao Wang. The official weights are downloaded at build time (SHA-256 checked) and converted to ONNX; converted outputs match a reference implementation of the published network to within 0.00001.
- Paper: Wang et al., "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data", ICCVW 2021.
- You are responsible for having the rights to the images you upload.
