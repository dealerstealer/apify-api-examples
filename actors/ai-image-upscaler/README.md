# AI Image Upscaler API: Real-ESRGAN 2x/4x, Bulk, from $0.006

AI image upscaler. Image URLs → sharper images upscaled 1.5x-4x with Real-ESRGAN (photo or anime model), optional denoise, PNG/JPEG/WebP download links. Bulk input, no API key. From $0.006 per small image (per 0.25 MP of input); failed and duplicate images are free.

**Run it on Apify:** https://apify.com/dealerstealer/ai-image-upscaler

## Price
**$6 per 1,000** (Image upscaled (per started 0.25 MP of input): $0.006 each). Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. Pay per result, no subscription.

## Who uses it
- Online sellers making small or compressed product photos larger and sharper
- Designers and print shops enlarging web images and thumbnails
- Illustrators and anime fans upscaling drawings with the anime model

## Input
| Field | Type | Description |
|---|---|---|
| `images` (required) | array | Images to upscale. Each item is a direct link to an image file ("https://example.com/photo.jpg"; JPEG, PNG, WebP, AVIF, GIF first frame, TIFF; max 25 MB file and 2 megapixels, e.g. 1600x1200), a base64 string or data: URL, or an… |
| `model` | string | general (default): photos, product shots, scans, screenshots (Real-ESRGAN realesr-general-x4v3). anime: anime, cartoons, illustrations, line art (realesr-animevideov3, about 2x faster). Same price for both. |
| `scale` | number | How many times bigger: 2, 3 or 4 (any value from 1.5 to 4). The network always upscales 4x; other scales are a high-quality Lanczos downscale of the 4x result. Default 4. |
| `denoise` | string | low: keeps grain and fine texture (best for clean photos). medium (default, the official Real-ESRGAN setting). high: smooths JPEG artifacts and noise strongly (best for small, compressed web images). Ignored by the anime model. |
| `outputFormat` | string | png (default, lossless, keeps transparency), jpg (smallest, transparent areas become white) or webp (small, keeps transparency). |
| `quality` | integer | 1-100, used for jpg and webp only. Default 92 for jpg, 90 for webp. |
| `maxImages` | integer | Safety limit; extra images are ignored (not charged). Default 200, max 2000. You can also set "Max cost per run" in run options: the Actor stops before an image it cannot afford. |

## Quick start
Get a free API token at https://console.apify.com/account/integrations and replace `YOUR_APIFY_TOKEN`.

### curl
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~ai-image-upscaler/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"images":["https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/inputs/0014.jpg"]}'
```

### Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/ai-image-upscaler").call(run_input={"images": ["https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/inputs/0014.jpg"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/ai-image-upscaler').call({"images":["https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/inputs/0014.jpg"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)
Add `https://mcp.apify.com?tools=dealerstealer/ai-image-upscaler` to any MCP client (Claude, Cursor, ChatGPT) and the agent can call this actor as a tool.

## Full documentation
Input details, output fields and limits: https://apify.com/dealerstealer/ai-image-upscaler
