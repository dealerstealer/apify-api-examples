# Academic Papers Search API (Google Scholar alternative): citations, BibTeX, free PDFs

Search 250M+ scholarly papers by topic or DOI and get clean JSON: title, authors, venue, year, citation count, citations per year, abstract, open-access PDF link, a ready APA citation and a BibTeX entry.

- **Run it on Apify:** https://apify.com/dealerstealer/hail-storm-history-by-address-and-date-noaa
- **Price:** $0.49 per 1,000 papers ($0.00049 per paper). Errors, unknown DOIs and empty searches are free.
- **Source:** official [OpenAlex](https://openalex.org) open data (CC0). No Google scraping, no CAPTCHA, no proxy.

## Who uses it

- **Researchers and students** building a literature review: "most cited papers on X since 2020, with BibTeX".
- **AI agents and RAG pipelines** that need real, citable sources with DOIs instead of invented references.
- **Analysts, grant writers and R&D teams** tracking what is published and cited in a field.
- **Developers** who need a stable Google Scholar alternative API with no blocking.

## Input

| Field | Type | What it does |
|---|---|---|
| `queries` | list of strings | Topics or phrases to search. Example: `"retrieval augmented generation"`. |
| `dois` | list of strings | Optional DOIs to look up (`10.xxxx/...` or `https://doi.org/...`). |
| `searchIn` | select | `title_and_abstract` (default, most relevant), `title`, or `fulltext` (widest). |
| `maxResultsPerQuery` | integer | Max papers per query (default 50, max 2,000). |
| `sortBy` | select | `relevance` (best match), `citations` (most cited first), `newest`, `oldest`. |
| `fromYear` / `toYear` | integer | Publication year range. |
| `minCitations` | integer | Only papers cited at least N times. |
| `openAccessOnly` | boolean | Only papers with a free legal copy. |
| `workType` | select | `any`, `article`, `review`, `preprint`, `book-chapter`, `book`, `dataset`, `dissertation`, `letter`, `editorial`, `report`. |
| `includeAbstract` | boolean | Add the plain-text abstract (default on). |
| `openAlexApiKey` | string (secret) | Optional free OpenAlex key for very large runs. Not needed for normal use. |

### Example input

```json
{
  "queries": ["retrieval augmented generation"],
  "sortBy": "citations",
  "fromYear": 2023,
  "minCitations": 10,
  "openAccessOnly": true,
  "maxResultsPerQuery": 100
}
```

## Output

One row per paper:

```json
{
  "valid": true,
  "query": "crispr gene editing",
  "title": "Resources for the design of CRISPR gene editing experiments",
  "year": 2015,
  "type": "review",
  "authors": ["Daniel B. Graham", "David E. Root"],
  "firstAuthor": "Daniel B. Graham",
  "institutions": ["Broad Institute", "Harvard University"],
  "venue": "Genome biology",
  "publisher": "BioMed Central",
  "volume": "16",
  "issue": "1",
  "pages": "260",
  "citedByCount": 127,
  "citationsPerYear": 10.6,
  "isOpenAccess": true,
  "oaStatus": "gold",
  "pdfUrl": "https://genomebiology.biomedcentral.com/track/pdf/10.1186/s13059-015-0823-x",
  "doi": "10.1186/s13059-015-0823-x",
  "doiUrl": "https://doi.org/10.1186/s13059-015-0823-x",
  "openAlexId": "W2174849886",
  "abstract": "CRISPR-based approaches have quickly become a favored method to perturb genes ...",
  "citationApa": "Graham, D. B., & Root, D. E. (2015). Resources for the design of CRISPR gene editing experiments. Genome biology, 16(1), 260. https://doi.org/10.1186/s13059-015-0823-x",
  "bibtex": "@article{graham2015resources,\n  title = {Resources for the design of CRISPR gene editing experiments},\n  author = {Graham, Daniel B. and Root, David E.},\n  journal = {Genome biology},\n  year = {2015}, ...\n}"
}
```

Other fields: `publicationDate`, `language`, `authorCount`, `countries`, `issn`, `openAccessUrl`, `landingPageUrl`, `license`, `openAlexUrl`, `topic`, `field`, `keywords`.

If a query finds nothing, a DOI is unknown or the source is busy, you get a free row `{"valid": false, "query": "...", "error": "..."}` explaining why.

## Run it from code

**curl** (replace `YOUR_APIFY_TOKEN`):

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~hail-storm-history-by-address-and-date-noaa/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["retrieval augmented generation"],"sortBy":"citations","maxResultsPerQuery":20}'
```

**Python**:

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/hail-storm-history-by-address-and-date-noaa").call(run_input={
    "queries": ["retrieval augmented generation"],
    "sortBy": "citations",
    "fromYear": 2023,
    "maxResultsPerQuery": 50,
})
for paper in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(paper.get("citedByCount"), paper.get("title"), paper.get("doiUrl"))
```

**Node.js**:

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/hail-storm-history-by-address-and-date-noaa').call({
    queries: ['retrieval augmented generation'],
    sortBy: 'citations',
    fromYear: 2023,
    maxResultsPerQuery: 50,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items) console.log(p.citedByCount, p.title, p.doiUrl);
```

## Use with AI agents / MCP

Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/hail-storm-history-by-address-and-date-noaa
```

Then ask: *"Find the 20 most cited open-access papers on retrieval augmented generation since 2023 and give me BibTeX."* The agent gets real papers with DOIs, so every reference can be checked.

## Pricing

- **$0.49 per 1,000 papers** returned ($0.00049 per paper).
- 100 papers cost about $0.05. A 500-paper literature scan costs about $0.25.
- No charge for errors, unknown DOIs or empty searches. Apify platform usage is billed by Apify as usual.

## FAQ

**Why does the Apify address mention hail?** This actor used to be a hail history tool and was rebuilt as a papers search; the store address stayed the same. The pricing box may still say "Location checked": each such event is one paper returned, at $0.00049.


**Is this Google Scholar data?** No. It uses OpenAlex, an open catalog of 250M+ works built from Crossref, PubMed, arXiv, institutional repositories and more. Coverage is close to Google Scholar for journals and preprints, and the data is open (CC0), so runs are never blocked.

**Why are citation counts different from Google Scholar?** Each index counts citations from its own set of sources. OpenAlex counts are usually a bit lower than Google Scholar and close to Scopus.

**Can I get the full text?** The actor returns `pdfUrl` / `openAccessUrl` when a free legal copy exists. Combine with a PDF-to-text actor if you need the text.

**Do I need an API key?** No. For very large daily volumes you can add your own free OpenAlex key in `openAlexApiKey`.
