# Doubao app answers API

Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. One object a call; $0.02292 per call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/doubao/app/answers/get`
- ID: `doubao.app.answers.get`
- Also known as: Doubao app citations, Doubao screenshot
- Price: $0.02292 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one ai answer and sources object
- Returns ai answer and sources, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=doubao.app.answers.get&params=%7B%22prompt%22%3A%22%E6%89%81%E5%B9%B3%E8%B6%B3%E9%80%82%E5%90%88%E7%A9%BF%E4%BB%80%E4%B9%88%E8%B7%91%E6%AD%A5%E9%9E%8B%EF%BC%9F%22%7D)
- In Chinese: [豆包 App 回答与引用 API](https://dataxapi.com/zh/apis/doubao/app/answers/get/)

## What you get

Recorded 2026-12-22 12:00 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Field | Value |
| --- | --- |
| Answer | 扁平足跑步，首选稳定支撑型跑鞋，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。 一、选购要点 1. 中底内侧有凸起支撑，顶住足弓不塌陷… |
| Citations | — |
| Other sources | iesdouyin.com · modpodpodiatry.com.au · nike.com |
| Status | answered |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `prompt` | text | Yes | Question, up to 2000 characters. Example: `扁平足适合穿什么跑步鞋？`. |
| `thinking` | yes/no |  | An extra fee applies only when thinking is used. Example: `true`. |
| `screenshot` | yes/no |  | Full screenshot, retained for 7 days. Billed only when delivered. Example: `true`. |
| `screenshot_if_mentioned` | yes/no |  | Requires screenshot=true and brands. Capture only on a mention. Example: `true`. |
| `brands` | list of text |  | For conditional screenshots, 1–20 distinct names, up to 100 characters each. Example: `["Notion"]`. |

Every request to this endpoint is a POST, with its parameters in the JSON body.

### GET result parameters (query string)

Use these parameters only when reading the result. Omit them from the POST body.

`GET /v1/calls/{request_id}/result?view=full`

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one ai answer and sources object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `prompt` | text | Original question. | `compact` | Yes |
| `status` | text | answered, no_answer when no answer was triggered, or an explicit refusal (refused). Values: `answered`, `no_answer`, `refused`. | `compact` | Yes |
| `text` | text | Answer text, null if absent. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `search_queries` | list of text | Search queries in original order, null if unavailable. | `compact` | Yes |
| `sources` | list of object | Sources, null if unavailable, empty if there were none. | `compact` | Yes |
| `sources[].url` | link | Source URL. | `compact` | Yes |
| `sources[].title` | text | Source title. | `compact` | Yes |
| `sources[].usage` | text | cited in the answer, found only in search, or unknown if the two cannot be distinguished. Values: `cited`, `found`, `unknown`. | `compact` | Yes |
| `sources[].position` | integer | Display order. | `standard` | Yes |
| `sources[].domain` | text | Domain. | `standard` | Yes |
| `sources[].snippet` | text | Source snippet. | `standard` | Yes |
| `sources[].site_name` | text | Site name. | `standard` | Yes |
| `sources[].platform` | text | Platform. | `standard` | Yes |
| `sources[].author` | text | Author. | `standard` | Yes |
| `sources[].published_at` | text | Publication date as shown. | `standard` | Yes |
| `sources[].quotes` | list of text | Quoted passages. | `standard` | Yes |
| `sources[].anchors` | list of object | Citation anchors. | `standard` | Yes |
| `sources[].anchors[].text` | text | Anchor text. | `standard` | Yes |
| `sources[].anchors[].offset` | integer | Character offset. | `standard` | Yes |
| `actual` | object | Actual location, null for each unconfirmed field. | `compact` | Yes |
| `actual.country` | text | Country code. | `compact` | Yes |
| `actual.region` | text | Province or city. | `compact` | Yes |
| `products` | list of object | Product cards. | `standard` | Yes |
| `products[].position` | integer | Display order. | `standard` | Yes |
| `products[].markdown_offsets` | list of integer | Markdown offsets. | `standard` | Yes |
| `products[].title` | text | Title. | `standard` | Yes |
| `products[].url` | link | URL. | `standard` | Yes |
| `products[].product_id` | text | Product ID. | `standard` | Yes |
| `products[].price` | number | Price. | `standard` | Yes |
| `products[].price_text` | text | Displayed price. | `standard` | Yes |
| `products[].currency` | text | Currency. | `standard` | Yes |
| `products[].seller` | text | Seller. | `standard` | Yes |
| `products[].platform` | text | Platform. | `standard` | Yes |
| `products[].image_url` | link | Image URL. | `standard` | Yes |
| `products[].review_count` | integer | Review count. | `standard` | Yes |
| `products[].label` | text | Label. | `standard` | Yes |
| `products[].original_price` | number | Original price. | `standard` | Yes |
| `products[].rating` | number | Rating. | `standard` | Yes |
| `products[].sku_id` | text | SKU ID. | `standard` | Yes |
| `products[].brand` | text | Brand. | `standard` | Yes |
| `products[].promotion_tags` | list of text | Promotions. | `standard` | Yes |
| `products[].service_tags` | list of text | Services. | `standard` | Yes |
| `products[].availability` | text | Availability. | `standard` | Yes |
| `products[].delivery` | text | Delivery. | `standard` | Yes |
| `products[].discount` | text | Discount. | `standard` | Yes |
| `products[].sponsored` | yes/no | Sponsored. | `standard` | Yes |
| `products[].offers` | list of object | Seller offers. | `standard` | Yes |
| `products[].offers[].seller` | text | Seller. | `standard` | Yes |
| `products[].offers[].price` | number | Price. | `standard` | Yes |
| `products[].offers[].currency` | text | Currency. | `standard` | Yes |
| `products[].offers[].price_text` | text | Displayed price. | `standard` | Yes |
| `products[].offers[].url` | link | URL. | `standard` | Yes |
| `products[].offers[].label` | text | Label. | `standard` | Yes |
| `products[].offers[].available` | yes/no | In stock. | `standard` | Yes |
| `videos` | list of object | Videos. | `standard` | Yes |
| `videos[].position` | integer | Display order. | `standard` | Yes |
| `videos[].markdown_offsets` | list of integer | Markdown offsets. | `standard` | Yes |
| `videos[].title` | text | Title. | `standard` | Yes |
| `videos[].url` | link | URL. | `standard` | Yes |
| `videos[].platform` | text | Platform. | `standard` | Yes |
| `videos[].author` | text | Author. | `standard` | Yes |
| `videos[].published_at` | text | Publication date as shown. | `standard` | Yes |
| `videos[].video_id` | text | Video ID. | `standard` | Yes |
| `videos[].duration_seconds` | integer | Duration in seconds. | `standard` | Yes |
| `videos[].views` | integer | Views. | `standard` | Yes |
| `live_rooms` | list of object | Live streams. | `standard` | Yes |
| `live_rooms[].position` | integer | Display order. | `standard` | Yes |
| `live_rooms[].platform` | text | Platform. | `standard` | Yes |
| `live_rooms[].room_id` | text | Room ID. | `standard` | Yes |
| `live_rooms[].title` | text | Title. | `standard` | Yes |
| `live_rooms[].account` | text | Host account. | `standard` | Yes |
| `live_rooms[].status` | text | Stream status. | `standard` | Yes |
| `live_rooms[].products` | list of object | Featured products. | `standard` | Yes |
| `live_rooms[].products[].product_id` | text | Product ID. | `standard` | Yes |
| `live_rooms[].products[].title` | text | Title. | `standard` | Yes |
| `live_rooms[].products[].sales_text` | text | Sales as displayed. | `standard` | Yes |
| `local_deals` | list of object | Local deals. | `standard` | Yes |
| `local_deals[].position` | integer | Display order. | `standard` | Yes |
| `local_deals[].markdown_offsets` | list of integer | Markdown offsets. | `standard` | Yes |
| `local_deals[].store_name` | text | Store. | `standard` | Yes |
| `local_deals[].store_id` | text | Store ID. | `standard` | Yes |
| `local_deals[].image_url` | link | Image URL. | `standard` | Yes |
| `local_deals[].price_text` | text | Displayed price. | `standard` | Yes |
| `local_deals[].price_per_person` | number | Price per person. | `standard` | Yes |
| `local_deals[].currency` | text | Currency. | `standard` | Yes |
| `local_deals[].review_count` | integer | Review count. | `standard` | Yes |
| `local_deals[].platform` | text | Platform. | `standard` | Yes |
| `local_deals[].package_count` | integer | Package count. | `standard` | Yes |
| `local_deals[].packages` | list of object | Packages. | `standard` | Yes |
| `local_deals[].packages[].product_id` | text | Product ID. | `standard` | Yes |
| `local_deals[].packages[].title` | text | Title. | `standard` | Yes |
| `local_deals[].packages[].price_text` | text | Displayed price. | `standard` | Yes |
| `thinking` | yes/no | Whether thinking was used, null if unknown. | `compact` | Yes |
| `share_url` | link | Official share link when available. | `standard` | Yes |
| `screenshot` | object | Full screenshot, retained for 7 days. | `standard` | Yes |
| `screenshot.url` | link | Download URL. | `standard` | Yes |
| `screenshot.expires_at` | time | Expiry time. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 4.0 KB, `standard` 9.6 KB, `full` 9.6 KB (measured on the response recorded 2026-12-22 12:00 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.02292, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.06876 (send `X-Max-Price` to refuse anything above your own limit) |
| With `screenshot=true`, a full screenshot | $0.02292 more, only when it is delivered |
| With `thinking=true`, deep thinking | $0.02292 more, only when it is delivered |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"doubao.app.answers.get","params":{"prompt":"扁平足适合穿什么跑步鞋？"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/doubao/app/answers/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.02292" \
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

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "doubao.app.answers.get", "params": {"prompt": "扁平足适合穿什么跑步鞋？"}}],
                  options={"max_price": "0.02292"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "doubao.app.answers.get", params: { prompt: "扁平足适合穿什么跑步鞋？" } }], { maxPrice: "0.02292" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### CLI

```bash
dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？' --max-price 0.02292 --yes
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

Add this to your MCP client, then ask your agent to call `doubao.app.answers.get`.

## Responses

### 200

From a response recorded 2026-12-22 12:00 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 10.1 KB in the standard view (4.5 KB compact, 10.1 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "309182ae-2263-40bf-810e-db26bc481f1b",
  "data": {
    "item": {
      "prompt": "扁平足适合穿什么跑步鞋？",
      "status": "answered",
      "text": "最常被推荐的有两款：松桥上手简单，适合先试；帆页更全面，价格也高一些。拿不准就先看你最在意哪一点。参考：https://guide.example.org/ 和 https://reviews.example.org/。",
      "search_queries": [
        "选购指南 2026",
        "对比 评测",
        // … 5 more
      ],
      "sources": [
        {
          "url": "https://guide.example.org/",
          "title": "松桥选购指南",
          "usage": "found",
          "position": 1,
          "domain": "guide.example.org",
          "snippet": null,
          "site_name": "松桥选购指南",
          "platform": null,
          "author": null,
          "published_at": null,
          "quotes": null,
          "anchors": null
        },
        {
          "url": "https://reviews.example.org/",
          "title": "帆页对比评测",
          "usage": "found",
          "position": 2,
          "domain": "reviews.example.org",
          "snippet": "把常见的几款放在一起，按价格和用起来的感受逐项对比。",
          "site_name": "帆页对比评测",
          "platform": null,
          "author": null,
          "published_at": "2026-06-12",
          "quotes": null,
          "anchors": null
        },
        // … 8 more
      ],
      "actual": { "country": null, "region": null },
      "products": [
        {
          "position": 1,
          "markdown_offsets": null,
          "title": "松桥 One",
          "url": "https://guide.example.org/",
          "product_id": "item-1",
          "price": null,
          "price_text": "到店询价",
          "currency": "CNY",
          "seller": "示例商店",
          "platform": "购物平台",
          "image_url": "https://guide.example.org/",
          "review_count": null,
          "label": null,
          "original_price": null,
          "rating": null,
          "sku_id": "sku-1",
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": null,
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        {
          "position": 2,
          "markdown_offsets": null,
          "title": "帆页 Pro",
          "url": "https://reviews.example.org/",
          "product_id": "item-2",
          "price": null,
          "price_text": "到店询价",
          "currency": "CNY",
          "seller": "示例商店",
          "platform": "购物平台",
          "image_url": "https://reviews.example.org/",
          "review_count": null,
          "label": null,
          "original_price": null,
          "rating": null,
          "sku_id": "sku-2",
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": null,
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        // … 1 more
      ],
      "videos": [],
      "live_rooms": [
        {
          "position": 1,
          "platform": "douyin",
          "room_id": "room-1",
          "title": "新品开播，拍下就送配件",
          "account": "示例直播间",
          "status": "living",
          "products": [
            {
              "product_id": "item-1",
              "title": "松桥 One",
              "sales_text": "已售 50"
            }
          ]
        },
        {
          "position": 2,
          "platform": "douyin",
          "room_id": "room-2",
          "title": "新品开播，拍下就送配件",
          "account": "示例直播间",
          "status": "living",
          "products": [
            {
              "product_id": "item-1",
              "title": "松桥 One",
              "sales_text": "已售 50"
            }
          ]
        }
      ],
      "local_deals": null,
      "thinking": false,
      "share_url": null,
      "screenshot": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "doubao.app.answers.get",
    "result_status": "complete",
    "fetched_at": "2026-12-22T12:00:02.939Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "follow_ups": "capability",
      "reasoning": "capability",
      "search_steps": "capability",
      "images": "capability",
      "places": "capability",
      "ads": "capability",
      "entities": "capability",
      "search_page": "capability"
    },
    "billing": {
      "amount": "0.02292",
      "currency": "USD",
      "balance_after": "9.97708"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "e1788ade-9c64-4b31-9a5b-3cfc5019e14a",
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
  "request_id": "90d29fa9-376d-4b1a-9b49-4c186b4e985a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.06876",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.06876). Top up at top_up_url: $10 at least, about 145 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.06876）。到 top_up_url 充值：最低 $10，按这次的价格约够 145 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "1652aa7a-e5c5-43bd-94a1-cf26d740a366",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/doubao/app/answers/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `doubao.app.answers.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/doubao/app/answers/get.md and help me use the DataXAPI endpoint doubao.app.answers.get (Doubao app answers).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdoubao%2Fapp%2Fanswers%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20doubao.app.answers.get%20%28Doubao%20app%20answers%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdoubao%2Fapp%2Fanswers%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20doubao.app.answers.get%20%28Doubao%20app%20answers%29.)

## Related

Part of DataXAPI's AI search and GEO data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get/), [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get/), [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get/), [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get/), [ERNIE web answers](https://dataxapi.com/apis/ernie/answers/get/), [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/), [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get/), [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get/), [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get/), [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get/), [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get/), [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get/), [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get/), [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get/), [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get/), [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/), [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get/), [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get/), [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get/), [Quark AI search answers](https://dataxapi.com/apis/quark/search/get/), [Quark chat answers](https://dataxapi.com/apis/quark/chat/get/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/), [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get/), [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get/), [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get/), [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get/), [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get/), [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Bing Copilot Search answers (full)](https://dataxapi.com/apis/bing/full/copilot_search/get/), [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get/), [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get/), [ERNIE web answers (full)](https://dataxapi.com/apis/ernie/full/answers/get/), [Grok web answers](https://dataxapi.com/apis/grok/answers/get/), [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get/), [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get/), [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get/), [Kimi app answers](https://dataxapi.com/apis/kimi/app/answers/get/), [iFLYTEK Spark web answers](https://dataxapi.com/apis/spark/answers/get/), [Bing China AI Search answers](https://dataxapi.com/apis/bing_cn/ai_search/get/), [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get/), [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get/), [Zhihu Zhida answers and quotes](https://dataxapi.com/apis/zhihu/zhida/get/), [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get/), [Claude web answers](https://dataxapi.com/apis/claude/web/answers/get/), [Meta AI web answers (full)](https://dataxapi.com/apis/meta_ai/full/answers/get/)

Doubao endpoints: [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/), [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/), [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get/)

How-to guides and answers: [How to check weekly if AI assistants mention your brand](https://dataxapi.com/guides/check-brand-in-ai-answers-weekly/), [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite/), [Ask an AI twice: does the answer change?](https://dataxapi.com/answers/how-much-ai-answers-change/), [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand/), [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants/), [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api/), [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api/), [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis/), [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api/), [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis/)

Related: [All Doubao endpoints](https://dataxapi.com/apis/doubao/), [AI search and GEO data](https://dataxapi.com/categories/ai-search-geo/), [The ai answer and sources object's fields](https://dataxapi.com/docs/objects/ai_answer/)

## Questions

### How much does the Doubao app answers API cost?

$0.02292 per call. The most one call can cost is $0.06876.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/doubao/app/answers/get/)
