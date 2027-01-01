# Google AI Overviews (full) API

Get the expanded AI Overview from Google US with all of its citations, for questions up to 2,000 characters. One object a call; $0.00564 per call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/google_search/full/ai_overviews/get`
- ID: `google_search.full.ai_overviews.get`
- Also known as: Google AI Overview (full) citations
- Price: $0.00564 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one ai answer and sources object
- Returns ai answer and sources, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.full.ai_overviews.get&params=%7B%22prompt%22%3A%22What+is+the+best+budget+robot+vacuum+for+pet+hair%3F%22%7D)
- In Chinese: [Google AI 概览（完整档）API](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)

## What you get

Recorded 2026-12-22 12:00 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Field | Value |
| --- | --- |
| Answer | The Roborock Q7 L5 (around $120) and Shark Navigator RV2100 (around $148) are strong budget robot vacuums for pet hair, offering anti-tangle brush… |
| Citations | — |
| Other sources | rtings.com · reddit.com · vacuumwars.com |
| Status | answered |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `prompt` | text | Yes | Question, up to 2000 characters. Example: `What is the best budget robot vacuum for pet hair?`. |
| `country` | text |  | Two uppercase letters. See locations.country in the catalog. Example: `US`. |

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
| `follow_ups` | list of text | Suggested follow-ups. | `standard` | Yes |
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
| `places` | list of object | Local places. | `standard` | Yes |
| `places[].position` | integer | Display order. | `standard` | Yes |
| `places[].name` | text | Name. | `standard` | Yes |
| `places[].category` | text | Category. | `standard` | Yes |
| `places[].address` | text | Address. | `standard` | Yes |
| `places[].phone` | text | Business phone. | `standard` | Yes |
| `places[].rating` | number | Rating. | `standard` | Yes |
| `places[].review_count` | integer | Review count. | `standard` | Yes |
| `places[].price_text` | text | Displayed price. | `standard` | Yes |
| `places[].open_status` | text | Open status. | `standard` | Yes |
| `places[].description` | text | Description. | `standard` | Yes |
| `places[].website` | link | Website. | `standard` | Yes |
| `places[].url` | link | URL. | `standard` | Yes |
| `places[].latitude` | number | Latitude. | `standard` | Yes |
| `places[].longitude` | number | Longitude. | `standard` | Yes |
| `places[].image_url` | link | Image URL. | `standard` | Yes |
| `search_page` | object | Search results accompanying the answer. | `full` | Yes |
| `search_page.results` | list of object | Organic results. | `compact` | Yes |
| `search_page.results[].position` | integer | Position. | `compact` | Yes |
| `search_page.results[].title` | text | Title. | `compact` | Yes |
| `search_page.results[].url` | link | URL. | `compact` | Yes |
| `search_page.results[].domain` | text | Domain. | `compact` | Yes |
| `search_page.results[].snippet` | text | Snippet. | `compact` | Yes |
| `search_page.results[].published_at` | text | Date. | `compact` | Yes |
| `search_page.features` | list of object | Search engine blocks. | `compact` | Yes |
| `search_page.features[].type` | text | Block type. | `compact` | Yes |
| `search_page.features[].title` | text | Title. | `compact` | Yes |
| `search_page.features[].url` | link | URL. | `compact` | Yes |
| `search_page.ads` | list of object | Ads. | `compact` | Yes |
| `search_page.ads[].position` | integer | Position. | `compact` | Yes |
| `search_page.ads[].title` | text | Title. | `compact` | Yes |
| `search_page.ads[].url` | link | URL. | `compact` | Yes |
| `search_page.ads[].advertiser` | text | Advertiser. | `compact` | Yes |
| `search_page.ads[].text` | text | Ad text. | `compact` | Yes |
| `search_page.ads[].block` | text | Placement. | `compact` | Yes |
| `search_page.ads[].sitelinks` | list of text | Sitelinks. | `compact` | Yes |
| `search_page.ads[].badges` | list of text | Badges. | `compact` | Yes |
| `search_page.related_searches` | list of text | Related searches. | `compact` | Yes |
| `search_page.people_also_ask` | list of text | People also ask. | `compact` | Yes |
| `search_page.videos` | list of object | Videos. | `compact` | Yes |
| `search_page.videos[].position` | integer | Position. | `compact` | Yes |
| `search_page.videos[].title` | text | Title. | `compact` | Yes |
| `search_page.videos[].url` | link | URL. | `compact` | Yes |
| `search_page.videos[].platform` | text | Platform. | `compact` | Yes |
| `search_page.videos[].author` | text | Author. | `compact` | Yes |
| `search_page.videos[].published_at` | text | Date. | `compact` | Yes |
| `search_page.videos[].duration_seconds` | integer | Duration in seconds. | `compact` | Yes |
| `search_page.products` | list of object | Products. | `compact` | Yes |
| `search_page.products[].position` | integer | Position. | `compact` | Yes |
| `search_page.products[].title` | text | Title. | `compact` | Yes |
| `search_page.products[].url` | link | URL. | `compact` | Yes |
| `search_page.products[].product_id` | text | Product ID. | `compact` | Yes |
| `search_page.products[].price` | number | Price. | `compact` | Yes |
| `search_page.products[].price_text` | text | Price text. | `compact` | Yes |
| `search_page.products[].original_price` | number | Original price. | `compact` | Yes |
| `search_page.products[].currency` | text | Currency. | `compact` | Yes |
| `search_page.products[].seller` | text | Seller. | `compact` | Yes |
| `search_page.products[].brand` | text | Brand. | `compact` | Yes |
| `search_page.products[].image_url` | link | Image. | `compact` | Yes |
| `search_page.products[].review_count` | integer | Review count. | `compact` | Yes |
| `search_page.products[].rating` | number | Rating. | `compact` | Yes |
| `search_page.products[].sponsored` | yes/no | Sponsored placement. | `compact` | Yes |
| `search_page.ai_summary` | object | AI summary. | `compact` | Yes |
| `search_page.ai_summary.text` | text | Text. | `compact` | Yes |
| `search_page.ai_summary.citations` | list of object | Sources. | `compact` | Yes |
| `search_page.ai_summary.citations[].title` | text | Title. | `compact` | Yes |
| `search_page.ai_summary.citations[].url` | link | URL. | `compact` | Yes |
| `search_page.ai_summary.citations[].usage` | text | Usage. | `compact` | Yes |
| `thinking` | yes/no | Whether thinking was used, null if unknown. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 1.5 KB, `standard` 9.1 KB, `full` 12.9 KB (measured on the response recorded 2026-12-22 12:00 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.00564, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.00564 (send `X-Max-Price` to refuse anything above your own limit) |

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
  -d '{"items":[{"capability":"google_search.full.ai_overviews.get","params":{"prompt":"What is the best budget robot vacuum for pet hair?"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/google_search/full/ai_overviews/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.00564" \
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
job = dx.jobs.run([{"capability": "google_search.full.ai_overviews.get", "params": {"prompt": "What is the best budget robot vacuum for pet hair?"}}],
                  options={"max_price": "0.00564"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "google_search.full.ai_overviews.get", params: { prompt: "What is the best budget robot vacuum for pet hair?" } }], { maxPrice: "0.00564" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### CLI

```bash
dataxapi call google_search.full.ai_overviews.get 'prompt=What is the best budget robot vacuum for pet hair?' --max-price 0.00564 --yes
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

Add this to your MCP client, then ask your agent to call `google_search.full.ai_overviews.get`.

## Responses

### 200

From a response recorded 2026-12-22 12:00 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 9.6 KB in the standard view (2.2 KB compact, 13.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "208f46f7-5051-4a08-9be5-389ecacb19ed",
  "data": {
    "item": {
      "prompt": "What is the best budget robot vacuum for pet hair?",
      "status": "answered",
      "text": "Two names come up most often. Pinebridge is the easy first choice; Sailpage does more and costs more. If you are unsure, start from the one thing you care about most. See https://guide.example.org/ and https://reviews.example.org/.",
      "search_queries": null,
      "sources": [
        {
          "url": "https://guide.example.org/",
          "title": "Pinebridge buying guide",
          "usage": "unknown",
          "position": 1,
          "domain": "guide.example.org",
          "snippet": "The usual choices side by side, compared on price and on how they are to use.",
          "site_name": "Pinebridge buying guide",
          "platform": null,
          "author": null,
          "published_at": null,
          "quotes": null,
          "anchors": [
            { "text": null, "offset": 1037 }
          ]
        },
        {
          "url": "https://reviews.example.org/",
          "title": "Sailpage side-by-side review",
          "usage": "unknown",
          "position": 2,
          "domain": "reviews.example.org",
          "snippet": "The usual choices side by side, compared on price and on how they are to use.",
          "site_name": "Sailpage side-by-side review",
          "platform": null,
          "author": null,
          "published_at": null,
          "quotes": null,
          "anchors": [
            { "text": null, "offset": 1674 }
          ]
        },
        // … 4 more
      ],
      "actual": { "country": null, "region": null },
      "follow_ups": [
        "What should I check before buying?",
        "What if my budget is half that?",
        // … 3 more
      ],
      "products": [
        {
          "position": 1,
          "markdown_offsets": null,
          "title": "Pinebridge One",
          "url": null,
          "product_id": null,
          "price": 149.99,
          "price_text": "$149.99",
          "currency": "USD",
          "seller": "Example Store",
          "platform": null,
          "image_url": null,
          "review_count": null,
          "label": "Best to start with",
          "original_price": 300,
          "rating": 4.1,
          "sku_id": null,
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": "Free next-day delivery",
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        {
          "position": 2,
          "markdown_offsets": null,
          "title": "Sailpage Pro",
          "url": null,
          "product_id": null,
          "price": 148,
          "price_text": "$148.00",
          "currency": "USD",
          "seller": "Example Store",
          "platform": null,
          "image_url": null,
          "review_count": null,
          "label": "Does the most",
          "original_price": 183,
          "rating": 3.9,
          "sku_id": null,
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": "Free next-day delivery",
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        // … 8 more
      ],
      "places": null,
      "thinking": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.full.ai_overviews.get",
    "result_status": "complete",
    "fetched_at": "2026-12-22T12:00:02.955Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "reasoning": "capability",
      "search_steps": "capability",
      "videos": "capability",
      "images": "capability",
      "live_rooms": "capability",
      "local_deals": "capability",
      "ads": "capability",
      "entities": "capability",
      "share_url": "capability",
      "screenshot": "capability"
    },
    "billing": {
      "amount": "0.00564",
      "currency": "USD",
      "balance_after": "9.99436"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "11ae6bd7-1e54-43a6-b453-e1ba6c802cf8",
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
  "request_id": "6c541a2d-8dac-43c6-934c-b4a7a941b0e5",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.00564",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.00564). Top up at top_up_url: $10 at least, about 1,773 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.00564）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,773 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "6a4eeb4b-e879-43a5-bab7-ae51a7b6b2ed",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/full/ai_overviews/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.full.ai_overviews.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/full/ai_overviews/get.md and help me use the DataXAPI endpoint google_search.full.ai_overviews.get (Google AI Overviews (full)).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Ffull%2Fai_overviews%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.full.ai_overviews.get%20%28Google%20AI%20Overviews%20%28full%29%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Ffull%2Fai_overviews%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.full.ai_overviews.get%20%28Google%20AI%20Overviews%20%28full%29%29.)

## Related

Part of DataXAPI's AI search and GEO data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get/), [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get/), [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get/), [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get/), [ERNIE web answers](https://dataxapi.com/apis/ernie/answers/get/), [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/), [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get/), [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get/), [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get/), [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get/), [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get/), [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get/), [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get/), [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get/), [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get/), [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/), [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get/), [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get/), [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get/), [Quark AI search answers](https://dataxapi.com/apis/quark/search/get/), [Quark chat answers](https://dataxapi.com/apis/quark/chat/get/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/), [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get/), [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get/), [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get/), [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get/), [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get/), [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get/), [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get/), [Bing Copilot Search answers (full)](https://dataxapi.com/apis/bing/full/copilot_search/get/), [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get/), [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get/), [ERNIE web answers (full)](https://dataxapi.com/apis/ernie/full/answers/get/), [Grok web answers](https://dataxapi.com/apis/grok/answers/get/), [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get/), [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get/), [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get/), [Kimi app answers](https://dataxapi.com/apis/kimi/app/answers/get/), [iFLYTEK Spark web answers](https://dataxapi.com/apis/spark/answers/get/), [Bing China AI Search answers](https://dataxapi.com/apis/bing_cn/ai_search/get/), [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get/), [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get/), [Zhihu Zhida answers and quotes](https://dataxapi.com/apis/zhihu/zhida/get/), [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get/), [Claude web answers](https://dataxapi.com/apis/claude/web/answers/get/), [Meta AI web answers (full)](https://dataxapi.com/apis/meta_ai/full/answers/get/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

How-to guides and answers: [How to scrape Google AI Overviews with an API](https://dataxapi.com/answers/google-ai-overviews-api/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [AI search and GEO data](https://dataxapi.com/categories/ai-search-geo/), [The ai answer and sources object's fields](https://dataxapi.com/docs/objects/ai_answer/)

## Questions

### How much does the Google AI Overviews (full) API cost?

$0.00564 per call. The most one call can cost is $0.00564.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/google_search/full/ai_overviews/get/)
