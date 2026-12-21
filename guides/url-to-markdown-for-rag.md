# URL to Markdown for RAG and LLMs: a cheap Jina Reader / Firecrawl alternative

Turn any list of web pages into clean Markdown (or plain text) ready for embeddings, RAG pipelines and LLM prompts. One HTTP call, JSON back, **$0.30 per 1,000 pages**. Failed downloads, non-HTML files, JavaScript-only pages and duplicate URLs are free.

Actor: [URL & HTML to Markdown for LLMs & RAG](https://apify.com/dealerstealer/html-to-markdown)

**Try it free in 30 seconds:** open the actor and press *Start* with an empty input. It converts a sample page so you can see the output before you pay anything.

## What it does

- Keeps only the main content (Mozilla Readability, the Firefox Reader View engine) and drops menus, footers, cookie banners and ads. Pages without an article fall back to the whole body.
- Keeps headings, lists, tables and absolute links, so chunks keep their context.
- Built-in **RAG chunking**: set `chunkSize` (e.g. 2000) and `chunkOverlap` (e.g. 200) and every row also gets `chunks`, split at headings and paragraphs, each with its heading.
- Converts HTML you already have (`html`), or the output of another scraper (`datasetId`), with no second download.
- `maxCharsPerPage` and `keepLinks: false` save LLM tokens.

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://en.wikipedia.org/wiki/Markdown", "https://example.com/"],
    "mode": "article",
    "outputFormat": "markdown",
    "chunkSize": 2000,
    "chunkOverlap": 200
  }'
```

## Python (LangChain / LlamaIndex ready)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/html-to-markdown").call(run_input={
    "urls": ["https://docs.python.org/3/tutorial/index.html"],
    "chunkSize": 2000,
    "chunkOverlap": 200,
})
docs = []
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    for chunk in row.get("chunks", []):
        docs.append({"text": chunk, "source": row.get("url")})
print(len(docs), "chunks ready for embeddings")
```

## n8n (HTTP Request node)

- Method: `POST`
- URL: `https://api.apify.com/v2/acts/dealerstealer~html-to-markdown/run-sync-get-dataset-items`
- Query parameter: `token` = your Apify token
- Body (JSON): `{ "urls": ["{{ $json.url }}"], "chunkSize": 2000 }`

Each output item has the Markdown of one page. Feed it to an Embeddings node or a vector store node. The same body works in Make (HTTP module) and Zapier (Webhooks by Zapier, POST).

## AI agents (MCP)

The actor works with the [Apify MCP server](https://mcp.apify.com), so Claude, Cursor or any MCP client can call it as a tool: "convert these 20 URLs to Markdown and summarize them".

## Price compared

| Tool | Price for 1,000 pages |
|---|---|
| This actor | $0.30, errors and duplicates free |
| Typical hosted reader / crawl APIs | about $1 to $5 on paid plans |

Check current prices on each vendor's site; they change often.

## Limits, honestly

Pages are fetched with a plain HTTP request, no browser. Sites that render content only with JavaScript come back empty (and free). For those, run a browser scraper first and pass its output with `datasetId`.
