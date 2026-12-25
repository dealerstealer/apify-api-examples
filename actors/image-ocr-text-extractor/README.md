# Image OCR: Image to Text Extractor API (100+ Languages, Bulk)

Image OCR API: image URLs → extracted text in 100+ languages, with lines, confidence and positions. Bulk image to text for screenshots, scans, receipts, invoices and labels. $0.90 per 1,000 images; images without text are free.

**Run it on Apify:** https://apify.com/dealerstealer/image-ocr-text-extractor

[![image-ocr-text-extractor actor](https://apify.com/actor-badge?actor=dealerstealer/image-ocr-text-extractor)](https://apify.com/dealerstealer/image-ocr-text-extractor)

**$0.90 per 1,000 images · images without text, broken links and duplicates are free · no API key · nothing required: press Start and the prefilled image is read in seconds.**

Call this when you need the text inside images: screenshots, scanned pages, receipts, invoices, product labels, signs. Input: image links (or another Actor's dataset). Output: one JSON item per image with the full text, lines with confidence and position, and (optional) receipt fields: merchant, date, total, tax. Cost: $0.0009 per image with readable text; images without text, broken links and duplicates are free.

Give it image links. It downloads each image, cleans it up (turns phone photos upright, removes transparency, enlarges small screenshots) and reads it with **Tesseract 5**, the open-source OCR engine. You get the text, and for every line its confidence and its position in the image.

- **Formats:** JPEG, PNG, WebP, AVIF, TIFF, GIF (first frame), SVG, `data:image/...;base64` URIs
- **Languages:** 12 built in — English, German, French, Spanish, Italian, Portuguese, Dutch, Polish, Russian, Ukrainian, Chinese (simplified), Japanese — plus 100+ more (Arabic, Hindi, Korean, Turkish, Greek, Hebrew, Thai, Vietnamese…) downloaded once per run. Up to 5 languages at once.
- **Receipts and invoices:** switch on `receiptFields` and each row also gets merchant, date, total, subtotal, tax, currency and document number, at no extra charge. `totalVerified` tells you which totals agree with the other amounts on the same receipt, so you know which ones to check by eye.
- **Layout:** automatic page layout reads tables and receipts line by line; a "sparse" mode for screenshots and labels.
- **Positions:** line (and optionally word) boxes in original image pixels — useful for highlighting, redaction or cropping.
- **Fair billing:** you pay only when text was actually found. Blank images, photos without text, 404s, HTML pages, PDFs, damaged files and duplicate links cost nothing.
- **No external API, no API key.** Everything runs inside the Actor.

## Input

| Field | What it is | Default |
|---|---|---|
| `imageUrls` | List of image links | — |
| `imageUrlsText` | Same, one link per line (for people using the form) | — |
| `datasetId` + `datasetField` | Read links from another run's dataset, e.g. a scraper's `imageUrl` / `images` field | `imageUrl` |
| `languages` | Language codes, e.g. `["eng"]`, `["eng","deu"]`, `["zh"]` | `["eng"]` |
| `receiptFields` | Add `receipt` with merchant, date, total, subtotal, tax, currency, document number and a total check | `false` |
| `dateOrder` | How to read 03/04/2026 on receipts: `auto`, `dmy`, `mdy` | `auto` |
| `pageLayout` | `auto`, `sparse`, `singleBlock`, `singleColumn`, `singleLine` | `auto` |
| `includeLines` / `includeWords` | Add line / word details with confidence and boxes | `true` / `false` |
| `minWordConfidence` | Drop words below this confidence (0–99) | `0` |
| `onlyWithText` | Output only images where text was found | `false` |
| `maxImages`, `maxFileSizeMb`, `maxMegapixels`, `timeoutSecs`, `maxConcurrency` | Limits | 1000, 20, 60, 30, auto |

Example:

```json
{
  "imageUrls": [
    "https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png",
    "https://example.com/receipt.jpg"
  ],
  "languages": ["eng"]
}
```

## Output

One row per image:

```json
{
  "inputIndex": 0,
  "url": "https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png",
  "finalUrl": "https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png",
  "ok": true,
  "hasText": true,
  "error": null,
  "httpStatus": 200,
  "text": "This is a lot of 12 point text to test the\nocr code and see if it works on all types\nof file format.\n\nThe quick brown dog jumped over the\nlazy fox. ...",
  "lineCount": 8,
  "wordCount": 60,
  "charCount": 220,
  "meanConfidence": 95.2,
  "lines": [
    { "text": "This is a lot of 12 point text to test the", "confidence": 95.2, "bbox": { "x0": 36, "y0": 92, "x1": 581, "y1": 123 } }
  ],
  "languages": "eng",
  "imageFormat": "png",
  "imageWidth": 640,
  "imageHeight": 480,
  "rotatedByExif": false,
  "ocrMs": 1076
}
```

### Receipt fields

Input: `{"imageUrls": ["https://raw.githubusercontent.com/zzzDavid/ICDAR-2019-SROIE/master/data/img/105.jpg"], "receiptFields": true, "includeLines": false}`

Each row then also contains:

```json
"receipt": {
  "merchant": "SWEET FOREST CAFE",
  "date": "2018-02-14",
  "dateRaw": "14-02-2018",
  "dateAmbiguous": false,
  "total": 30.3,
  "subtotal": 28.58,
  "tax": 1.72,
  "currency": "MYR",
  "documentNumber": "593101",
  "totalVerified": true,
  "verifiedBy": "cash minus change, subtotal plus tax"
}
```

`totalVerified` is `true` when the total equals cash minus change, or subtotal plus tax, read from the same image. A field that was not found is `null`. `receipt` is `null` when the image does not look like a receipt or invoice. `dateAmbiguous: true` means a date like 03/04/2026 could be read both ways: set `dateOrder`.

A failed image looks like `{"ok": false, "error": "HTTP 404", "text": null, ...}` and is not charged. An image without text gives `{"ok": true, "hasText": false, "text": ""}` and is not charged either.

Run totals (images with text, without text, failed, duplicates, charged) are saved in the `OUTPUT` record of the run's key-value store.

## Pricing

**$0.0009 per image where text was found** ($0.90 per 1,000). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Free: images without text, download errors, HTTP errors, non-images, PDFs, HEIC, damaged files, too-large files, duplicates. The run respects your "max cost per run" limit and stops cleanly when it is reached.

## Who uses it
- Back-office automation reading receipts, invoices and scanned forms
- Developers and AI agents that need the text of a screenshot or photo
- E-commerce and data teams extracting text from labels and product images

## How much does it cost to extract text from images?

You pay $0.0009 for each image that contained readable text, plus Apify's start fee of $0.00005 per run (1 GB memory). There is no separate fee for images that were checked but had no text.

| Example run | Images | Cost |
|---|---|---|
| Quick test (prefilled input) | 1 | about $0.001 |
| A batch of receipts | 1,000 | $0.90 |
| A product-label archive | 20,000 | $18.00 |

Add `maxTotalChargeUsd` to cap one run.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~image-ocr-text-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"imageUrls":["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/image-ocr-text-extractor").call(run_input={"imageUrls": ["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`), read receipts and keep only checked totals:
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/image-ocr-text-extractor').call({
  imageUrls: ['https://raw.githubusercontent.com/zzzDavid/ICDAR-2019-SROIE/master/data/img/105.jpg'],
  receiptFields: true,
  includeLines: false,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.filter((r) => r.receipt?.totalVerified).map((r) => r.receipt));
```

## Use with AI agents (MCP)

Add this Actor as a tool in any MCP client (Claude, Cursor, etc.):

```
https://mcp.apify.com?tools=dealerstealer/image-ocr-text-extractor
```

Example tool input an agent can send:

```json
{ "imageUrls": ["https://example.com/screenshot.png"], "languages": ["eng"], "includeLines": false }
```

Set `includeLines: false` to get just the text and keep responses small.

## How accurate is it? (honest limits)

Tested on clean scans, screenshots, receipts, tables, a German invoice, Russian and Chinese text, and the classic Tesseract test images: clean printed text comes out almost perfectly (mean confidence 90–96).

- **Receipt fields, measured on 260 scanned receipts** from the public SROIE dataset (worn, low-resolution Malaysian till receipts; the rules were tuned on part of them): total correct on 75%, date on 78%, merchant name on 74%. Of the 102 totals marked `totalVerified: true`, 101 were correct. Of the other totals found, about two in three were correct, so check those by eye. Most misses are OCR reading a faded digit wrong.
- Receipt fields are read with plain rules, not an AI model. Labels in English, German, French, Spanish, Italian, Dutch, Polish, Russian and Ukrainian are known; the accuracy above was measured on English receipts only. Line items are not split out.
- **Best for printed text.** Handwriting is mostly not readable. Captchas are not supported.
- Blurry, dark, skewed or low-resolution phone photos lose words. Check `meanConfidence`: above ~85 is usually clean, below ~60 expect mistakes.
- Tables come out as text lines (columns separated by spaces), not as structured cells.
- Text rotated 90° inside the image is not detected; phone photos with EXIF orientation are turned upright automatically.
- **HEIC (iPhone), BMP and PDF files are not supported** yet — they fail for free. For PDFs with a text layer use a PDF-to-text Actor.
- Each extra language makes OCR slower. Choose only the languages that are really in the images.
- Speed: about 1 second of CPU per typical image; a run with 1 GB memory handles roughly 15–60 images per minute depending on size. Use 2–4 GB memory for big batches.

## Privacy

Images are processed in memory and are not stored; only the text you see in the dataset is saved.

## FAQ

**Which languages?** English by default; add any of 100+ Tesseract languages (e.g. deu, fra, spa, rus, ukr, chi_sim). Choose only the languages really in the images: each one slows OCR down.

**Do I pay for images without text?** No. Images with no confident words, download errors and non-images are free.

**Can it read receipts and invoices?** Yes. Set `receiptFields: true` to get merchant, date, total, subtotal, tax, currency and document number next to the text. Filter on `receipt.totalVerified` to separate totals that passed a cross-check from those to review. Line items are not split out.

**HEIC or PDF files?** Not supported yet; they fail for free.

**Are my images stored?** No. They are processed in memory; only the text is saved to your dataset.

## More tools from us
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
