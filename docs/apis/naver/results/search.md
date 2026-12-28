# Naver search results API

Get the results page of Naver, Korea's search engine: position, title, link, snippet and date, plus the ads shown. One object a call; $0.00108 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/naver/results/search`
- ID: `naver.results.search`
- Also known as: Naver SERP
- Price: $0.00108 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one search results page object
- Returns search results page, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=naver.results.search&params=%7B%22query%22%3A%22coffee+grinder%22%7D)
- In Chinese: [Naver 搜索结果 API](https://dataxapi.com/zh/apis/naver/results/search/)

## What you get

Figures, prices and dates recorded 2026-12-18 09:12 UTC. Names and texts are written for the example.

| Position | Title | Advertiser | Ad text |
| --- | --- | --- | --- |
| 1 | Manual Burr Coffee Grinder | Daily Brew | Compare burr sizes and grind settings for your morning coffee. |
| 2 | Electric Burr Coffee Grinder | Mill Works | Compare burr sizes and grind settings for your morning coffee. |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `coffee grinder`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one search results page object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `query` | text | Query. | `compact` | Yes |
| `results` | list of object | Organic results. | `compact` | Yes |
| `results[].position` | integer | Position. | `compact` | Yes |
| `results[].title` | text | Title. | `compact` | Yes |
| `results[].url` | link | URL. | `compact` | Yes |
| `results[].domain` | text | Domain. | `compact` | Yes |
| `results[].snippet` | text | Snippet. | `compact` | Yes |
| `results[].published_at` | text | Date. | `compact` | Yes |
| `features` | list of object | Search engine blocks. | `compact` | Yes |
| `features[].type` | text | Block type. | `compact` | Yes |
| `features[].title` | text | Title. | `compact` | Yes |
| `features[].url` | link | URL. | `compact` | Yes |
| `ads` | list of object | Ads. | `compact` | Yes |
| `ads[].position` | integer | Position. | `compact` | Yes |
| `ads[].title` | text | Title. | `compact` | Yes |
| `ads[].url` | link | URL. | `compact` | Depends on the request |
| `ads[].advertiser` | text | Advertiser. | `compact` | Yes |
| `ads[].text` | text | Ad text. | `compact` | Yes |
| `ads[].block` | text | Placement. | `compact` | Depends on the request |
| `ads[].sitelinks` | list of text | Sitelinks. | `compact` | Depends on the request |
| `ads[].badges` | list of text | Badges. | `compact` | Depends on the request |
| `related_searches` | list of text | Related searches. | `compact` | Depends on the request |
| `people_also_ask` | list of text | People also ask. | `compact` | Depends on the request |
| `videos` | list of object | Videos. | `compact` | Depends on the request |
| `videos[].position` | integer | Position. | `compact` | Depends on the request |
| `videos[].title` | text | Title. | `compact` | Depends on the request |
| `videos[].url` | link | URL. | `compact` | Depends on the request |
| `videos[].platform` | text | Platform. | `compact` | Depends on the request |
| `videos[].author` | text | Author. | `compact` | Depends on the request |
| `videos[].published_at` | text | Date. | `compact` | Depends on the request |
| `videos[].duration_seconds` | integer | Duration in seconds. | `compact` | Depends on the request |
| `products` | list of object | Products. | `compact` | Depends on the request |
| `products[].position` | integer | Position. | `compact` | Depends on the request |
| `products[].title` | text | Title. | `compact` | Depends on the request |
| `products[].url` | link | URL. | `compact` | Depends on the request |
| `products[].product_id` | text | Product ID. | `compact` | Depends on the request |
| `products[].price` | number | Price. | `compact` | Depends on the request |
| `products[].price_text` | text | Price text. | `compact` | Depends on the request |
| `products[].original_price` | number | Original price. | `compact` | Depends on the request |
| `products[].currency` | text | Currency. | `compact` | Depends on the request |
| `products[].seller` | text | Seller. | `compact` | Depends on the request |
| `products[].brand` | text | Brand. | `compact` | Depends on the request |
| `products[].image_url` | link | Image. | `compact` | Depends on the request |
| `products[].review_count` | integer | Review count. | `compact` | Depends on the request |
| `products[].rating` | number | Rating. | `compact` | Depends on the request |
| `products[].sponsored` | yes/no | Sponsored placement. | `compact` | Depends on the request |
| `ai_summary` | object | AI summary. | `compact` | Depends on the request |
| `ai_summary.text` | text | Text. | `compact` | Depends on the request |
| `ai_summary.citations` | list of object | Sources. | `compact` | Depends on the request |
| `ai_summary.citations[].title` | text | Title. | `compact` | Depends on the request |
| `ai_summary.citations[].url` | link | URL. | `compact` | Depends on the request |
| `ai_summary.citations[].usage` | text | Usage. | `compact` | Depends on the request |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

With `query`: `related_searches`, `people_also_ask`, `videos`, `products`, `ai_summary`, `ads[].url`, `ads[].block`, `ads[].sitelinks`, `ads[].badges` not returned.

Typical size of one item: `compact` 5.4 KB, `standard` 5.4 KB, `full` 5.4 KB (measured on the response recorded 2026-12-18 09:12 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.00108, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.00108 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-28 15:23 UTC, under price book 192, in effect since 2026-12-28 09:47 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/naver/results/search" \
  --data-urlencode "query=coffee grinder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.naver.results.search(query="coffee grinder")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.naver.results.search({ query: "coffee grinder" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call naver.results.search 'query=coffee grinder'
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

Add this to your MCP client, then ask your agent to call `naver.results.search`.

## Responses

### 200

From a response recorded 2026-12-18 09:12 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 6.0 KB in the standard view (6.0 KB compact, 6.0 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "94802bb6-750b-4bb6-bbf0-50c8ca62ba29",
  "data": {
    "item": {
      "query": "coffee grinder",
      "results": [
        {
          "position": 1,
          "title": "How to choose a manual coffee grinder",
          "url": "https://dailybrew.example.org/results/coffee-grinder",
          "domain": "dailybrew.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": null
        },
        {
          "position": 2,
          "title": "How to choose a electric coffee grinder",
          "url": "https://millworks.example.org/results/coffee-grinder",
          "domain": "millworks.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": null
        },
        // … 3 more
      ],
      "features": [],
      "ads": [
        {
          "position": 1,
          "title": "Manual Burr Coffee Grinder",
          "advertiser": "Daily Brew",
          "text": "Compare burr sizes and grind settings for your morning coffee."
        },
        {
          "position": 2,
          "title": "Electric Burr Coffee Grinder",
          "advertiser": "Mill Works",
          "text": "Compare burr sizes and grind settings for your morning coffee."
        },
        // … 8 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "naver.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:12:53.295Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "related_searches": "capability",
      "people_also_ask": "capability",
      "videos": "capability",
      "products": "capability",
      "ai_summary": "capability",
      "ads[].url": "capability",
      "ads[].block": "capability",
      "ads[].sitelinks": "capability",
      "ads[].badges": "capability"
    },
    "billing": {
      "amount": "0.00108",
      "currency": "USD",
      "balance_after": "9.99892"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "127dbee6-bb2a-4175-b973-9cba621fc992",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "bb311a68-8652-400a-aa13-2c90b278bbd5",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.00108",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.00108). Top up at top_up_url: $10 at least, about 9,259 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.00108）。到 top_up_url 充值：最低 $10，按这次的价格约够 9,259 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "f0dd9409-b7e6-4149-8ce9-e0bf2360fb8b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/naver/results/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `naver.results.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/naver/results/search.md and help me use the DataXAPI endpoint naver.results.search (Naver search results).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fnaver%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20naver.results.search%20%28Naver%20search%20results%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fnaver%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20naver.results.search%20%28Naver%20search%20results%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

Naver endpoints: [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get/), [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get/), [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get/), [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get/), [Naver search results](https://dataxapi.com/apis/naver/results/search/)

Related: [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The search results page object's fields](https://dataxapi.com/docs/objects/search_page/)

## Questions

### How much does the Naver search results API cost?

$0.00108 per call. The most one call can cost is $0.00108.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/naver/results/search/)
