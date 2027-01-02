# Wan video API

Generate video from a prompt or from first and last frames with Alibaba's Wan 3.0, 3.0 Prime, HappyWan or HappyWan Prime, from 480p to 1080p by version, billed by the second. One object a call; from $0.0500 per second, depending on settings. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/wan/videos/generate`
- ID: `wan.videos.generate`
- Also known as: happywan prime, AI video generator, video generation, text to video, image to video
- Price: $0.0500 / second
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one generated file object
- Returns generated file, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=wan.videos.generate&params=%7B%22version%22%3A%223_0%22%2C%22prompt%22%3A%22A+blue+ceramic+cup+on+a+plain+white+table+in+soft+daylight.%22%2C%22resolution%22%3A%22480p%22%2C%22seconds%22%3A%225%22%7D)
- In Chinese: [通义万相视频生成 API](https://dataxapi.com/zh/apis/wan/videos/generate/)

## What you get

The first 8 rows of a response recorded 2026-12-19 18:21 UTC.

| Field | Value |
| --- | --- |
| media_type | video |
| version | 3_0 |
| mime_type | video/mp4 |
| expires_at | 2026-12-26 18:21 UTC |
| bytes | 1,966,317 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 854 |
| height | 480 |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `version` | text | Yes | Also accepts 3.0, wan-3.0, 3.0-prime, wan-3.0-prime, wan-happywan, happywan-prime, wan-happywan-prime, happywan prime. Values: `3_0`, `3_0_prime`, `happywan`, `happywan_prime`. Example: `3_0`. |
| `prompt` | text | Yes | Describe the result in up to 4000 characters. Example: `A blue ceramic cup on a plain white table in soft daylight.`. |
| `resolution` | text |  | Video resolution. Values: `480p`, `720p` (default), `1080p`. Example: `720p`. |
| `image_urls` | list of text |  | HTTPS URLs or uploaded refs for the first or first and last frames (3_0, happywan, happywan_prime). Example: `["https://example.org/image.jpg"]`. |
| `ratio` | text |  | Aspect ratio 16:9, 9:16. Use auto to match a supported first-frame ratio. Omit for 16:9. Example: `16:9`. |
| `seconds` | text |  | Whole seconds as an integer or string, default 5. Example: `5`. |

POST the prompt and settings to order. Use repeat for 1 to 20 separately billed items. X-Max-Price caps the total in USD. Orders above the cap hold nothing. Omit it to accept current prices. held is the outstanding hold and max_charge is the most you can pay.

Videos return a job ID immediately.

GET /v1/jobs/{job_id} for progress. GET each delivered item's result path and download data.item.url. The CLI waits up to 600 seconds by default. To resume with the original key, run dataxapi job --key "$KEY" --wait 600 or replace the order step with dx.jobs.by_key(key) in Python or dx.jobs.byKey(key) in TypeScript.

Save a new Idempotency-Key for each order. If the response is lost, repeat the same request with that key or GET /v1/jobs?idempotency_key=YOUR_KEY. Without a key each request buys a new job. Check the console call log by time and endpoint before sending again.

In MCP, use call with the prompt and settings. Images wait 40 seconds by default (45 maximum). Above $1 total, omitting max_price returns a quote and a call to confirm.

To check the price first, POST /v1/jobs/quote for free. To buy, send only quote_ref with Idempotency-Key and X-Max-Price headers.

Choose a local image in the console or POST file bytes to /v1/reference-images with Content-Type image/jpeg, image/png or image/webp. Limit 4 MiB each, 1,000 images and 2 GiB per account per 24 hours. Use data.ref in image_urls on the same account before quote_before. Images expire after 24 hours. Keep files and form fields within 24 MiB per generation. Data URIs in image_urls allow 3 MiB decoded in total per request. MCP accepts HTTPS links or refs only.

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/jpeg" --data-binary @photo.jpg

With CLI 1.3.2 or later, run dataxapi upload ./photo.jpg and put the printed reference in image_urls.

3_0 · text only 480p/720p/1080p 2–15 s 16:9 · one first frame 480p/720p/1080p 2–30 s 9:16/16:9 · first and last frames 480p/720p/1080p 5–15 s 16:9 · auto matches the first frame, default 16:9 · 32 min processing limit

3_0_prime · 480p/720p/1080p · 16:9/9:16 · 2–15 s · text only · 32 min processing limit

happywan · 480p/720p/1080p · 16:9/9:16 · 4–45 s · optional first or first and last frames · auto matches the first frame, default 16:9 · 32 min processing limit

happywan_prime · 480p/720p/1080p · 16:9/9:16 · 4–45 s · optional first or first and last frames · auto matches the first frame, default 16:9 · 32 min processing limit

How long does it take? Usually 2 to 3 minutes.

Every request to this endpoint is a POST, with its parameters in the JSON body.

`version=3_0_prime` and `image_urls` cannot be given together.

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
| `seconds` | number | Duration in seconds, null for images. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 401 B, `standard` 401 B, `full` 401 B (measured on the response recorded 2026-12-19 18:21 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | from $0.0500 per second, depending on settings |
| Invalid parameters, a failure or a timeout | not charged |
| Example settings version=3_0 resolution=480p seconds=5 | $0.25 |
| The most one call can cost | $12.6 (highest price for one output across all settings) |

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
curl "https://api.dataxapi.com/v1/wan/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 0.25" \
  -d '{"version":"3_0","prompt":"A blue ceramic cup on a plain white table in soft daylight.","resolution":"480p","seconds":"5"}'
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
job = dx.jobs.generate("wan.videos.generate", {"version":"3_0","prompt":"A blue ceramic cup on a plain white table in soft daylight.","resolution":"480p","seconds":"5"},
    options={"idempotency_key": key, "max_price": "0.25"})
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
const job = await dx.jobs.generate("wan.videos.generate", {"version":"3_0","prompt":"A blue ceramic cup on a plain white table in soft daylight.","resolution":"480p","seconds":"5"},
  { idempotencyKey: key, maxPrice: "0.25" });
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
dataxapi call wan.videos.generate version=3_0 'prompt=A blue ceramic cup on a plain white table in soft daylight.' resolution=480p seconds=5 --direct --idempotency-key "$KEY" --max-price 0.25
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

Add this to your MCP client, then ask your agent to call `wan.videos.generate`. Send prompt, settings and a fresh idempotency_key with call. max_price caps the total. Use read_more with the job ID for links, or describe with items to check prices before ordering.

### Check the price before ordering

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"wan.videos.generate","params":{"version":"3_0","prompt":"A blue ceramic cup on a plain white table in soft daylight.","resolution":"480p","seconds":"5"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/wan/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.25" \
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

From a response recorded 2026-12-19 18:21 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 718 B in the standard view (718 B compact, 718 B full).

```jsonc
{
  "code": "ok",
  "request_id": "60a65156-b94e-4984-9558-c0bd042b1810",
  "data": {
    "item": {
      "id": "1316872814243645",
      "media_type": "video",
      "version": "3_0",
      "mime_type": "video/mp4",
      "url": "https://www.dataxapi.com/examples/1316872814243645",
      "expires_at": "2026-12-26T18:21:45.106Z",
      "bytes": 1966317,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 854,
      "height": 480,
      "seconds": 5.039
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wan.videos.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T18:21:45.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.25",
      "currency": "USD",
      "balance_after": "9.75"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "924599a5-550a-4f4f-a82b-f6046eb16057",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "version: 3_0 / 3.0 / wan-3.0, 3_0_prime / 3.0-prime / wan-3.0-prime, happywan / wan-happywan, happywan_prime / happywan-prime / wan-happywan-prime / happywan prime"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "2f963675-b27e-41c3-a403-4816c1a30320",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.25",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.25). Top up at top_up_url: $10 at least, about 40 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.25）。到 top_up_url 充值：最低 $10，按这次的价格约够 40 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "d1f53243-c3a7-46f1-bb09-abeded0a75ff",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/wan/videos/generate.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `wan.videos.generate`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/wan/videos/generate.md and help me use the DataXAPI endpoint wan.videos.generate (Wan video API).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwan%2Fvideos%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wan.videos.generate%20%28Wan%20video%20API%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwan%2Fvideos%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wan.videos.generate%20%28Wan%20video%20API%29.)

## Related

Part of DataXAPI's AI images and video data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate.

The same thing on other platforms: [Seedance API](https://dataxapi.com/apis/seedance/videos/generate/), [Hailuo video API](https://dataxapi.com/apis/hailuo/videos/generate/), [MAGI-2 video API](https://dataxapi.com/apis/magi/videos/generate/), [Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate/), [PixVerse API](https://dataxapi.com/apis/pixverse/videos/generate/), [Kling API](https://dataxapi.com/apis/kling/videos/generate/)

More AI images and video data on other platforms: [GPT Image API](https://dataxapi.com/apis/gpt_image/images/generate/), [Nano Banana API](https://dataxapi.com/apis/nano_banana/images/generate/), [Seedream API](https://dataxapi.com/apis/seedream/images/generate/)

How-to guides and answers: [Kling, Seedance, Wan and Hailuo video API: price per second](https://dataxapi.com/answers/kling-seedance-wan-video-api-price-per-second/), [One API for image and video generation models](https://dataxapi.com/answers/one-api-for-image-and-video-generation-models/)

Related: [AI images and video data](https://dataxapi.com/categories/ai-generation/), [The generated file object's fields](https://dataxapi.com/docs/objects/generation/)

## Questions

### How much does the Wan video API cost?

from $0.0500 per second, depending on settings. One output with the example settings costs $0.25.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/wan/videos/generate/)
