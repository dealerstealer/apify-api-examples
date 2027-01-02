# News Search API with full article text: 100 keywords in one run

**Run it on Apify:** https://apify.com/datatools_lab/google-news-monitor

**Give it keywords and get the matching news articles: headline, outlet, author, publish time, the direct link and, if you want it, the full article text.** Search the last hour, the last 30 days or your own dates. Schedule it with `onlyNew` and it becomes a news alert feed.

- **Price: $1.50 per 1,000 articles** ($0.0015 per row) plus Apify's start fee ($0.0001 per run). **The full text is included.**
- **Up to 100 keywords in one run.** The actor reads the whole news index once and checks every keyword against it. In a test on December 27, 2026 it read 2,092,749 articles (five days) in 47 seconds.
- **Full text you can use.** Clean paragraphs without menus, with word count and author. In a live test on the same day 370 of 403 articles came with text (22 of them from outlets that mark the article as paid, so the text can be partial).
- **No old stories sold as new.** Some outlets put stories from years ago back into the index with today's date. The actor reads the date in the address and, with full text, on the page itself, and leaves them out free of charge. In a test on December 27, 2026 that removed 11 of 99 articles, some of them from 2017.
- **Your own dates.** Up to 31 days per run, also months back.
- **Direct links.** Every `link` opens the outlet's own page. There is no redirect to decode and no extra fee for the real URL.
- **Pay once per article.** With `oneRowPerArticle` an article that matches several keywords is one row, and `matchedQueries` lists all of them.

**Good to know before you run it:** the source is the open article index of the [GDELT Project](https://www.gdeltproject.org/), not Google News, so the list of articles is different. New articles usually appear within about an hour. No login, API key, proxy or browser.

## Who uses it

- PR and brand teams that need an alert when a company or product is in the news.
- Analysts following companies, competitors or a sector.
- Newsletter and content teams that prepare a daily digest.
- AI and RAG projects that need fresh news text as JSON.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `queries` | list of strings | required | Up to 100 searches, one per line. A comma also starts a new search. See the search words below. |
| `when` | `1h`, `6h`, `1d`, `3d`, `7d`, `14d`, `30d` | `1d` | How far back to look. |
| `dateFrom`, `dateTo` | `YYYY-MM-DD` | empty | Your own period in UTC, up to 31 days per run. |
| `includeFullText` | boolean | `false` | Open each article and add `text`, `wordCount`, `author` and `textStatus`. No extra charge. |
| `onlyNew` | boolean | `false` | Return only articles not delivered in earlier runs of the same search. |
| `oneRowPerArticle` | boolean | `false` | An article found by several keywords is returned and billed once. |
| `titleOnly` | boolean | `false` | Keep an article only if the keywords are in the headline. |
| `language` | string | `en` | Name or code: `English`, `de`, `es`. Several with commas. Empty = all languages. |
| `sources` | list of strings | empty | Keep only these outlets, for example `reuters.com`. |
| `excludeSources` | list of strings | empty | Leave these outlets out. |
| `skipSyndicated` | boolean | `true` | Return a story once when several outlets run the same headline. |
| `skipOldArticles` | boolean | `true` | Leave out pages published more than 3 days before the index found them, and with full text also stories whose own page says they are over 30 days old. |
| `skipListPages` | boolean | `true` | Leave out front pages, tag, category and author pages. |
| `maxArticlesPerQuery` | integer | `100` | Newest first, up to 5,000 per keyword. Also caps the cost. |

### Search words

| You write | You get |
|---|---|
| `tesla recall` | both words, in the headline or the summary |
| `"interest rate"` | the exact phrase |
| `openai OR anthropic`, `(ford OR gm) strike` | any of the words |
| `apple -music` | without that word |
| `intitle:nvidia` | the word must be in the headline |
| `merger site:bbc.com`, `-site:msn.com` | only this outlet, or without it |
| `site:bbc.com` | every indexed article of one outlet |
| `tesla after:2026-12-01 before:2026-12-10` | own dates for one keyword |

Accents do not matter: `beyonce` also finds "Beyoncé". The search looks at the headline and summary, not at the full text.

Field names common in other Actors work too (`keywords`, `query`, `searchTerms`, `maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Example input

```json
{
  "queries": ["openai OR anthropic", "\"interest rate\"", "tesla -stock"],
  "when": "1d",
  "includeFullText": true,
  "onlyNew": true
}
```

## Example output

```json
{
  "valid": true,
  "query": "openai OR anthropic",
  "matchedQueries": ["openai OR anthropic"],
  "title": "OpenAI reveals details on virtual wedding arranged by agents",
  "source": "Philstar.com",
  "domain": "philstar.com",
  "language": "en",
  "link": "https://www.philstar.com/lifestyle/on-the-radar/2026/12/27/2579413/openai-reveals-details-virtual-wedding-arranged-agents",
  "summary": "OpenAI has released a full report containing bizarre details of an experiment it halted after artificial intelligence agents went off-task and staged a virtual wedding.",
  "author": "Agence France-Presse",
  "publishedAt": "2026-12-27T05:16:00.000Z",
  "indexedAt": "2026-12-27T05:16:00.000Z",
  "text": "(the article text, paragraphs separated by empty lines)",
  "wordCount": 523,
  "textStatus": "ok"
}
```

`textStatus` tells you what happened with the text: `ok`, `preview_paywall` (the outlet marks the article as paid, the text can be partial), `paywall`, `blocked_by_site`, `not_allowed_by_robots`, `no_text_found`, `page_error_404` and similar, `timeout`, `site_unreachable`, `not_read_time_limit`. An article without text is still a found article and costs the same.

If nothing matches, you get one row with `valid: false` and the reason. That row is billed as one row. With `onlyNew`, a check that finds nothing new returns no rows and costs only the start fee.

## News alerts on a schedule

1. Save your input as a task and set `onlyNew` to `true`.
2. Add an Apify schedule, for example every hour with `when: "1d"`. After the first run the actor reads only what the index added since the last check, and you get each article once.
3. Send the results to Slack, email, Google Sheets or a webhook with Apify integrations.

If a run stops at your maximum cost or at `maxArticlesPerQuery`, the articles that did not fit are not marked as delivered. The next run returns them while they are still inside the time window.

## What a run costs

| Run | Articles | Cost |
|---|---|---|
| One keyword, one day, with full text | 30 | about $0.05 |
| One keyword checked daily for a month, only new | 600 | about $0.90 |
| 20 keywords, up to 100 articles each | 2,000 | about $3.00 |

## API: curl

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~google-news-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["openai OR anthropic"],"when":"1d","includeFullText":true}'
```

This address waits up to 5 minutes. Start long periods as a normal run and read the dataset when it is done.

## API: Python

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/google-news-monitor").call(
    run_input={"queries": ["openai OR anthropic"], "when": "7d", "includeFullText": True}
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("publishedAt"), item.get("source"), item.get("title"), item.get("wordCount"))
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

Example prompt: "Find today's news about our three competitors, read the articles and summarize what changed, with links."

## Questions

**How long does a run take?** That depends mostly on the period, not on the number of keywords: plan about 10 to 20 seconds per day of news at the default memory of 2 GB. With 4 GB it is faster. If a run gets close to its time limit it stops cleanly, delivers what it found and says how far back it read.

**Why is an article without text?** Some outlets refuse automatic readers, ask for a subscription or do not allow it in robots.txt. The actor respects that and does not try to get around it.

**Why is an article from another language in my results?** The index detects the language from the page and is sometimes wrong. Use `sources` or `excludeSources` to tighten the list.

**What is `publishedAt` when the outlet states no time?** It is the time the index found the page, so it equals or nearly equals `indexedAt`. With full text, a date on the page that is more than 3 days older replaces it.

**Who owns the text?** The publisher. Check that your use is allowed, for example before you publish the text again.

## Data source

News data: [The GDELT Project](https://www.gdeltproject.org/). Article rights stay with the publishers.
