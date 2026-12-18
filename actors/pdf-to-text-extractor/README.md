# PDF to Text Extractor & Parser: Bulk PDF URLs, LLM-ready

Bulk PDF parser: PDF links in, clean text out. Full text or chosen pages, page count, title, author and dates per PDF. arXiv and paper pages are followed to the PDF. $2 per 1,000 PDFs, not per page; failed or scanned PDFs are free.

**Run it on Apify:** https://apify.com/dealerstealer/pdf-to-text-extractor

[![pdf-to-text-extractor actor](https://apify.com/actor-badge?actor=dealerstealer/pdf-to-text-extractor)](https://apify.com/dealerstealer/pdf-to-text-extractor)

**$2 per 1,000 PDFs, not per page · failed downloads, scanned PDFs without text and duplicates are free · no login · nothing required: press Start and the prefilled paper is extracted in seconds.**

Call this when you need the text of PDF files that are online: research papers, reports, invoices, manuals, government forms. Input: a list of PDF URLs. Output: one JSON item per URL with the plain text, page count, title, author and dates. Cost: **$0.002 per PDF** ($2 per 1,000), no per-page fee; failed downloads, scanned PDFs without text and bad inputs are free.

## What you get for each PDF

- `text`: the extracted plain text (all pages, or only the pages you choose)
- `pageCount`, `pagesExtracted`, `charCount`, `wordCount`
- metadata: `title`, `author`, `subject`, `keywords`, `creator`, `producer`, `createdAt`, `modifiedAt` (ISO dates)
- optional `pages`: text of every page separately
- `ok` and a plain-English `error` when something went wrong

Every row has the same fields; unknown values are `null`.

Handy extras:

- **arXiv links work as-is**: `https://arxiv.org/abs/1706.03762` is turned into the PDF link.
- **Paper landing pages** that carry a standard `citation_pdf_url` tag are followed to the PDF. Checked live (Dec 2026): arXiv, DOI links (doi.org), PLOS, MDPI, Nature, Springer, Frontiers.
- **Page ranges**: `"1-3,5,10-"`.
- **Token saver for LLMs**: `maxCharsPerPdf` cuts long documents; `charCount` still tells you the full length.
- **Password-protected PDFs**: pass `password`.

## Pricing: you pay only for PDFs that gave text

| What | Price |
|---|---|
| PDF downloaded and text extracted | **$0.002** |
| Extra pages | free (no per-page fee) |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Download error, 404, timeout, file too large | free |
| Link is not a PDF (HTML page with no PDF link) | free |
| Site answers with a bot check / captcha | free |
| Scanned / image-only PDF with no text layer | free |
| Duplicate URL in the same run | free |

Set a maximum cost per run in Apify and the Actor stops when it is reached.

## Honest limits

- If `pageRange` asks for pages the PDF does not have (e.g. `"50"` on a 14-page file), you get a clear error and the PDF is not charged.
- **No OCR.** Scanned PDFs (pictures of pages) have no text layer; they come back with `ok: false` and are not charged. For scans you need an OCR Actor.
- Text comes out in reading order as stored in the PDF. Multi-column layouts and tables come out as plain lines, not as structured tables.
- Only public URLs. Pages that need a login or block bots cannot be downloaded. Some research sites put every download behind a bot check (seen on bioRxiv, medRxiv, PubMed Central, Europe PMC, PeerJ, eLife): those rows come back with a clear "bot check" error and are not charged. Use a direct PDF link from another source (for example the arXiv copy).
- Default size limit 25 MB per file (up to 100 MB with `maxPdfSizeMb`).

## Input

| Field | What it does |
|---|---|
| `pdfUrls` | List of PDF links. Up to 5,000 per run. Give this or `pdfUrlsText`. |
| `pdfUrlsText` | Same, as text with one URL per line (for pasting by hand). |
| `pageRange` | Pages to read, e.g. `"1-3,5,10-"`. Empty = all. |
| `maxCharsPerPdf` | Cut text after N characters. 0 = no limit (default). |
| `includePages` | Also return text per page. Default false. |
| `onlyOk` | Leave out rows for failed URLs. Default false. |
| `dedupe` | Process each URL once. Default true. |
| `password` | Password for encrypted PDFs. |
| `maxPdfSizeMb`, `timeoutSecs`, `maxConcurrency`, `maxPdfs` | Safety limits (25 MB, 60 s, 4 parallel, 1,000 PDFs). |

Example input:

```json
{
  "pdfUrls": [
    "https://arxiv.org/abs/1706.03762",
    "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf"
  ],
  "pageRange": "1-2",
  "maxCharsPerPdf": 20000
}
```

## Output example

Real output for `https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf` with `"pageRange": "1-2"` (text shortened here):

```json
{
  "inputIndex": 0,
  "url": "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf",
  "resolvedUrl": "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf",
  "ok": true,
  "error": null,
  "pageCount": 14,
  "pagesExtracted": 2,
  "title": null,
  "author": null,
  "subject": null,
  "keywords": null,
  "creator": "TeX",
  "producer": "pdfeTeX-1.21a",
  "createdAt": "2009-04-01T16:39:25.000Z",
  "modifiedAt": null,
  "fileSizeBytes": 1016315,
  "charCount": 11355,
  "wordCount": 1795,
  "truncated": false,
  "text": "Trace-based Just-in-Time Type Specialization for Dynamic\nLanguages\nAndreas Gal ..."
}
```

A failed row looks like this (not charged):

```json
{ "inputIndex": 3, "url": "https://example.com/missing.pdf", "ok": false, "error": "Download failed: HTTP 404", "text": null }
```

## How much does it cost to extract text from PDFs?

You pay $0.002 for each PDF that gave readable text, whatever its page count, plus Apify's start fee of $0.00005 per run (1 GB memory). A 300-page report costs the same $0.002 as a 1-page invoice.

| Example run | PDFs | Cost |
|---|---|---|
| Quick test (prefilled input) | 1 | about $0.002 |
| A folder of reports | 1,000 | $2.00 |
| A research corpus | 10,000 | $20.00 |

Failed downloads, non-PDF links, scanned PDFs without a text layer and duplicates are free. Add `maxTotalChargeUsd` to cap one run.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~pdf-to-text-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"pdfUrls":["https://arxiv.org/abs/1706.03762"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/pdf-to-text-extractor").call(run_input={"pdfUrls": ["https://arxiv.org/abs/1706.03762"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add this Actor as a tool through the Apify MCP server:

`https://mcp.apify.com?tools=dealerstealer/pdf-to-text-extractor`

One-line example call input: `{"pdfUrls": ["https://arxiv.org/abs/1706.03762"], "maxCharsPerPdf": 20000}`

The Actor runs with limited permissions, finishes in seconds for typical PDFs (a 117-page PDF takes about 1.5 s).

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.002 per pdf extracted) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~pdf-to-text-extractor/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"pdfUrls":["https://arxiv.org/abs/1706.03762"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## How it works

The PDF is downloaded and read with pdf.js (Mozilla's open-source PDF engine). Nothing is sent to third-party services and no AI is involved, so the text is exactly what is in the file.

## Responsible use

Use it on documents you are allowed to read and process. The Actor does not bypass logins, paywalls or bot protection.

## FAQ

**Does it do OCR on scanned PDFs?** No. Scanned PDFs without a text layer return a free row with `valid: false`. For images use an OCR actor.

**Can I get only some pages?** Yes, set a page range; you still pay one price per PDF.

**Do arXiv or journal page links work?** Yes. Common paper pages (arXiv abstract pages, pages with a citation PDF link) are followed to the PDF.

**Is the text changed by AI?** No. The text is read with pdf.js exactly as it is in the file.

**Password-protected or login-only PDFs?** Not supported; they fail for free.

## More tools from us
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Image OCR: image to text in 100+ languages](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
