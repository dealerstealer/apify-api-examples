# Image OCR: Image to Text Extractor API (100+ Languages, Bulk)

Image OCR API: image URLs → extracted text in 100+ languages, with lines, confidence and positions. Bulk image to text for screenshots, scans, receipts, invoices and labels. $0.90 per 1,000 images; images without text are free.

**Run it on Apify:** https://apify.com/dealerstealer/image-ocr-text-extractor

## Price
**$0.90 per 1,000** (Image with text read: $0.0009 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Back-office automation reading receipts, invoices and scanned forms
- Developers and AI agents that need the text of a screenshot or photo
- E-commerce and data teams extracting text from labels and product images

## Input
| Field | Type | Description |
|---|---|---|
| `imageUrls` | array | Links to images to read (JPEG, PNG, WebP, AVIF, GIF first frame, TIFF, SVG). data:image/...;base64 URIs also work. Example: ["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"] |
| `imageUrlsText` | string | Alternative for humans: paste links, one per line. Added to imageUrls. Example: https://example.com/receipt.jpg |
| `datasetId` | string | Read image links from another run's dataset (e.g. a scraper's output). Example: "aBcD1234xyz". Pick it from your Apify storages or paste its ID; the run gets read-only access to just this dataset. |
| `datasetField` | string | Field holding the image URL in each dataset item. Dot paths, lists (first link) and {url} objects work. Default "imageUrl". Example: "images" or "photo.url". |
| `languages` | array | Language(s) of the text, up to 5. Tesseract codes (eng, deu, fra, spa, ita, por, nld, pol, rus, ukr, chi_sim, jpn are built in; 100+ others like ara, hin, kor, tur are downloaded once per run) or short codes (en, de, zh, ja).… |
| `pageLayout` | string | How text is laid out. "auto" fits most images; try "sparse" for UI screenshots, signs and product labels. Default "auto". Example: "sparse". |
| `includeLines` | boolean | Add "lines": each text line with its confidence and position (x0,y0,x1,y1 in original image pixels). Default true. Example: false for text only. |
| `includeWords` | boolean | Add per-word text, confidence and position inside each line (bigger output). Default false. Example: true for highlighting or redaction. |
| `minWordConfidence` | integer | Drop words Tesseract is less sure about (0-99). 0 keeps everything. Default 0. Example: 50 to remove noise from photos. |
| `onlyWithText` | boolean | Skip rows for failed images and images without text (they are free either way). Default false. Example: true. |
| `dedupe` | boolean | Process each link once (duplicates are free and not output). Default true. Example: false. |
| `maxImages` | integer | Stop after this many links. Default 1000. Example: 50. |
| `maxFileSizeMb` | integer | Larger files are skipped (free). Default 20. Example: 10. |
| `maxMegapixels` | integer | Larger images are skipped (free). Default 60. Example: 100. |
| `timeoutSecs` | integer | Max seconds to download one image link; slow or stuck links are skipped (free). Default 30. Example: 60. |
| `maxConcurrency` | integer | Images read at the same time. Default: automatic from memory and CPU (about 1 per 300 MB). Example: 4. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~image-ocr-text-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"imageUrls":["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/image-ocr-text-extractor").call(run_input={"imageUrls": ["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/image-ocr-text-extractor').call({"imageUrls":["https://raw.githubusercontent.com/naptha/tesseract.js/master/benchmarks/data/testocr.png"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/image-ocr-text-extractor` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/image-ocr-text-extractor
