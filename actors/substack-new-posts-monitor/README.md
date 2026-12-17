# Substack New Posts Monitor (Apify actor)

Watch a list of Substack newsletters and get **only the posts you have not seen yet** as JSON: title, subtitle, author, date, link, free/paid flag, word count, reading time and the full plain text of free posts. Reads each newsletter's public RSS feed - no login, no API key, no proxy.

**Run it here:** https://apify.com/datatools_lab/substack-new-posts-monitor

**Price:** $0.29 per 1,000 posts ($0.00029 per post). Already-seen posts, newsletters that are not found and errors are free.

## Who uses it
- Teams that want a daily digest of new posts from newsletters they follow (Slack, email, Notion)
- Analysts tracking competitors' and industry newsletters
- Developers feeding fresh long-form text to LLM summaries, RAG and agents

## Input
| Field | Type | Default | Notes |
|---|---|---|---|
| `publications` | array of strings | required | `astralcodexten`, `name.substack.com` or a custom domain / URL |
| `onlyNew` | boolean | `true` | Later runs return only posts not returned before |
| `maxPostsPerPublication` | integer | `20` | 1-20 (the public feed holds about 20 posts) |
| `sinceDays` | integer | `0` | Only posts from the last N days, 0 = no limit |
| `includeContent` | boolean | `true` | Add post body as plain text |
| `freeOnly` | boolean | `false` | Skip paid posts |

## Output (one row per post)
```json
{
  "publication": "www.lennysnewsletter.com",
  "title": "Example post title",
  "url": "https://www.lennysnewsletter.com/p/example-post",
  "author": "Author Name",
  "publishedAt": "2026-12-14T13:03:11.000Z",
  "isPaid": false,
  "wordCount": 2150,
  "readingMinutes": 9,
  "text": "Full plain text of the post...",
  "textIsFull": true,
  "isNew": true
}
```
Paid posts return only the public preview (`textIsFull: false`).

## curl
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~substack-new-posts-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"publications":["https://www.lennysnewsletter.com"],"onlyNew":false,"maxPostsPerPublication":5}'
```

## Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/substack-new-posts-monitor").call(
    run_input={"publications": ["https://www.lennysnewsletter.com", "https://newsletter.pragmaticengineer.com"], "onlyNew": True}
)
for post in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(post["publishedAt"], post["title"], post["url"])
```

## Node.js
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/substack-new-posts-monitor').call({
  publications: ['https://www.lennysnewsletter.com'],
  onlyNew: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const post of items) console.log(post.publishedAt, post.title, post.url);
```

## Daily digest in 3 steps
1. Open the actor on Apify and add your newsletters.
2. Keep `onlyNew` on and create a daily schedule.
3. Send the dataset to Slack, email or a webhook with an Apify integration - each run holds only new posts.

## Use with AI agents (MCP)
Add `datatools_lab/substack-new-posts-monitor` as a tool in the Apify MCP server (`https://mcp.apify.com`).

## Limits
Latest ~20 posts per newsletter (it is a monitor, not an archive downloader); no comments or Notes; paid posts are preview-only.
