# PDF to Text & Markdown Extractor: page-cited chunks for RAG

**Run it on Apify:** https://apify.com/dealerstealer/pdf-to-text-extractor

[![pdf-to-text-extractor actor](https://apify.com/actor-badge?actor=dealerstealer/pdf-to-text-extractor)](https://apify.com/dealerstealer/pdf-to-text-extractor)

**Give it PDF links, get clean text, Markdown, or ready-made chunks that know their page number and heading. $2 per 1,000 PDFs, one price per PDF whatever its length. Failed downloads, scanned PDFs without text and duplicates are free.**

One JSON row per PDF: the text or Markdown, page count, title, author and dates. No login, no API key of your own. Press Start and the prefilled paper is extracted in seconds.

## Three ways to get the content

| You want | Set | You get |
|---|---|---|
| Plain text | nothing (default) | `text`: all words in the order stored in the PDF |
| Markdown for an LLM | `"outputFormat": "markdown"` | `markdown`: `#` headings from font sizes, joined paragraphs, bullet lists, words split at line ends repaired |
| Chunks for a vector database | `"chunkSize": 1000` | `chunks`: pieces of at most 1,000 characters, each with `pageStart`, `pageEnd` and `heading` |

All three cost the same. With chunks your RAG answer can cite the page: "see page 7, section 4.1".

## Who uses it

- **RAG and search builders**: load reports, manuals and papers into a vector database with page citations.
- **Researchers**: turn a list of arXiv, DOI or journal links into text.
- **Legal and compliance teams**: EU regulations, directives and judgments from EUR-Lex links, in the language of the link.
- **Data teams**: pull text and metadata from thousands of public PDFs, such as filings, forms and price lists.
- **Teams with a spreadsheet**: a Google Sheet or CSV of reports in, the text of each one out, still tied to your own ID or company name.
- **AI agents**: read one PDF by link, with `maxCharsPerPdf` to save tokens.

## What you get for each PDF

- `text`, `markdown`, `chunks`: as chosen above
- `pageCount`, `pagesExtracted`, `charCount`, `wordCount`
- `formFields`: values typed into a fillable form, as `{page, name, value}` (empty fields are left out)
- `pagesWithoutText`: how many pages are scanned images or blank, so you know when a mixed PDF is incomplete
- metadata: `title`, `author`, `subject`, `keywords`, `creator`, `producer`, `createdAt`, `modifiedAt` (ISO dates)
- optional `pages`: plain text of every page separately
- `ok` and a plain-English `error` when something went wrong

Handy extras:

- **A list from a Google Sheet, CSV, JSON or another run's dataset**: give `csvUrl` or `datasetId`. The column with the PDF links is found by itself, and `keepColumns` copies your own columns into `source`. DOIs in a column work too.
- **Running headers, footers and page numbers are left out** of Markdown and chunks (switch off with `removeHeadersFooters: false`). The plain `text` is never changed.
- **arXiv links work as-is**: `https://arxiv.org/abs/1706.03762` is turned into the PDF link.
- **EU law links from EUR-Lex** (`CELEX`, `OJ` and `eli` addresses, any of the 24 languages) are read from the official EU Publications Office, because EUR-Lex itself does not give the file to programs. Checked live (Dec 2026): GDPR in English and German, the AI Act, a Court of Justice judgment. A document stored as several files returns the first one, with links to the others in `note`.
- **Paper landing pages** that carry a standard `citation_pdf_url` tag are followed to the PDF. Checked live (Dec 2026): arXiv, Hugging Face paper pages, DOI links (doi.org), PLOS, MDPI, Nature, Springer, Frontiers, NeurIPS.
- **Pages that show a PDF in a viewer** are followed to that file. If a page only links to PDFs, the free error row lists the links, so you can pick one.
- **Chinese, Japanese and Korean PDFs** work, also when the fonts are not embedded in the file.
- **GitHub file pages** (`github.com/.../blob/...pdf`) are turned into the file itself.
- **Page ranges**: `"1-3,5,10-"`. **Password-protected PDFs**: pass `password`.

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
| Scan whose only text is a stamp repeated on every page | free |
| PDF whose fonts give mostly unreadable characters | free |
| Dynamic XFA form that only holds a "Please wait..." page | free |
| One-page PDF with fewer than 20 characters of text (the text is returned, with a `note`) | free |
| The same file twice in one run (also as an arXiv page and its PDF, or a DOI and its PDF) | free |
| PDFs already returned when Apify restarts a run | free, never charged twice |

Set a maximum cost per run in Apify and the Actor stops when it is reached.

## Honest limits

- If `pageRange` asks for pages the PDF does not have (e.g. `"50"` on a 14-page file), you get a clear error and the PDF is not charged.
- **No OCR.** Scanned PDFs (pictures of pages) have no text layer; they come back with `ok: false` and are not charged. For scans you need an OCR Actor.
- Text comes out in the order stored in the PDF. Tables come out as plain lines, not as structured tables.
- Markdown headings are worked out from font size, font and numbering. A PDF that uses one font for everything gives paragraphs without headings, and a decorated layout can give a heading too many.
- One dataset row can hold about 9 MB. For a huge document the Actor leaves out the extra forms first and explains it in `note`; use `pageRange` to read it in parts.
- Only public URLs. Pages that need a login or block bots cannot be downloaded. Some research sites put every download behind a bot check (seen on bioRxiv, medRxiv, PubMed Central, Europe PMC, PeerJ, eLife): those rows come back with a clear "bot check" error and are not charged. Use a direct PDF link from another source (for example the arXiv copy).
- Default size limit 25 MB per file (up to 100 MB with `maxPdfSizeMb`).

## Input

| Field | What it does |
|---|---|
| `pdfUrls` | List of PDF links. Up to 5,000 per run. Or use one of the next three. |
| `pdfUrlsText` | Same, as text with one URL per line (for pasting by hand). |
| `csvUrl` | Public link to a Google Sheet, CSV, TSV, TXT, JSON or JSONL file with PDF links, up to 25 MB. |
| `datasetId` | Another run's dataset with PDF links. |
| `urlField` | Column or field with the link. Empty = found by itself. |
| `keepColumns` | Columns of the file or dataset copied into `source`. `["*"]` = all simple ones. |
| `pageRange` | Pages to read, e.g. `"1-3,5,10-"`. Empty = all. |
| `maxCharsPerPdf` | Cut text and Markdown after N characters, skip chunks beyond it. 0 = no limit (default). |
| `outputFormat` | `text` (default), `markdown` or `both`. |
| `chunkSize` | Chunks of at most N characters with page numbers and headings. 0 = off (default), smallest 200. |
| `chunkOverlap` | Characters repeated from the previous chunk. Default 0. |
| `removeHeadersFooters` | Leave running headers, footers and page numbers out of Markdown and chunks. Default true. |
| `includePages` | Also return text per page. Default false. |
| `onlyOk` | Leave out rows for failed URLs. Default false. |
| `dedupe` | Process each URL once. Default true. |
| `password` | Password for encrypted PDFs. |
| `maxPdfSizeMb`, `timeoutSecs`, `maxConcurrency`, `maxPdfs` | Safety limits (25 MB, 60 s, 4 parallel, 1,000 PDFs). |

Example input for RAG:

```json
{
  "pdfUrls": [
    "https://arxiv.org/abs/1706.03762",
    "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf"
  ],
  "outputFormat": "markdown",
  "chunkSize": 1000
}
```

Example input for a spreadsheet of annual reports (a public list on GitHub, first 5 rows):

```json
{
  "csvUrl": "https://github.com/patronus-ai/financebench/blob/main/data/financebench_document_information.jsonl",
  "keepColumns": ["company", "doc_period"],
  "maxPdfs": 5
}
```

Each row then starts with `"source": {"company": "3M", "doc_period": 2015}`. Rows without a link are skipped. If the same PDF is in the list twice, it is read and charged once and only the first row comes back; set `dedupe` to `false` to get both.

## Output example

Real output for the second link above (Markdown and chunk texts shortened, one chunk of 112 shown):

```json
{
  "inputIndex": 1,
  "url": "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf",
  "resolvedUrl": "https://raw.githubusercontent.com/mozilla/pdf.js/master/test/pdfs/tracemonkey.pdf",
  "ok": true,
  "error": null,
  "pageCount": 14,
  "pagesExtracted": 14,
  "pagesWithoutText": 0,
  "title": null,
  "author": null,
  "subject": null,
  "keywords": null,
  "creator": "TeX",
  "producer": "pdfeTeX-1.21a",
  "createdAt": "2009-04-01T16:39:25.000Z",
  "modifiedAt": null,
  "fileSizeBytes": 1016315,
  "charCount": 82817,
  "wordCount": 13409,
  "truncated": false,
  "note": null,
  "text": null,
  "formFields": null,
  "markdown": "# Trace-based Just-in-Time Type Specialization for Dynamic Languages\n\n ...",
  "chunks": [
    {
      "index": 24,
      "pageStart": 4,
      "pageEnd": 4,
      "heading": "3. Trace Trees",
      "charCount": 843,
      "text": "## 3. Trace Trees\n\nIn this section, we describe traces, trace trees, and how they are formed at run time. Although our techniques  ..."
    }
  ]
}
```

A failed row looks like this (not charged):

```json
{ "inputIndex": 3, "url": "https://example.com/missing.pdf", "ok": false, "error": "Download failed: HTTP 404", "text": null }
```

## How much does it cost to extract text from PDFs?

You pay $0.002 for each PDF that gave readable text, whatever its page count, plus Apify's standard start event of $0.00005 per run (1 GB memory). A 300-page report costs the same $0.002 as a 1-page invoice.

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
  -d '{"pdfUrls":["https://arxiv.org/abs/1706.03762"],"outputFormat":"markdown","chunkSize":1000}'
```

Python (`pip install "apify-client>=3"`), one record per chunk, ready for a vector database:

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/pdf-to-text-extractor").call(run_input={
    "pdfUrls": ["https://arxiv.org/abs/1706.03762"],
    "chunkSize": 1000,
})
for pdf in client.dataset(run.default_dataset_id).iterate_items():
    for c in pdf.get("chunks") or []:
        print(pdf["url"], "page", c["pageStart"], c["heading"], c["text"][:80])
```

Node.js (`npm install apify-client`):

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/pdf-to-text-extractor').call({
  pdfUrls: ['https://arxiv.org/abs/1706.03762'],
  outputFormat: 'markdown',
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items[0].markdown);
```

## Use with AI agents (MCP)

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

Add this Actor as a tool through the Apify MCP server:

`https://mcp.apify.com?tools=dealerstealer/pdf-to-text-extractor`

One-line example call input: `{"pdfUrls": ["https://arxiv.org/abs/1706.03762"], "outputFormat": "markdown", "maxCharsPerPdf": 20000}`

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

The PDF is downloaded and read with pdf.js (Mozilla's open-source PDF engine). Nothing is sent to third-party services and no AI is involved, so nothing is invented or rewritten.

## Responsible use

Use it on documents you are allowed to read and process. The Actor does not bypass logins, paywalls or bot protection.

## FAQ

**Can I upload a spreadsheet?** Give its public link in `csvUrl`: a Google Sheet shared as "Anyone with the link", or a CSV on Dropbox or GitHub. Excel files must be saved as CSV first.

**Does it do OCR on scanned PDFs?** No. Scanned PDFs without a text layer return a free row with `ok: false`. For images use an OCR actor.

**Can I get only some pages?** Yes, set a page range; you still pay one price per PDF.

**Do arXiv, journal or EUR-Lex page links work?** Yes. Common paper pages (arXiv abstract pages, pages with a citation PDF link) and EU law pages are followed to the PDF.

**Is the text changed by AI?** No. The text is read with pdf.js from the file. Markdown and chunks are built from the same words by fixed rules.

**Do the chunks overlap?** Only if you set `chunkOverlap`. A heading always stays with the text below it when both fit in one chunk.

**Password-protected PDFs?** Yes, if you pass the `password`. PDFs behind a login page are not supported and fail for free.

## More tools from us
- [URL & HTML to Markdown for LLMs and RAG](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Image OCR: image to text in 100+ languages](https://apify.com/dealerstealer/image-ocr-text-extractor) – $0.90 per 1,000 images
- [Website Screenshot API & HTML to Image](https://apify.com/dealerstealer/website-screenshot-html-to-image) – $0.50 per 1,000
- [Greenhouse, Lever & Ashby jobs scraper](https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs)
- [VIN report: specs, recalls, complaints (NHTSA)](https://apify.com/dealerstealer/vin-report-specs-recalls-complaints-nhtsa)
