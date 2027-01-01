# n8n workflow templates (import in 1 click)

Ready n8n workflows that call these Apify actors with a plain HTTP Request node. No community node needed.

| Workflow | What it does | Cost |
|---|---|---|
| [lead-list-cleanup.json](lead-list-cleanup.json) | CSV of leads → every email checked (MX, disposable, typos, role) and every phone validated (E.164, country, line type) → rows with an `import_ok` flag before HubSpot / Pipedrive / Sheets | ≈ $0.70 per 1,000 leads |
| [web-pages-to-markdown-kb.json](web-pages-to-markdown-kb.json) | Every morning: list of URLs → clean Markdown (main content only) → chunks for RAG / AI agent knowledge base | $0.30 per 1,000 pages |
| [pdf-to-rag-chunks.json](pdf-to-rag-chunks.json) | PDF links → text with title/author/pages → overlapping chunks for a vector store | $2 per 1,000 PDFs |
| [website-and-pdf-kb-sync.json](website-and-pdf-kb-sync.json) | Daily: web pages + every PDF they link to → one PGVector knowledge base. Notices a PDF replaced at the same address | $0.0003 per page, $0.002 per new or changed PDF |

## Import

1. Open the JSON file above → *Raw* → copy everything.
2. In n8n: new workflow → paste (Ctrl+V) on the canvas. Or *⋯ → Import from URL* with the raw link.
3. Create a **Header Auth** credential once: Name `Authorization`, Value `Bearer YOUR_APIFY_TOKEN` (Apify Console → Settings → API & Integrations). Select it in each HTTP Request node.
4. Fill the **Settings** node and run.

The Apify free plan includes $5 of monthly credit, which covers thousands of rows with these actors. Errors, duplicates and invalid inputs are free.

Raw import links:
- https://raw.githubusercontent.com/dealerstealer/apify-api-examples/main/n8n/lead-list-cleanup.json
- https://raw.githubusercontent.com/dealerstealer/apify-api-examples/main/n8n/web-pages-to-markdown-kb.json
- https://raw.githubusercontent.com/dealerstealer/apify-api-examples/main/n8n/pdf-to-rag-chunks.json
- https://raw.githubusercontent.com/dealerstealer/apify-api-examples/main/n8n/website-and-pdf-kb-sync.json
