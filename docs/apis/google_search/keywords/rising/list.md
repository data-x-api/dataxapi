# Google Trends top and rising queries API

Get up to 25 top queries by relative score and 25 rising queries by growth percentage, from $0.0040 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/google_search/keywords/rising/list`
- ID: `google_search.keywords.rising.list`
- Also known as: Google Trends top and rising queries API
- Price: $0.0040 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 50 a page, everything in one answer, no paging
- Returns related search, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.keywords.rising.list&params=%7B%22keyword%22%3A%22AI+agent%22%2C%22region%22%3A%22US%22%7D)
- In Chinese: [Google 趋势飙升关联词 API](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)

## What you get

Figures, prices and dates recorded 2026-12-29 18:49 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Seed keyword | AI agent |
| Region | US |
| Time window | 90d |
| Related query | AI agent examples |
| Top or rising | top |
| Relative score for top | 100 |

## Keep top and rising series apart

In one US 90-day query for AI agent, the leading term scored 100 in the top series. Rising values measure percent growth. Rank the two groups separately.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `keyword` | text | Yes | The keyword asked about. Example: `AI agent`. |
| `region` | text | Yes | Two uppercase country letters. Example: `US`. |
| `window` | text |  | Last 7, 30 or 90 days or 12 months. Values: `7d`, `30d`, `90d` (default), `12m`. Example: `90d`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of related search objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `keyword` | text | Seed keyword. | `compact` | Yes |
| `region` | text | Region. | `compact` | Yes |
| `window` | text | Time window. | `compact` | Yes |
| `query` | text | Related query. | `compact` | Yes |
| `group` | text | Top or rising. Values: `top`, `rising`. | `compact` | Yes |
| `value` | number | Relative score for top, percentage growth for rising. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 110 B, `standard` 110 B, `full` 110 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

50 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0040, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0040 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

Only queries observed in this window are listed.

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
curl -G "https://api.dataxapi.com/v1/google_search/keywords/rising/list" \
  --data-urlencode "keyword=AI agent" \
  --data-urlencode "region=US" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.keywords.rising.list(keyword="AI agent", region="US")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.keywords.rising.list({ keyword: "AI agent", region: "US" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_search.keywords.rising.list 'keyword=AI agent' region=US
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

Add this to your MCP client, then ask your agent to call `google_search.keywords.rising.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 5.8 KB in the standard view (5.8 KB compact, 5.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "0f6b2ca2-6651-4490-9d8a-1a24e626bfaf",
  "data": {
    "items": [
      {
        "keyword": "AI agent",
        "region": "US",
        "window": "90d",
        "query": "AI agent examples",
        "group": "top",
        "value": 100
      },
      // … 49 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.rising.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:32.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:49 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 417 B in the standard view (417 B compact, 417 B full).

```jsonc
{
  "code": "ok",
  "request_id": "7b6bc24b-814c-46b8-997f-08c2fae64b9c",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.rising.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:32.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "3be5dcfa-74cd-4a47-b485-32499deb3905",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required", "region is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "95706fd0-e4df-46ae-a4a3-a67c9ba7902a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.004",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.004). Top up at top_up_url: $10 at least, about 2,500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.004）。到 top_up_url 充值：最低 $10，按这次的价格约够 2,500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "feb12858-3a09-48f6-b25b-c96a6e8698bd",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/keywords/rising/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.keywords.rising.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/keywords/rising/list.md and help me use the DataXAPI endpoint google_search.keywords.rising.list (Google Trends top and rising queries).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fkeywords%2Frising%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.keywords.rising.list%20%28Google%20Trends%20top%20and%20rising%20queries%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fkeywords%2Frising%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.keywords.rising.list%20%28Google%20Trends%20top%20and%20rising%20queries%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The related search object's fields](https://dataxapi.com/docs/objects/trend_query/)

## Questions

### How much does the Google Trends top and rising queries API cost?

$0.0040 per call. The most one call can cost is $0.0040.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

50 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

Only queries observed in this window are listed.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/google_search/keywords/rising/list/)
