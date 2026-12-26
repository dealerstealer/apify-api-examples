# News Search API & Monitor: 100 keywords in one run, only new articles

**Run it on Apify:** https://apify.com/datatools_lab/google-news-monitor

**Give it keywords and get the matching news articles: headline, outlet, short summary, image, publish time and the direct link to the article.** Schedule it with `onlyNew` and it becomes a news alert feed.

- **Price: $1.50 per 1,000 articles** ($0.0015 per row) plus Apify's $0.00005 start fee per run.
- **Up to 100 keywords in one run.** The actor reads the whole news index once and checks every keyword against it. In a test on December 24, 2026 it read 444,006 articles (one day) in 48 seconds.
- **Pay once per article.** With `oneRowPerArticle` an article that matches several of your keywords is one row, and `matchedQueries` lists all of them.
- **Direct links.** Every `link` opens the outlet's own page. There is no redirect to decode and no extra fee for the real URL.
- **Open data.** It uses the article list of the [GDELT Project](https://www.gdeltproject.org/), which allows commercial use. No login, API key, proxy or browser.

**Good to know before you run it:** new articles usually appear within about an hour, and one run can look back up to 3 days. You get headlines and summaries, not the full text. This actor does not read Google News.

## Who uses it

- PR and brand teams that need an alert when a company or product is in the news.
- Analysts following companies, competitors or a sector.
- Newsletter and content teams that prepare a daily digest.
- AI agents that need fresh, deduplicated news as JSON.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `queries` | list of strings | required | Up to 100 searches. All words must appear. Quotes = exact phrase, `OR` = alternatives, `-word` = exclude. |
| `when` | `1h`, `6h`, `1d`, `3d` | `1d` | How far back to look. |
| `onlyNew` | boolean | `false` | Return only articles not delivered in earlier runs of the same search. |
| `oneRowPerArticle` | boolean | `false` | An article found by several keywords is returned and billed once. |
| `titleOnly` | boolean | `false` | Keep an article only if the keywords are in the headline. |
| `language` | string | `en` | Two-letter code such as `en`, `de`, `es`. Empty = all languages. |
| `sources` | list of strings | empty | Keep only these outlets, for example `reuters.com`. |
| `excludeSources` | list of strings | empty | Leave these outlets out. |
| `skipSyndicated` | boolean | `true` | Return a story once when several outlets run the same headline. |
| `skipOldArticles` | boolean | `true` | Leave out pages published more than 3 days before the index found them. |
| `maxArticlesPerQuery` | integer | `100` | Newest first, up to 5,000 per keyword. Also caps the cost. |

## Example input

```json
{
  "queries": ["openai OR anthropic", "\"interest rate\"", "tesla -stock"],
  "when": "1d",
  "titleOnly": true,
  "onlyNew": true
}
```

## Example output

```json
{
  "valid": true,
  "query": "openai OR anthropic",
  "matchedQueries": ["openai OR anthropic"],
  "title": "OpenAI CEO Sam Altman wants US government to create federal agency to regulate AI systems - SiliconANGLE",
  "source": "SiliconANGLE",
  "domain": "siliconangle.com",
  "language": "en",
  "link": "https://siliconangle.com/2026/12/23/sam-altman-wants-the-us-government-to-create-a-federal-agency-to-regulate-ai-systems/",
  "summary": "OpenAI CEO Sam Altman wants US government to create federal agency to regulate AI systems - SiliconANGLE",
  "image": "https://images.siliconangle.com/blogs.dir/1/files/2026/12/openaisam-scaled.png",
  "publishedAt": "2026-12-23T23:24:15.000Z",
  "indexedAt": "2026-12-24T04:16:00.000Z",
  "guid": "https://siliconangle.com/2026/12/23/sam-altman-wants-the-us-government-to-create-a-federal-agency-to-regulate-ai-systems/"
}
```

If nothing matches, you get one row with `valid: false` and the reason. That row is billed as one row. With `onlyNew`, a check that finds nothing new returns no rows and costs only the start fee.

## News alerts on a schedule

1. Save your input as a task and set `onlyNew` to `true`.
2. Add an Apify schedule, for example every hour with `when: "1d"`. After the first run the actor reads only what the index added since the last check, and you get each article once.
3. Send the results to Slack, email, Google Sheets or a webhook with Apify integrations.

If a run stops at your maximum cost, the articles that did not fit are not marked as delivered. The next run returns them while they are still inside the time window.

## What a run costs

| Run | Articles | Cost |
|---|---|---|
| One keyword, one day | 30 | about $0.05 |
| One keyword checked daily for a month, only new | 600 | about $0.90 |
| 20 keywords, up to 100 articles each | 2,000 | about $3.00 |

## API: curl

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~google-news-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["openai OR anthropic"],"when":"1d"}'
```

## API: Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/google-news-monitor").call(
    run_input={"queries": ["openai OR anthropic"], "when": "1d", "titleOnly": True}
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item.get("publishedAt"), item.get("source"), item.get("title"), item.get("link"))
```

## API: Node.js

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/google-news-monitor').call({
  queries: ['openai OR anthropic', 'nvidia'], when: '1d', onlyNew: true, oneRowPerArticle: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const a of items) console.log(a.publishedAt, a.source, a.title, a.link, a.matchedQueries);
```

## Use with AI agents / MCP

Add this address to Claude, Cursor or another MCP client:
`https://mcp.apify.com/?actors=datatools_lab/google-news-monitor`

Example prompt: "Find today's headlines about our three competitors and summarize what changed, with links."

## Questions

**Can I get the full article text?** Not here. Pass `link` to an article or Markdown extractor.

**Why is an article from another language in my results?** The index detects the language from the page and is sometimes wrong. Use `sources` or `excludeSources` to tighten the list.

**What is `publishedAt` when the outlet states no time?** It is the time the index found the page, so it equals or nearly equals `indexedAt`.

**What happened to the old version?** Until version 0.3 this actor read a Google feed. The input fields `queries`, `when`, `onlyNew` and `language` still work; `7d`, `30d` and `country` do not.

## Data source

News data: [The GDELT Project](https://www.gdeltproject.org/). Article rights stay with the publishers.
