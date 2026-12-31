# Google keyword search volume API

Get the US monthly search volume of up to 1,000 keywords in one call, with month-by-month figures. Up to 1000 items a call; $0.162 per call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/google_search/keywords/volume/get`
- ID: `google_search.keywords.volume.get`
- Also known as: keyword search volume, Google keyword monthly search volume
- Price: $0.162 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1000 a page, everything in one answer, no paging
- Returns monthly keyword metrics, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.keywords.volume.get&params=%7B%22keywords%22%3A%5B%22coffee+grinder%22%5D%7D)
- In Chinese: [Google 关键词月搜索量 API](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)

## What you get

Figures, prices and dates recorded 2026-12-18 09:09 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Keyword | coffee grinder |
| Monthly volume | 110,000 |
| AI prompt volume is always estimated | No |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `keywords` | list of text | Yes | Several terms in one request. Example: `["coffee grinder"]`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Every request to this endpoint is a POST, with its parameters in the JSON body.

## Returned fields

`data.items` is a list of monthly keyword metrics objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `keyword` | text | Keyword. | `compact` | Yes |
| `volume` | integer | Monthly volume. | `compact` | Yes |
| `estimated` | yes/no | AI prompt volume is always estimated. | `compact` | Yes |
| `monthly` | list of object | Monthly breakdown. | `compact` | Yes |
| `monthly[].month` | text | Month. | `compact` | Yes |
| `monthly[].volume` | integer | Monthly volume. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 500 B, `standard` 500 B, `full` 500 B (measured on the response recorded 2026-12-18 09:09 UTC).

## Paging

1000 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.162, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.162 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A keyword without a figure is returned with a null value.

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
curl "https://api.dataxapi.com/v1/google_search/keywords/volume/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["coffee grinder"]}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.keywords.volume.get(keywords=["coffee grinder"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.keywords.volume.get({ keywords: ["coffee grinder"] });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_search.keywords.volume.get 'keywords=coffee grinder'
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

Add this to your MCP client, then ask your agent to call `google_search.keywords.volume.get`.

## Responses

### 200

From a response recorded 2026-12-18 09:09 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 917 B in the standard view (917 B compact, 917 B full).

```jsonc
{
  "code": "ok",
  "request_id": "19537122-daa8-4a82-ab8c-364e180649ff",
  "data": {
    "items": [
      {
        "keyword": "coffee grinder",
        "volume": 110000,
        "estimated": false,
        "monthly": [
          { "month": "2026-11", "volume": 165000 },
          { "month": "2026-10", "volume": 110000 },
          // … 10 more
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.volume.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:09:39.913Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.162",
      "currency": "USD",
      "balance_after": "9.838"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "71bed479-4f10-4ae9-b541-401fd697c940",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keywords is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "395df2f8-3736-4ca3-b678-6a0b484c678e",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.162",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.162). Top up at top_up_url: $10 at least, about 61 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.162）。到 top_up_url 充值：最低 $10，按这次的价格约够 61 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "00523820-4771-48a7-8f1a-366e03808aa5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/keywords/volume/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.keywords.volume.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/keywords/volume/get.md and help me use the DataXAPI endpoint google_search.keywords.volume.get (Google keyword search volume).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fkeywords%2Fvolume%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.keywords.volume.get%20%28Google%20keyword%20search%20volume%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fkeywords%2Fvolume%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.keywords.volume.get%20%28Google%20keyword%20search%20volume%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/), [Google search volume vs AI prompt volume for one keyword](https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The monthly keyword metrics object's fields](https://dataxapi.com/docs/objects/keyword_volume/)

## Questions

### How much does the Google keyword search volume API cost?

$0.162 per call. The most one call can cost is $0.162.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

1000 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

A keyword without a figure is returned with a null value.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/google_search/keywords/volume/get/)
