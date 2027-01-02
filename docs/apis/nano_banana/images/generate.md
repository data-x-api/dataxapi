# Nano Banana API

Generate or edit images from a prompt with Nano Banana 3, 2.1, Pro, from 1K to 8K, with reference images, and fetch the original file by job ID. One object a call; from $0.0336 per image, depending on settings. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/nano_banana/images/generate`
- ID: `nano_banana.images.generate`
- Also known as: gemini-3-pro-image, Nano Banana Pro, nano banana 2.1, AI image generator, text to image, image generation
- Price: $0.0336 / image
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one generated file object
- Returns generated file, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=nano_banana.images.generate&params=%7B%22version%22%3A%223%22%2C%22prompt%22%3A%22A+blue+ceramic+cup+on+a+plain+white+table+in+soft+daylight.%22%2C%22size%22%3A%221k%22%7D)
- In Chinese: [Nano Banana 图片生成 API](https://dataxapi.com/zh/apis/nano_banana/images/generate/)

## Turn a product photo into a portrait image · Nano Banana 3 · 1K · 9:16

$0.0336 per image · This sample took about 53 s

Upload one product photo to reframe it as a 9:16 image. You can order just the image.

Run `python3 -m pip install -U "dataxapi>=1.3.3"` and set `DATAXAPI_API_KEY`. Save the code as `portrait.py` and replace the lamp in the prompt with your product. Run `python3 portrait.py` and enter a local JPG, PNG or WebP path (up to 4 MiB). The quote is free. Type BUY only after checking the order total.

Keep `portrait.order`. Rerun in the same directory and account to resume by job ID or, if the first reply was lost, by the saved key. If missing, check the call log before ordering again. Use a fresh directory for a new order. Files save as each is ready. Keep signed links private. Downloads do not extend the 7-day file lifetime.

```python
from pathlib import Path
from uuid import uuid4
from urllib.request import urlopen
from hashlib import sha256
from dataxapi import DataXAPI

dx = DataXAPI()
order = Path("portrait.order")
if order.exists():
    key, *ids = order.read_text().split()
    job_id = ids[0] if ids else dx.jobs.by_key(key)["job_id"]
else:
    photo = Path(input("Image path > ")).expanduser()
    params = {
        "version": "3", "ratio": "9:16",
        "size": "1k",
        "image_urls": [photo],
        "prompt": "Reframe this same mint ceramic lamp with its brass knob as a vertical 9:16 product photograph on a light oak nightstand by a window, soft blue hour lighting, minimal, entire lamp visible, no lettering."
    }
    quote = dx.jobs.quote([{
        "capability": "nano_banana.images.generate", "params": params
    }])
    total = quote["total_max_charge"]
    print("Nano Banana 3 · Order total up to $" + total)
    if input("Type BUY to order > ") != "BUY":
        raise SystemExit
    key = str(uuid4())
    with order.open("x") as out:
        print(key, file=out)
    job = dx.jobs.submit(quote, idempotency_key=key, max_price=total)
    job_id = job["job_id"]
    with order.open("a") as out:
        print(job_id, file=out)

def save(item):
    f = item["file"]
    with urlopen(f["url"], timeout=90) as response:
        data = response.read()
    if sha256(data).hexdigest() != f["sha256"]:
        raise ValueError("Incomplete file. Resume this order.")
    path = Path(f["id"] + "." + f["mime_type"].split("/")[-1])
    path.write_bytes(data)
    print("Saved", path, flush=True)

print("Job", job_id, flush=True)
job = dx.jobs.wait(job_id, on_file=save)
for item in job["items"]:
    if not item.get("file"):
        print(item["request_id"], item.get("file_error") or item["status"])
```

For MCP, replace the placeholder with the reference from `dataxapi upload ./photo.jpg` on the same account or a direct HTTPS image URL. Get a free quote with `describe`. After approval, save the returned `idempotency_key` and run the quoted `call` once. Resume with `read_more` using the job ID as `result_id` or the original `idempotency_key`.

```json
{
  "items": [
    {
      "capability": "nano_banana.images.generate",
      "params": {
        "version": "3",
        "ratio": "9:16",
        "size": "1k",
        "prompt": "Reframe this same mint ceramic lamp with its brass knob as a vertical 9:16 product photograph on a light oak nightstand by a window, soft blue hour lighting, minimal, entire lamp visible, no lettering.",
        "image_urls": [
          "<image_ref>"
        ]
      }
    }
  ]
}
```

## What you get

The first 8 rows of a response recorded 2026-12-19 09:20 UTC.

| Field | Value |
| --- | --- |
| media_type | image |
| version | 3 |
| mime_type | image/jpeg |
| expires_at | 2026-12-26 09:20 UTC |
| bytes | 2,123,975 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 2,048 |
| height | 2,048 |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `version` | text |  | Also accepts nano-banana-3, gemini-nano-banana-3, nano-banana-pro, gemini-3-pro-image, nano banana pro, 2.1, nano-banana-2.1, nano banana 2.1, gemini-nano-banana-2.1. Omit to use 3. Values: `3` (default), `pro`, `2_1`. Example: `3`. |
| `prompt` | text | Yes | Describe the result in up to 4000 characters. Example: `A blue ceramic cup on a plain white table in soft daylight.`. |
| `size` | text |  | Image size. Values: `1k` (default), `2k`, `4k`, `8k`. Example: `1k`. |
| `image_urls` | list of text |  | HTTPS image URLs or uploaded refs. Output defaults to square. Use ratio=9:16 for portrait. Example: `["https://example.org/image.jpg"]`. |
| `ratio` | text |  | Aspect ratio 1:1, 16:9, 9:16, 4:3, 3:4. Example: `1:1`. |

POST the prompt and settings to order. Use repeat for 1 to 20 separately billed items. X-Max-Price caps the total in USD. Orders above the cap hold nothing. Omit it to accept current prices. held is the outstanding hold and max_charge is the most you can pay.

For images set wait_seconds from 0 (default) to 120. Download items[].file.url if ready. Work continues after timeout or disconnect.

GET /v1/jobs/{job_id} for progress. GET each delivered item's result path and download data.item.url. The CLI waits up to 600 seconds by default. To resume with the original key, run dataxapi job --key "$KEY" --wait 600 or replace the order step with dx.jobs.by_key(key) in Python or dx.jobs.byKey(key) in TypeScript.

Save a new Idempotency-Key for each order. If the response is lost, repeat the same request with that key or GET /v1/jobs?idempotency_key=YOUR_KEY. Without a key each request buys a new job. Check the console call log by time and endpoint before sending again.

In MCP, use call with the prompt and settings. Images wait 40 seconds by default (45 maximum). Above $1 total, omitting max_price returns a quote and a call to confirm.

To check the price first, POST /v1/jobs/quote for free. To buy, send only quote_ref with Idempotency-Key and X-Max-Price headers.

Choose a local image in the console or POST file bytes to /v1/reference-images with Content-Type image/jpeg, image/png or image/webp. Limit 4 MiB each, 1,000 images and 2 GiB per account per 24 hours. Use data.ref in image_urls on the same account before quote_before. Images expire after 24 hours. Keep files and form fields within 24 MiB per generation. Data URIs in image_urls allow 3 MiB decoded in total per request. MCP accepts HTTPS links or refs only.

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/jpeg" --data-binary @photo.jpg

With CLI 1.3.2 or later, run dataxapi upload ./photo.jpg and put the printed reference in image_urls.

3 · 1k/2k/4k/8k · 1:1/16:9/9:16/4:3/3:4 · up to 9 reference images · 20 min processing limit

pro · 1k/2k/4k · 1:1/16:9/9:16/4:3/3:4 · up to 9 reference images · 20 min processing limit

2_1 · 1k/2k/4k · 1:1/16:9/9:16/4:3/3:4 · up to 9 reference images · 20 min processing limit

How long does it take? Usually 1 to 2 minutes, or up to 7 minutes at busy times.

Every request to this endpoint is a POST, with its parameters in the JSON body.

`version=pro` and `size=8k` cannot be given together.

`version=2_1` and `size=8k` cannot be given together.

### GET result parameters (query string)

Use these parameters only when reading the result. Omit them from the POST body.

`GET /v1/calls/{request_id}/result?view=full`

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one generated file object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | File ID. | `compact` | Yes |
| `media_type` | text | Media type. Values: `image`, `video`. | `compact` | Yes |
| `version` | text | Selected version. | `compact` | Yes |
| `mime_type` | text | MIME type. | `compact` | Yes |
| `url` | link | Download URL. | `compact` | Yes |
| `expires_at` | time | File expiry. | `compact` | Yes |
| `bytes` | integer | File size in bytes. | `compact` | Yes |
| `sha256` | text | File SHA-256. | `compact` | Yes |
| `width` | integer | Width in pixels. | `compact` | Yes |
| `height` | integer | Height in pixels. | `compact` | Yes |
| `seconds` | number | Duration in seconds, null for images. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 386 B, `standard` 386 B, `full` 386 B (measured on the response recorded 2026-12-19 09:20 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | from $0.0336 per image, depending on settings |
| Invalid parameters, a failure or a timeout | not charged |
| Example settings version=3 size=1k | $0.0336 |
| The most one call can cost | $0.3402 (highest price for one output across all settings) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `run_not_found` | No run under this run ID | No | No |
| 409 | `call_in_progress` | The call under this idempotency key is still running; ask again with the same key shortly | No | With the same idempotency key |
| 409 | `idempotency_conflict` | This idempotency key was used for a different request | No | After a fix |
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | The same Idempotency-Key retrieves the original job. Use a new key only to start a new job after failure. |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
KEY=$(uuidgen) && echo "$KEY" &&
curl "https://api.dataxapi.com/v1/nano_banana/images/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 0.0336" \
  -d '{"version":"3","prompt":"A blue ceramic cup on a plain white table in soft daylight.","size":"1k","wait_seconds":60}'
```

### Python

```python
# pip install -U dataxapi  # 1.3.2+
from uuid import uuid4
from dataxapi import DataXAPI
dx = DataXAPI()  # reads DATAXAPI_API_KEY
key = str(uuid4())
print(key, flush=True)
# To resume, replace generate with: job = dx.jobs.by_key("PASTE_PRINTED_KEY")
job = dx.jobs.generate("nano_banana.images.generate", {"version":"3","prompt":"A blue ceramic cup on a plain white table in soft daylight.","size":"1k","wait_seconds":60},
    options={"idempotency_key": key, "max_price": "0.0336"})
print(job["job_id"], job["held"], job["max_charge"], flush=True)
for item in dx.jobs.wait(job)["items"]:
    if item["status"] == "delivered":
        file = item.get("file") or dx.calls.result(item["request_id"])["data"]["item"]
        print(file["url"])
    else:
        print(item["request_id"], item.get("next_step") or item.get("error"))
```

### TypeScript

```typescript
// npm i @dataxapi/sdk@^1.3.2
import { DataXAPI } from "@dataxapi/sdk";
const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const key = crypto.randomUUID();
console.log(key);
// To resume, replace generate with: const job = await dx.jobs.byKey("PASTE_PRINTED_KEY");
const job = await dx.jobs.generate("nano_banana.images.generate", {"version":"3","prompt":"A blue ceramic cup on a plain white table in soft daylight.","size":"1k","wait_seconds":60},
  { idempotencyKey: key, maxPrice: "0.0336" });
console.log(job.job_id, job.held, job.max_charge);
for (const item of (await dx.jobs.wait(job)).items) {
  if (item.status !== "delivered") {
    console.error(item.request_id, "next_step" in item ? item.next_step : item.error);
  } else if (item.file) {
    console.log(item.file.url);
  } else {
    const { data } = await dx.calls.result(item.request_id);
    if ("item" in data) console.log(data.item?.url);
  }
}
```

### CLI

```bash
KEY=$(uuidgen) && echo "$KEY" &&
dataxapi call nano_banana.images.generate version=3 'prompt=A blue ceramic cup on a plain white table in soft daylight.' size=1k --direct --idempotency-key "$KEY" --max-price 0.0336
```

### MCP

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DATAXAPI_API_KEY}"
      }
    }
  }
}
```

Add this to your MCP client, then ask your agent to call `nano_banana.images.generate`. Send prompt, settings and a fresh idempotency_key with call. max_price caps the total. Use read_more with the job ID for links, or describe with items to check prices before ordering.

### Quote and order the form settings automatically (new order on every run)

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"nano_banana.images.generate","params":{"version":"3","prompt":"A blue ceramic cup on a plain white table in soft daylight.","size":"1k"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/nano_banana/images/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.0336" \
  -d "{\"quote_ref\":\"$QUOTE_REF\"}" | jq -r .data.job_id)

# 3. Read the job every 5 seconds until it is done
while :; do
  JOB=$(curl -s "https://api.dataxapi.com/v1/jobs/$JOB_ID" \
    -H "Authorization: Bearer $DATAXAPI_API_KEY")
  case $(printf '%s' "$JOB" | jq -r .data.status) in queued|running) sleep 5 ;; *) break ;; esac
done

# 4. Read the result by the item's request_id: it is in data.item
REQUEST_ID=$(printf '%s' "$JOB" | jq -r '.data.items[0].request_id')
curl "https://api.dataxapi.com/v1/calls/$REQUEST_ID/result" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## Responses

### 200

From a response recorded 2026-12-19 09:20 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 733 B in the standard view (733 B compact, 733 B full).

```jsonc
{
  "code": "ok",
  "request_id": "a8a4fd4a-e025-451d-84a4-84857c9bac84",
  "data": {
    "item": {
      "id": "1787699302668926",
      "media_type": "image",
      "version": "3",
      "mime_type": "image/jpeg",
      "url": "https://www.dataxapi.com/examples/1787699302668926",
      "expires_at": "2026-12-26T09:20:05.038Z",
      "bytes": 2123975,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 2048,
      "height": 2048
    }
  },
  "warnings": [],
  "meta": {
    "capability": "nano_banana.images.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T09:20:05.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "seconds": "capability" },
    "billing": {
      "amount": "0.0336",
      "currency": "USD",
      "balance_after": "9.9664"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "12d4a5e2-7fec-466a-a604-00a92c64d1d5",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["prompt is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "2c804fd2-cf57-44d7-af54-99623d5c4b18",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0336",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0336). Top up at top_up_url: $10 at least, about 297 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0336）。到 top_up_url 充值：最低 $10，按这次的价格约够 297 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "8f69a1d7-8c0f-4cb2-9893-45ad0cde00b5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/nano_banana/images/generate.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `nano_banana.images.generate`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/nano_banana/images/generate.md and help me use the DataXAPI endpoint nano_banana.images.generate (Nano Banana API).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fnano_banana%2Fimages%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20nano_banana.images.generate%20%28Nano%20Banana%20API%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fnano_banana%2Fimages%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20nano_banana.images.generate%20%28Nano%20Banana%20API%29.)

## Related

Part of DataXAPI's AI images and video data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate.

The same thing on other platforms: [GPT Image API](https://dataxapi.com/apis/gpt_image/images/generate/), [Seedream API](https://dataxapi.com/apis/seedream/images/generate/)

More AI images and video data on other platforms: [Seedance API](https://dataxapi.com/apis/seedance/videos/generate/), [Wan video API](https://dataxapi.com/apis/wan/videos/generate/), [Hailuo video API](https://dataxapi.com/apis/hailuo/videos/generate/), [MAGI-2 video API](https://dataxapi.com/apis/magi/videos/generate/), [Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate/), [PixVerse API](https://dataxapi.com/apis/pixverse/videos/generate/), [Kling API](https://dataxapi.com/apis/kling/videos/generate/)

How-to guides and answers: [Turn a product link into a listing image and a 9:16 video](https://dataxapi.com/guides/product-link-to-vertical-video/), [Turn a viral transcript into your own script and vertical video](https://dataxapi.com/guides/viral-transcript-to-your-own-video/), [GPT Image, Nano Banana and Seedream API: price per image](https://dataxapi.com/answers/gpt-image-nano-banana-seedream-api-prices/), [One API for image and video generation models](https://dataxapi.com/answers/one-api-for-image-and-video-generation-models/)

Related: [AI images and video data](https://dataxapi.com/categories/ai-generation/), [The generated file object's fields](https://dataxapi.com/docs/objects/generation/)

## Questions

### How much does the Nano Banana API cost?

from $0.0336 per image, depending on settings. One output with the example settings costs $0.0336.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/nano_banana/images/generate/)
