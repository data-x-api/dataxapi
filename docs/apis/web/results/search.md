# Web search API

Search the web by keyword and get up to 10 pages: title, link, snippet and a passage of the text. Made for giving an AI assistant the web. Up to 10 items a call; $0.0015 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/web/results/search`
- ID: `web.results.search`
- Also known as: web search API, web search snippets
- Price: $0.0015 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, everything in one answer, no paging
- Returns web search result, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=web.results.search&params=%7B%22query%22%3A%22ceramic+pour+over%22%7D)
- In Chinese: [全网搜索 API](https://dataxapi.com/zh/apis/web/results/search/)

## What you get

Figures, prices and dates recorded 2026-12-24 21:45 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Ceramic pour over, explained start to finish |
| Result snippet | Everything I wish I knew about ceramic pour over before starting. |
| Position on this page | 1 |
| Passage of the page's text on the query | Everything I wish I knew about ceramic pour over before starting. Ceramic pour over from… |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `ceramic pour over`. |
| `sites` | text |  | Search only these websites: a domain, or up to 10 separated by commas; their subdomains count. Example: `nodejs.org`. |
| `since` | time |  | Only pages published on or after this day, such as 2026-01-01; a page that does not say its date is returned too, with published_at null. Example: `2026-01-01`. |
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
| `published_at` | time | When the page was published; null where the source does not say. | `compact` | Yes |
| `excerpt` | text | Passage of the page's text on the query, up to about 2,000 characters, in Markdown. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `related_searches` | list of text | Related searches Google shows on this page; they are the page's, so only the first result carries them and the rest are null. | `standard` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 142 B, `standard` 2.1 KB, `full` 2.1 KB (measured on the response recorded 2026-12-24 21:45 UTC).

## Paging

10 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0015, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0015 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/web/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.results.search(query="ceramic pour over")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.results.search({ query: "ceramic pour over" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call web.results.search 'query=ceramic pour over'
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

Add this to your MCP client, then ask your agent to call `web.results.search`.

## Responses

### 200

From a response recorded 2026-12-24 21:45 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 21.6 KB in the standard view (1.8 KB compact, 21.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "b1c9cc27-c535-4224-a8fc-224460199947",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1580576369392509",
        "title": "Ceramic pour over, explained start to finish",
        "position": 1,
        "snippet": "Everything I wish I knew about ceramic pour over before starting.",
        "published_at": null,
        "excerpt": "Everything I wish I knew about ceramic pour over before starting. Ceramic pour over from last night, no filter. Settings in the comments. Three things nobody tells you about ceramic pour over. My honest take on ceramic pour over, a month in."
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "web.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T21:45:17.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "related_searches": "capability" },
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:40 UTC. The request ID and balance are made up.

Size as sent: 432 B in the standard view (432 B compact, 432 B full).

```jsonc
{
  "code": "ok",
  "request_id": "894ea1af-5ed7-4257-9c4a-4556ff0d79a0",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "web.results.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:40:09.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "related_searches": "capability" },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "89ecbd1a-15f3-4d08-8dac-dee2d698fa21",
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
  "request_id": "01795e86-df7d-4634-84a4-2d3403f767e6",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0015). Top up at top_up_url: $10 at least, about 6,666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0015）。到 top_up_url 充值：最低 $10，按这次的价格约够 6,666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "22b8ea71-7a63-4ff9-8ae3-c12f121534f9",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/web/results/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `web.results.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/web/results/search.md and help me use the DataXAPI endpoint web.results.search (Web search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.results.search%20%28Web%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.results.search%20%28Web%20search%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Bing web results](https://dataxapi.com/apis/bing/results/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/)

Web endpoints: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

How-to guides and answers: [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents/)

Related: [All Web endpoints](https://dataxapi.com/apis/web/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The web search result object's fields](https://dataxapi.com/docs/objects/web_result/)

## Questions

### How much does the Web search API cost?

$0.0015 per call. The most one call can cost is $0.0015.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/web/results/search/)
