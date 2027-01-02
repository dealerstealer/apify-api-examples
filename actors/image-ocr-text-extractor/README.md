# Image & Scanned PDF to Text: Bulk OCR API (100+ Languages)

Run it on Apify: [https://apify.com/dealerstealer/image-ocr-text-extractor](https://apify.com/dealerstealer/image-ocr-text-extractor)

**$0.90 per 1,000 images · $1.80 per 1,000 scanned PDF pages · no text, broken links and duplicates are free · no API key · nothing required: press Start and the prefilled image is read in seconds.**

Call this when you need the text inside images: screenshots, scanned PDFs, receipts, invoices, product labels, signs. Input: image or PDF links (or another Actor's dataset). Output: one JSON item per image or PDF page with the full text, lines with confidence and position, and (optional) receipt fields (merchant, date, total, tax), QR codes and barcodes. Cost: $0.0009 per image and $0.0018 per PDF page with readable text; images and pages without text, broken links and duplicates are free.

Give it links. It downloads each file, draws the pages of a PDF, cleans it up (turns phone photos upright, removes transparency, enlarges small screenshots) and reads it with **Tesseract 5**, the open-source OCR engine. You get the text, and for every line its confidence and its position in the image.

- **Formats:** scanned PDF (every page), JPEG, PNG, WebP, AVIF, HEIC iPhone photos, TIFF (every page), GIF (first frame), SVG, `data:` base64 URIs. GitHub file pages and Dropbox or Google Drive share links are turned into direct links
- **Languages:** 12 built in — English, German, French, Spanish, Italian, Portuguese, Dutch, Polish, Russian, Ukrainian, Chinese (simplified), Japanese — plus 100+ more (Arabic, Hindi, Korean, Turkish, Greek, Hebrew, Thai, Vietnamese…) downloaded once per run. Up to 5 languages at once.
- **Receipts and invoices:** switch on `receiptFields` and each row also gets merchant, date, total, subtotal, tax, tip, amount still due, currency and document number, at no extra charge. `totalVerified` tells you which totals agree with the other amounts on the same receipt, so you know which ones to check by eye.
- **PDFs made on a computer:** the text stored in the page is used when it matches what the page shows. It is exact, tables come row by row, and it is much faster than OCR. `textSource` says `pdf` or `ocr` for every page.
- **QR codes and barcodes:** switch on `readCodes` and each row also gets `codes` with type, value and position, at no extra charge.
- **Layout:** automatic page layout reads tables and receipts line by line; a "sparse" mode for screenshots and labels.
- **A list from a Google Sheet or CSV:** give the link in `csvUrl`, for example the answers of a form where people upload receipts. The column with the images is found by itself, and `keepColumns` copies your own columns into `source`, so each text stays tied to a name or ID. The files themselves must be open to anyone with the link.
- **Turned pages:** scans and photos turned by 90°, 180° or 270° are read correctly; `textRotation` tells you how far the page was turned.
- **Positions:** line (and optionally word) boxes in original image pixels — useful for highlighting, redaction or cropping.
- **Fair billing:** you pay only when text was actually found. Blank images, photos without text, pages that come out as unreadable noise, 404s, HTML pages, damaged or locked files and duplicate links cost nothing. If Apify restarts a run, finished images and pages are not charged again.
- **No external API, no API key.** Everything runs inside the Actor.

## Input

| Field | What it is | Default |
|---|---|---|
| `imageUrls` | List of image or PDF links | — |
| `imageUrlsText` | Same, one link per line (for people using the form) | — |
| `csvUrl` | Public link to a Google Sheet, CSV, TSV, TXT, JSON or JSONL file with image or PDF links, up to 25 MB | — |
| `datasetId` | Read links from another run's dataset | — |
| `datasetField` | Column or field with the link, e.g. `receipt` or `images`. `imageUrl` is used when it is there, otherwise the one that holds images is found by itself | `imageUrl` |
| `keepColumns` | Columns of the file or dataset copied into `source`, e.g. `["employee"]`; `["*"]` = all simple ones | — |
| `languages` | Language codes, e.g. `["eng"]`, `["eng","deu"]`, `["zh"]` | `["eng"]` |
| `receiptFields` | Add `receipt` with merchant, date, total, subtotal, tax, currency, document number and a total check | `false` |
| `dateOrder` | How to read 03/04/2026 on receipts: `auto`, `dmy`, `mdy` | `auto` |
| `readCodes` | Add `codes`: QR codes and barcodes with type, value and position | `false` |
| `pdfText` | `auto` uses the text stored in a PDF page when it is good, `ocr` always reads the picture | `auto` |
| `pageLayout` | `auto`, `sparse`, `singleBlock`, `singleColumn`, `singleLine` | `auto` |
| `includeLines` / `includeWords` | Add line / word details with confidence and boxes | `true` / `false` |
| `minWordConfidence` | Drop words below this confidence (0–99) | `0` |
| `onlyWithText` | Output only images and pages where text was found | `false` |
| `maxPagesPerFile` | Read only the first N pages of each PDF or TIFF | `50` |
| `pdfDpi` | How sharp PDF pages are drawn; 300 for very small print | `200` |
| `maxImages`, `maxFileSizeMb`, `maxMegapixels`, `timeoutSecs`, `maxConcurrency` | Limits | 1000, 50, 60, 30, auto |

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

Receipts from a spreadsheet, with the name of the person next to each result:

```json
{
  "csvUrl": "https://docs.google.com/spreadsheets/d/<id>/edit",
  "keepColumns": ["Employee"],
  "receiptFields": true,
  "includeLines": false
}
```

If the same file is in the list twice, it is read and charged once and only the first row comes back; set `dedupe` to `false` to get both.

## Output

One row per image. A PDF or TIFF gives one row per page, with `page` and `pageCount`; rows can arrive out of order, so sort by `inputIndex` and `page`.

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
  "textRotation": 0,
  "page": 1,
  "pageCount": 1,
  "codes": null,
  "textSource": "ocr",
  "note": null,
  "ocrMs": 1076
}
```

### Scanned PDF

Input: `{"imageUrls": ["https://raw.githubusercontent.com/ocrmypdf/OCRmyPDF/main/tests/resources/cardinal.pdf"], "includeLines": false}`

A 4-page scan with every page turned a different way gives 4 rows. Page 2, shortened:

```json
{
  "inputIndex": 0,
  "page": 2,
  "pageCount": 4,
  "ok": true,
  "hasText": true,
  "text": "The LinnSequencer\n32 Track MIDI Sequence Recorder\n\n...",
  "wordCount": 709,
  "meanConfidence": 95.8,
  "imageFormat": "pdf",
  "textRotation": 90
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
  "tip": null,
  "amountDue": null,
  "currency": "MYR",
  "documentNumber": "593101",
  "totalVerified": true,
  "verifiedBy": "cash minus change, subtotal plus tax"
}
```

`totalVerified` is `true` when the total equals cash minus change, or subtotal plus tax (with the tip or minus a discount when printed), read from the same image. `amountDue` is the "Balance due" line of an invoice: 0 when it is paid, while `total` stays the invoice total. A field that was not found is `null`. `receipt` is `null` when the image does not look like a receipt or invoice. `dateAmbiguous: true` means a date like 03/04/2026 could be read both ways: set `dateOrder`.

### QR codes and barcodes

Input: `{"imageUrls": ["https://raw.githubusercontent.com/zxing/zxing/master/core/src/test/resources/blackbox/ean13-1/1.png"], "readCodes": true}`

```json
"codes": [
  { "type": "EAN13", "value": "8413000065504", "bbox": { "x0": 181, "y0": 152, "x1": 505, "y1": 296 } }
]
```

Also read: QR, Micro QR, Data Matrix, Aztec, PDF417, EAN-8, UPC-A, UPC-E, Code 128, Code 39, Code 93. `codes` is an empty list when nothing was found. An image with a code but no readable text is free.

A failed image looks like `{"ok": false, "error": "HTTP 404", "text": null, ...}` and is not charged. An image without text gives `{"ok": true, "hasText": false, "text": ""}` and is not charged either.

Run totals (images with text, without text, failed, duplicates, charged) are saved in the `OUTPUT` record of the run's key-value store.

## Pricing

**$0.0009 per image where text was found** ($0.90 per 1,000). **A PDF page counts as two images: $0.0018 per page where text was found** ($1.80 per 1,000). A TIFF page counts as one image. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Free: images and pages without text, download errors, HTTP errors, web pages, damaged or password-protected files, too-large files, duplicates. The run respects your "max cost per run" limit and stops cleanly when it is reached.

## Who uses it
- Back-office automation reading receipts, invoices, scanned PDFs and forms
- Archives and law, medical or property offices turning old scans into searchable text
- Developers and AI agents that need the text of a screenshot or photo
- E-commerce and data teams extracting text from labels and product images

## How much does it cost to extract text from images and PDFs?

You pay $0.0009 for each image and $0.0018 for each PDF page that contained readable text, plus Apify's start fee of $0.0002 per run (4 GB memory). There is no separate fee for images or pages that were checked but had no text.

| Example run | Images | Cost |
|---|---|---|
| Quick test (prefilled input) | 1 | about $0.001 |
| A batch of receipts | 1,000 | $0.90 |
| A 100-page scanned PDF | 100 pages | $0.18 |
| A product-label archive | 20,000 | $18.00 |

Add `maxTotalChargeUsd` to cap one run.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~image-ocr-text-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"imageUrls":["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/image-ocr-text-extractor").call(run_input={"imageUrls": ["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

Node.js (`npm i apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/image-ocr-text-extractor').call({
  imageUrls: ['https://raw.githubusercontent.com/ocrmypdf/OCRmyPDF/main/tests/resources/cardinal.pdf'],
  includeLines: false,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((x) => `${x.page}/${x.pageCount}: ${x.text}`));
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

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

- **Receipt fields, measured on 300 scanned receipts** from the public SROIE dataset (worn, low-resolution Malaysian till receipts): total correct on 71%, date on 68%. Of the 103 totals marked `totalVerified: true`, 101 were correct. Check the other totals by eye. Most misses are OCR reading a faded digit wrong.
- Receipt fields are read with plain rules, not an AI model. Labels in English, German, French, Spanish, Italian, Dutch, Polish, Russian and Ukrainian are known; the accuracy above was measured on English receipts only. Line items are not split out.
- **Best for printed text.** Handwriting is mostly not readable. Captchas are not supported.
- Blurry, dark, skewed or low-resolution phone photos lose words. Check `meanConfidence`: above ~85 is usually clean, below ~60 expect mistakes.
- Tables come out as text lines (columns separated by spaces), not as structured cells.
- Blurred, tilted or very small QR codes and barcodes can be missed: 8 of 9 test photos of the ZXing project were read.
- Pages turned by 90°, 180° or 270° are detected; a page tilted by 10–45° is not straightened.
- Stored PDF text is not used when pictures cover more than a tenth of the page, when most of the page is drawings, or when the text is hidden or broken: that page is read by OCR. For long PDFs made on a computer our [PDF to Text Extractor](https://apify.com/dealerstealer/pdf-to-text-extractor) costs less: $0.002 per file, not per page.
- With `textSource: "pdf"` the confidence is always 100, because nothing was guessed.
- Files longer than `maxPagesPerFile` are cut; `note` tells you when that happened.
- PDF pages are drawn at 200 DPI; very small print may need `pdfDpi: 300`.
- A bare "$" is reported as USD unless the receipt shows Canadian or Australian tax words; with only "GST" on it, `currency` is `null`.
- Amounts without cents ($11, ¥1,639) are read only on documents that print no cents at all and show a currency sign.
- **BMP files and PDFs that need a password are not supported** — they fail for free.
- Each extra language makes OCR slower. Choose only the languages that are really in the images.
- Speed, measured on Apify with the default 4 GB of memory: 30 dense pages of PDFs made on a computer in 8 seconds (stored text), the same 30 pages by OCR in 200 seconds, 16 receipts in 6 seconds. The default 10-minute run therefore reads roughly 90 dense scanned pages or 1,000 receipts; set a longer run timeout for more. A run that is short of time stops by itself, keeps what it has read and says so.
- Do not lower the memory for PDFs: with 1 GB a dense page took more than 30 seconds.

## Privacy

Files are processed in memory and are not stored; only the text you see in the dataset is saved.

## FAQ

**Which languages?** English by default; add any of 100+ Tesseract languages (e.g. deu, fra, spa, rus, ukr, chi_sim). Choose only the languages really in the images: each one slows OCR down.

**Do I pay for images without text?** No. Images with no confident words, download errors and non-images are free.

**Can it read receipts and invoices?** Yes. Set `receiptFields: true` to get merchant, date, total, subtotal, tax, currency and document number next to the text. Filter on `receipt.totalVerified` to separate totals that passed a cross-check from those to review. Line items are not split out.

**Does it read scanned PDFs?** Yes, every page up to `maxPagesPerFile` (50 by default), one row per page. Blank pages are free.

**Can it read QR codes and barcodes?** Yes. Set `readCodes: true`; the values come in `codes`, free of charge.

**Can I give a spreadsheet?** Yes, a public link in `csvUrl`: a Google Sheet shared as "Anyone with the link", or a CSV on Dropbox or GitHub. Excel files must be saved as CSV first.

**iPhone HEIC photos?** Yes, no conversion needed.

**Are my images stored?** No. They are processed in memory; only the text is saved to your dataset.

## More tools from us
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
