# Grok Video 1.5 Lite API

Animate one 720×1280 PNG into a 5-second 720p portrait clip. Audio depends on the model. One object a call; from $0.0300 per second, depending on settings. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/grok/videos/generate`
- ID: `grok.videos.generate`
- Also known as: image to video, Grok Video 1.5 Lite
- Price: $0.0300 / second
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one generated file object
- Returns generated file, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=grok.videos.generate&params=%7B%22version%22%3A%221_5_lite%22%2C%22prompt%22%3A%22A+blue+ceramic+cup+on+a+plain+white+table+in+soft+daylight.%22%2C%22ratio%22%3A%229%3A16%22%2C%22resolution%22%3A%22720p%22%2C%22seconds%22%3A%225%22%7D)
- In Chinese: [Grok Video 1.5 Lite 视频生成 API](https://dataxapi.com/zh/apis/grok/videos/generate/)

## What you get

The first 8 rows of a response recorded 2026-12-29 05:33 UTC.

| Field | Value |
| --- | --- |
| media_type | video |
| version | 1_5_lite |
| mime_type | video/mp4 |
| expires_at | 2027-01-05 05:33 UTC |
| bytes | 1,732,636 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 720 |
| height | 1,280 |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `version` | text |  | Also accepts 1.5-lite, grok-1.5-lite. Omit to use 1_5_lite. Values: `1_5_lite` (default). Example: `1_5_lite`. |
| `prompt` | text | Yes | Describe the result in up to 4000 characters. Example: `A blue ceramic cup on a plain white table in soft daylight.`. |
| `resolution` | text |  | Video resolution. Values: `720p` (default). Example: `720p`. |
| `image_urls` | list of text | Yes | Upload one 720×1280 PNG and use the image reference from this account. Example: `["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"]`. |
| `ratio` | text | Yes | Aspect ratio 9:16. Example: `9:16`. |
| `seconds` | text |  | Whole seconds as an integer or string, default 5. Example: `5`. |

Use one 720×1280 PNG you have permission to use (up to 4 MiB) as the first frame. Choose a local file in the Playground, run dataxapi upload ./photo.png or POST its bytes to /v1/reference-images.

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/png" --data-binary @photo.png

Use an upload reference from this account in the Playground or MCP. Image links are not accepted. HTTP also accepts a PNG data URI, up to 3 MiB decoded per request.

One 5-second 720p portrait clip (9:16) costs $0.15 at $0.03 per second. Replace IMAGE_REF with data.ref. On the same account, POST this to /v1/jobs/quote before quote_before for a free quote.

{"items":[{"capability":"grok.videos.generate","params":{"version":"1_5_lite","image_urls":["IMAGE_REF"],"prompt":"Start on this frame. Push in slowly and keep the background still.","ratio":"9:16","resolution":"720p","seconds":5}}]}

To buy, POST only {"quote_ref":"QUOTE_REF"} with the returned quote reference to /v1/grok/videos/generate. Set X-Max-Price: 0.15 and save a new Idempotency-Key. Posting a prompt and settings directly also places an order.

Save the job_id for this version. Check GET /v1/jobs/{job_id}. If interrupted, resume with GET /v1/jobs?idempotency_key=YOUR_KEY. Once delivered, GET the item’s result path and download data.item.url before expires_at. Use a new key only to pay for a new version.

How long does it take? The example was ready in about 35 seconds. Timing varies.

In the CLI, resume with the original key using dataxapi job --key "$KEY" --wait 600.

In MCP, send the same items to describe for a quote. Use the returned call once to buy. To resume, use only read_more with the original idempotency_key or the job_id as result_id.

1_5_lite · one first frame 720p 5 s 9:16 · 32 min processing limit

Every request to this endpoint is a POST, with its parameters in the JSON body.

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

Typical size of one item: `compact` 419 B, `standard` 419 B, `full` 419 B (measured on the response recorded 2026-12-29 05:33 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | from $0.0300 per second, depending on settings |
| Invalid parameters, a failure or a timeout | not charged |
| Example settings version=1_5_lite resolution=720p seconds=5 | $0.15 |
| The most one call can cost | $0.15 (highest price for one output across all settings) |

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
curl "https://api.dataxapi.com/v1/grok/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 0.15" \
  -d '{"version":"1_5_lite","prompt":"A blue ceramic cup on a plain white table in soft daylight.","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"}'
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
job = dx.jobs.generate("grok.videos.generate", {"version":"1_5_lite","prompt":"A blue ceramic cup on a plain white table in soft daylight.","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"},
    options={"idempotency_key": key, "max_price": "0.15"})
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
const job = await dx.jobs.generate("grok.videos.generate", {"version":"1_5_lite","prompt":"A blue ceramic cup on a plain white table in soft daylight.","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"},
  { idempotencyKey: key, maxPrice: "0.15" });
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
dataxapi call grok.videos.generate version=1_5_lite 'prompt=A blue ceramic cup on a plain white table in soft daylight.' image_urls=./photo.png ratio=9:16 resolution=720p seconds=5 --direct --idempotency-key "$KEY" --max-price 0.15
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

Connect your assistant and upload one 720×1280 PNG. Put this account’s data.ref in image_urls and set ratio to 9:16. Quote with describe, then buy once with the returned call. Resume with read_more and the original idempotency_key.

### Check the price before ordering

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"grok.videos.generate","params":{"version":"1_5_lite","prompt":"A blue ceramic cup on a plain white table in soft daylight.","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/grok/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.15" \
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

From a response recorded 2026-12-29 05:33 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 737 B in the standard view (737 B compact, 737 B full).

```jsonc
{
  "code": "ok",
  "request_id": "c77657e9-f295-4f04-9f65-5427be35ac70",
  "data": {
    "item": {
      "id": "1947305102904582",
      "media_type": "video",
      "version": "1_5_lite",
      "mime_type": "video/mp4",
      "url": "https://www.dataxapi.com/examples/1947305102904582",
      "expires_at": "2027-01-05T05:33:11.000Z",
      "bytes": 1732636,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 720,
      "height": 1280,
      "seconds": 5.041666666666667
    }
  },
  "warnings": [],
  "meta": {
    "capability": "grok.videos.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-29T05:33:11.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.15",
      "currency": "USD",
      "balance_after": "9.85"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "6257f290-ef74-4b5e-8128-b383add68ef0",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["version 1_5_lite accepts 720p, 5 s, 9:16, one first frame"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "eb5c3b8b-0a25-413c-91c6-a0dc183e41ba",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.15",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.15). Top up at top_up_url: $10 at least, about 66 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.15）。到 top_up_url 充值：最低 $10，按这次的价格约够 66 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "e72d62b8-ef3f-4d7d-92bf-4b766538b5fa",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/grok/videos/generate.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `grok.videos.generate`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/grok/videos/generate.md and help me use the DataXAPI endpoint grok.videos.generate (Grok Video 1.5 Lite API).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgrok%2Fvideos%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20grok.videos.generate%20%28Grok%20Video%201.5%20Lite%20API%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgrok%2Fvideos%2Fgenerate.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20grok.videos.generate%20%28Grok%20Video%201.5%20Lite%20API%29.)

## Related

Part of DataXAPI's AI images and video data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate.

The same thing on other platforms: [Seedance API](https://dataxapi.com/apis/seedance/videos/generate/), [Wan video API](https://dataxapi.com/apis/wan/videos/generate/), [Hailuo video API](https://dataxapi.com/apis/hailuo/videos/generate/), [MAGI-2 video API](https://dataxapi.com/apis/magi/videos/generate/), [PixVerse API](https://dataxapi.com/apis/pixverse/videos/generate/), [Kling API](https://dataxapi.com/apis/kling/videos/generate/)

More AI images and video data on other platforms: [GPT Image API](https://dataxapi.com/apis/gpt_image/images/generate/), [Nano Banana API](https://dataxapi.com/apis/nano_banana/images/generate/), [Seedream API](https://dataxapi.com/apis/seedream/images/generate/)

Grok endpoints: [Grok web answers](https://dataxapi.com/apis/grok/answers/get/), [Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate/)

How-to guides and answers: [One API for image and video generation models](https://dataxapi.com/answers/one-api-for-image-and-video-generation-models/)

Related: [AI images and video data](https://dataxapi.com/categories/ai-generation/), [The generated file object's fields](https://dataxapi.com/docs/objects/generation/)

## Questions

### How much does the Grok Video 1.5 Lite API cost?

from $0.0300 per second, depending on settings. One output with the example settings costs $0.15.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/grok/videos/generate/)
