# Google Autocomplete Scraper: Keyword Suggestions from Google, YouTube, Amazon

**What it does:** give it seed keywords, get long-tail keyword ideas from Google, YouTube and Amazon search autocomplete. Each seed is expanded with a-z letters and question words ("how", "what", "best", "vs"...), so one seed gives up to a few hundred real search phrases. Results are deduplicated and come with the seed, source, query and position.

**What it costs:** **$0.30 per 1,000 suggestions** ($0.0003 per unique suggestion) plus Apify's start fee of $0.00005 per run. Duplicates are removed before billing. If a run finds nothing, you get one row with `valid: false` and the reason (billed as one row).

**Source:** public, logged-out autocomplete endpoints. No login, no API key, no browser, no proxy.

## Who uses it
- SEO and content teams: long-tail keywords and article ideas
- YouTube creators: video topics and titles people actually search for
- Amazon sellers: listing and PPC keywords from Amazon's own search box
- AI agents: keyword lists as JSON for content plans and clustering

## Input
| Field | Type | Default | Notes |
|---|---|---|---|
| `keywords` | array of strings | required | Seed keywords, up to 100 |
| `sources` | array: `google`, `youtube`, `amazon` | `["google"]` | Which autocomplete to read. Amazon uses the US store |
| `expand` | `none`, `alphabet`, `questions`, `all` | `alphabet` | `alphabet` = seed + a...z (27 queries per seed), `questions` = how/what/why/... (13), `all` = both (39) |
| `language` | string | `en` | Language code for Google and YouTube, e.g. `en`, `de`, `es` |
| `country` | string | `us` | Country code for Google and YouTube, e.g. `us`, `gb`, `de` |

## Example input
```json
{
  "keywords": ["coffee grinder"],
  "sources": ["google", "youtube"],
  "expand": "all",
  "language": "en",
  "country": "us"
}
```

## Example output
One row per unique suggestion:
```json
{
  "valid": true,
  "keyword": "coffee grinder for espresso",
  "seed": "coffee grinder",
  "source": "google",
  "query": "coffee grinder f",
  "modifier": "f",
  "position": 1,
  "words": 4,
  "language": "en",
  "country": "us"
}
```
`position` is the place in the autocomplete list (1 = top), a rough signal of how popular the phrase is. `modifier` shows which letter or question word produced it.

## How many results to expect
About 10 suggestions per query. With `expand: "alphabet"` one seed and one source gives roughly 150-250 unique keywords (about $0.05-$0.08). With `all` and three sources, up to ~1,000 per seed.

## API: curl
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~keyword-suggest-expander/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["coffee grinder"],"sources":["google"],"expand":"alphabet"}'
```

## API: Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/keyword-suggest-expander").call(
    run_input={"keywords": ["coffee grinder"], "sources": ["google", "youtube"], "expand": "all"}
)
keywords = [r["keyword"] for r in client.dataset(run["defaultDatasetId"]).iterate_items() if r.get("valid")]
print(len(keywords), keywords[:10])
```

## Use with AI agents / MCP
Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com/?actors=datatools_lab/keyword-suggest-expander`
Typical prompt: "Find long-tail keywords for 'coffee grinder' on Google and YouTube and group them by search intent." Stable fields (`keyword`, `source`, `position`) let the agent cluster and rank without extra parsing.

## Pricing
- $0.30 per 1,000 unique suggestions ($0.0003 each)
- Apify start fee: $0.00005 per run
- Duplicates: removed, free
- A run with no results: one `valid: false` row explaining why

## Limits and notes
- Autocomplete shows real searches but no search volume numbers.
- Amazon suggestions use the US Amazon store regardless of `country`.
- Errors per seed and source are saved to the key-value store record `ERRORS`.

## FAQ
**Is this the same as Google Keyword Planner?** No, it returns phrases people type into the search box, not volumes or CPC.
**Can I use other languages?** Yes, set `language` and `country`, e.g. `de` + `de`.
