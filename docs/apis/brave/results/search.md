# Brave search results API

Get Brave Search's web results for a query: position, title, link and snippet, by country, 20 a call. Up to 20 items a call; $0.0009 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/brave/results/search`
- ID: `brave.results.search`
- Also known as: Brave search API
- Price: $0.0009 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, everything in one answer, no paging
- Returns web search result, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=brave.results.search&params=%7B%22query%22%3A%22ceramic+pour+over%22%7D)
- In Chinese: [Brave 搜索结果 API](https://dataxapi.com/zh/apis/brave/results/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:39 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Ceramic pour over: a beginner's guide in 8 minutes |
| Result snippet | Three things nobody tells you about ceramic pour over. |
| Position on this page | 1 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `ceramic pour over`. |
| `region` | text |  | Two uppercase country letters, default US. Example: `GB`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of web search result objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | Page link. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `position` | integer | Position on this page, starting at one. | `compact` | Yes |
| `snippet` | text | Result snippet. | `standard` | Yes |
| `published_at` | time | When the page was published; null where the source does not say. | `compact` | Not provided here |
| `excerpt` | text | Passage of the page's text on the query, up to about 2,000 characters, in Markdown. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Not provided here |
| `related_searches` | list of text | Related searches Google shows on this page; they are the page's, so only the first result carries them and the rest are null. | `standard` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 162 B, `standard` 315 B, `full` 315 B (measured on the response recorded 2026-12-17 23:39 UTC).

## Paging

20 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0009, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0009 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-26 06:23 UTC, under price book 169, in effect since 2026-12-26 03:39 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/brave/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.brave.results.search(query="ceramic pour over")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.brave.results.search({ query: "ceramic pour over" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call brave.results.search 'query=ceramic pour over'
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

Add this to your MCP client, then ask your agent to call `brave.results.search`.

## Responses

### 200

From a response recorded 2026-12-17 23:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 6.6 KB in the standard view (3.6 KB compact, 6.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "8aaa2154-6c6a-43fb-b218-e9c0a677a1c4",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1165167837962946",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "position": 1,
        "snippet": "Three things nobody tells you about ceramic pour over."
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "brave.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:03.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "published_at": "capability",
      "excerpt": "capability",
      "related_searches": "capability"
    },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:40 UTC. The request ID and balance are made up.

Size as sent: 485 B in the standard view (485 B compact, 485 B full).

```jsonc
{
  "code": "ok",
  "request_id": "a8756410-d11c-43ee-b8a0-adb3e64fa8d9",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "brave.results.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:40:19.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "published_at": "capability",
      "excerpt": "capability",
      "related_searches": "capability"
    },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "315510ca-8ece-46f2-9669-5634a7baa1ca",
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
  "request_id": "06d79b09-efeb-4596-970c-fb3d157af642",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0009",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0009). Top up at top_up_url: $10 at least, about 11,111 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0009）。到 top_up_url 充值：最低 $10，按这次的价格约够 11,111 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "6476c917-592d-4562-ad75-91de62e00af0",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/brave/results/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `brave.results.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/brave/results/search.md and help me use the DataXAPI endpoint brave.results.search (Brave search results).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fbrave%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20brave.results.search%20%28Brave%20search%20results%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fbrave%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20brave.results.search%20%28Brave%20search%20results%29.)

## Related

Part of DataXAPI's Search and SEO data. The same key also works for: Social media, Creators, Ads, E-commerce, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Search and SEO data on other platforms: [Web search](https://dataxapi.com/apis/web/results/search/), [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Domain rating and organic traffic](https://dataxapi.com/apis/seo/domains/metrics/), [Backlinks of a domain](https://dataxapi.com/apis/seo/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Keyword ideas and difficulty](https://dataxapi.com/apis/seo/keywords/related/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/)

How-to guides and answers: [Bing Search API is retired: what to use instead](https://dataxapi.com/answers/bing-search-api-alternative/), [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents/), [DuckDuckGo search API: what the official one returns](https://dataxapi.com/answers/duckduckgo-search-api/)

Related: [Search and SEO data](https://dataxapi.com/categories/search-seo/), [The web search result object's fields](https://dataxapi.com/docs/objects/web_result/)

## Questions

### How much does the Brave search results API cost?

$0.0009 per call. The most one call can cost is $0.0009.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-26 06:23 UTC. Catalog revision bcc5f20474afd972. [HTML version](https://dataxapi.com/apis/brave/results/search/)
