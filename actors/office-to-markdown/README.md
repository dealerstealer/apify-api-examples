# Word, PowerPoint & Excel to Markdown (DOCX, PPTX, XLSX, ODT)

**$2 per 1,000 documents, no per-page fee · failed, unsupported and duplicate files are free · no login, no API key · press Start: the prefilled example converts a Word file and a PowerPoint deck to Markdown in a few seconds.**

Call this when you need the content of Office files that are online as clean Markdown or plain text, for example to feed an LLM, build a RAG index, or search documents. Input: a list of file URLs. Output: one JSON item per file with Markdown (headings, lists, real tables, slide titles and speaker notes, one table per sheet), plus optional plain text and RAG chunks. Cost: **$0.002 per document** ($2 per 1,000), no per-page fee; failed downloads, unsupported or empty files and bad inputs are free.

## What you get for each file

- `markdown`: headings (`#`), lists (`- `), tables (`| a | b |`), bold text
  - **Word (.docx) / OpenDocument text (.odt)**: the document in reading order, tables as Markdown tables
  - **PowerPoint (.pptx) / Impress (.odp)**: `## Slide N: title`, the slide's text as a list, tables as Markdown tables (.pptx), and `> Notes:` with the speaker notes
  - **Excel (.xlsx) / Calc (.ods)**: `## Sheet: name` and a Markdown table per sheet (first row = header)
- `text`: the same as plain text, table cells separated by tabs (`outputFormat: "text"` or `"both"`)
- `chunks` (optional): the Markdown split at headings and paragraphs into pieces of about `chunkSize` characters, each with its `heading`; a long table is cut between rows and its header row is repeated — ready for embeddings
- `format`, `fileName`, `fileSizeBytes`, `slides`, `sheets`, `charCount`, `wordCount`, `truncated`
- `ok` and a plain-English `error` when something went wrong

Every row has the same fields; unknown values are `null`. The format is detected from the file content, so links without a file extension (for example download links) work.

## Pricing: you pay only for files that gave text

| What | Price |
|---|---|
| Document downloaded and converted | **$0.002** |
| Extra pages, slides or sheets | free (no per-page fee) |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Download error, 404, timeout, file too large | free |
| Not an Office file, old .doc/.xls/.ppt, PDF | free |
| Empty document or images only | free |
| Duplicate URL in the same run | free |

Set a maximum cost per run in Apify and the Actor stops before going over it.

## Honest limits

- **Old binary formats** (.doc, .xls, .ppt from Office 97–2003) are not supported. They come back with `ok: false` and are not charged. Save them as .docx / .xlsx / .pptx first.
- **PDF** is not handled here; it returns a clear error and is free. Use a PDF-to-text Actor for PDFs.
- **No OCR.** Text inside pictures (scans, screenshots in slides) is not read. Images are skipped.
- **Excel**: the stored cell values are returned (formula results as last saved by Excel, not recalculated). Dates and times come out readable (`2026-12-24`, `2026-12-24 18:00:00`, `09:30:00`); currencies and percentages come out as plain numbers. Merged cells, colors and charts are not kept. Up to 1,000 rows per sheet by default (`maxRowsPerSheet`, up to 100,000).
- **Word**: footnotes, comments, headers and footers are not included. Text boxes and complex layouts may come out in a simple order.
- **OpenDocument** (.odt/.odp/.ods) support is simpler than for Microsoft formats: headings, paragraphs, lists and tables are kept, but not bold or links.
- Only public URLs. Files behind a login cannot be downloaded. Default size limit 25 MB (up to 100 MB with `maxFileSizeMb`).

## Input

| Field | What it does |
|---|---|
| `fileUrls` | List of links to .docx, .pptx, .xlsx, .odt, .odp, .ods files. Up to 5,000 per run. |
| `fileUrlsText` | Same, as text with one URL per line (for pasting by hand). The two sample files of the form are left out when you use it. |
| `outputFormat` | `markdown` (default), `text` or `both`. |
| `includeNotes` | PowerPoint speaker notes. Default true. |
| `maxRowsPerSheet` | Rows per Excel sheet. Default 1,000. |
| `maxCharsPerFile` | Cut output after N characters. 0 = no limit (default). |
| `chunkSize`, `chunkOverlap` | RAG chunks of about N characters (0 = off, default). |
| `onlyOk` | Leave out rows for failed files. Default false. |
| `dedupe` | Process each URL once. Default true. |
| `maxFileSizeMb`, `timeoutSecs`, `maxConcurrency`, `maxFiles` | Safety limits (25 MB, 60 s, 4 parallel, 1,000 files). |

Example input:

```json
{
  "fileUrls": [
    "https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx",
    "https://raw.githubusercontent.com/mwilliamson/mammoth.js/master/test/test-data/tables.docx"
  ],
  "outputFormat": "markdown",
  "chunkSize": 2000
}
```

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output example

Real output for the two files above (without `chunkSize`):

```json
[
  {
    "inputIndex": 0,
    "url": "https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx",
    "ok": true,
    "error": null,
    "format": "pptx",
    "fileName": "SampleShow.pptx",
    "fileSizeBytes": 39083,
    "slides": 2,
    "sheets": null,
    "charCount": 355,
    "wordCount": 73,
    "truncated": false,
    "markdown": "## Slide 1: Title of the first slide\n\n- Subtitle of the first slide\n- This bit is in italic green\n\n> Notes: I am the notes of the first slide\n\n## Slide 2: This is the second slide\n\n- It has bullet points on it\n- They’re fun, aren’t they?\n- Especially in a different font like Arial Black at 16 point!\n\n> Notes: These are the notes of the 2nd slide THIS LINE IS BOLD",
    "text": null
  },
  {
    "inputIndex": 1,
    "url": "https://raw.githubusercontent.com/mwilliamson/mammoth.js/master/test/test-data/tables.docx",
    "ok": true,
    "error": null,
    "format": "docx",
    "fileName": "tables.docx",
    "fileSizeBytes": 13087,
    "slides": null,
    "sheets": null,
    "charCount": 58,
    "wordCount": 10,
    "truncated": false,
    "markdown": "Above\n\n| Top left | Top right |\n| --- | --- |\n| Bottom left | Bottom right |\n\nBelow",
    "text": null
  }
]
```

A failed file looks like this and is not charged:

```json
{ "inputIndex": 2, "url": "https://example.com/old.xls", "ok": false, "error": "Old binary Office format (.doc/.xls/.ppt) is not supported. Save as .docx/.xlsx/.pptx.", "format": null, "markdown": null, "text": null }
```

## Who uses it
- RAG and LLM developers turning Word, PowerPoint and Excel files into Markdown for indexing
- Knowledge-base and search teams converting document archives that are available by URL
- Automation builders (n8n, Make, Zapier) who need the text of an Office file in a workflow

## How much does it cost to convert Office files to Markdown?

You pay $0.002 per document that gave text, whatever its number of pages, slides or sheets, plus Apify's start fee of $0.00005 per GB of memory, once per run. Failed downloads, old .doc/.xls/.ppt files, PDFs, empty files and duplicate URLs cost nothing.

| Example run | Documents | Cost |
|---|---|---|
| Quick test (prefilled input) | 2 | about $0.004 |
| A team's shared-drive export | 1,000 | $2.00 |
| A knowledge-base migration | 20,000 | $40.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~office-to-markdown/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"fileUrls":["https://raw.githubusercontent.com/apache/poi/trunk/test-data/document/SampleDoc.docx","https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/office-to-markdown").call(run_input={"fileUrls": ["https://raw.githubusercontent.com/apache/poi/trunk/test-data/document/SampleDoc.docx", "https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/office-to-markdown
```

Then ask, for example: *"Convert https://example.com/q3-report.docx to Markdown and summarize the tables."* The agent calls the Actor with:

```json
{ "fileUrls": ["https://example.com/q3-report.docx"], "maxCharsPerFile": 30000 }
```

Tip for agents: use `maxCharsPerFile` to keep long documents inside your context window; `charCount` tells you how long the full document is.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.002 per document converted) plus the start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~office-to-markdown/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"fileUrls":["https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Privacy

Files are downloaded only to convert them during the run and are not stored anywhere except your own run's dataset. Nothing is sent to third-party services — the conversion runs inside the Actor.

## FAQ

**Which formats work?** .docx, .pptx, .xlsx and the OpenDocument formats .odt, .odp, .ods. The format is detected from the file itself, so download links without an extension work.

**Do I pay per page?** No. One document is $0.002 whether it has 1 page or 300 slides.

**What about old .doc / .xls / .ppt or PDF files?** They return a free error row. For PDFs use our PDF to Text Extractor (link below).

**Does it read text inside images?** No, there is no OCR here. For scans and screenshots use our Image OCR Actor.

**Can I get chunks for embeddings?** Yes. Set `chunkSize` (for example 2000) and each row also gets `chunks` with their heading.

## More tools from us
- [PDF to Text Extractor for bulk PDF links](https://apify.com/dealerstealer/pdf-to-text-extractor) – $2 per 1,000 PDFs
- [URL & HTML to Markdown for LLMs](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Image OCR: image to text](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Page Metadata Extractor](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages

## Repository layout

```
.actor/actor.json          Actor name, title, SEO texts, schemas
.actor/input_schema.json   Input form (every field has title, description, editor)
.actor/dataset_schema.json Output fields and dataset views
.actor/output_schema.json  Run output links
.actor/pay_per_event.json  Event "document-extracted" ($0.002)
src/main.js                Input handling, downloads, budget-safe charging
src/core.js                DOCX/PPTX/XLSX/ODF -> Markdown (pure functions)
Dockerfile, package.json   apify/actor-node:20, apify ^3.4.0
```

## Run locally

```bash
npm install -g apify-cli
apify run --input '{"fileUrls":["https://raw.githubusercontent.com/apache/poi/trunk/test-data/slideshow/SampleShow.pptx"]}'
```
