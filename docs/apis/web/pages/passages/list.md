# Relevant passages from many pages API

Give up to 20 URLs and a question and get only the passages of each page that bear on it, in Markdown, instead of whole pages. Made for AI research; charged by the page read. About 5 items a call, 20 at most; $0.0015 per item returned, at least $0.0015 and at most $0.0300 a call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/web/pages/passages/list`
- ID: `web.pages.passages.list`
- Also known as: read many URLs, batch web page reader, relevant excerpts from pages
- Price: $0.0015 / item
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 20 a page, everything in one answer, no paging
- Returns relevant passages of a page, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=web.pages.passages.list&params=%7B%22urls%22%3A%5B%22https%3A%2F%2Fexample.org%2F%22%2C%22https%3A%2F%2Fwww.iana.org%2Fdomains%2Freserved%22%5D%2C%22query%22%3A%22What+may+this+domain+be+used+for%3F%22%7D)
- In Chinese: [批量读网页并只取相关段落 API](https://dataxapi.com/zh/apis/web/pages/passages/list/)

## What you get

Figures, prices and dates recorded 2026-12-26 07:35 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Page title | Example Domain |
| Passages on what was asked | This domain is for use in documentation examples without needing permission. |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `urls` | list of text | Yes | Public URLs to read, up to 20. One that cannot be read is left out and not charged. Example: `["https://example.org/","https://www.iana.org/domains/reserved"]`. |
| `query` | text | Yes | What you want to know from the pages, as a question or keywords. Example: `What may this domain be used for?`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Every request to this endpoint is a POST, with its parameters in the JSON body.

## Returned fields

`data.items` is a list of relevant passages of a page objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | The address read. | `compact` | Yes |
| `title` | text | Page title. | `compact` | Yes |
| `passages` | list of text | Passages on what was asked, in Markdown; about 3,000 characters a page at most. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `published_at` | time | When the page was published; null where it does not say. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 3.0 KB, `standard` 3.0 KB, `full` 3.0 KB (measured on the response recorded 2026-12-26 07:35 UTC).

## Paging

About 5 items a page, 20 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0015 for each valid item returned, at least $0.0015 a call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0300 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl "https://api.dataxapi.com/v1/web/pages/passages/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://example.org/","https://www.iana.org/domains/reserved"],"query":"What may this domain be used for?"}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.passages.list(urls=["https://example.org/", "https://www.iana.org/domains/reserved"], query="What may this domain be used for?")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.passages.list({ urls: ["https://example.org/", "https://www.iana.org/domains/reserved"], query: "What may this domain be used for?" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call web.pages.passages.list urls=https://example.org/,https://www.iana.org/domains/reserved 'query=What may this domain be used for?'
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

Add this to your MCP client, then ask your agent to call `web.pages.passages.list`.

## Responses

### 200

From a response recorded 2026-12-26 07:35 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 6.4 KB in the standard view (6.4 KB compact, 6.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "3b3e4d07-e12a-46fd-83cf-6b25d07bc81d",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1530486814980942",
        "title": "Example Domain",
        "passages": [
          "This domain is for use in documentation examples without needing permission."
        ],
        "published_at": null
      },
      // … 1 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 2
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.passages.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:35:03.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-26 07:33 UTC. The request ID and balance are made up.

Size as sent: 406 B in the standard view (406 B compact, 406 B full).

```jsonc
{
  "code": "ok",
  "request_id": "112636ee-7f8a-428f-81df-57194a311a13",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.passages.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T07:33:32.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "d22af91e-f38a-4335-bedc-1ca931c32a6a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["urls is required", "query is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "9fe6e2f4-7c14-4043-afac-5014d918c18b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.03",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.03). Top up at top_up_url: $10 at least, about 333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.03）。到 top_up_url 充值：最低 $10，按这次的价格约够 333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "c1d4d636-7586-4fdb-a6cf-045be35c0585",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/web/pages/passages/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `web.pages.passages.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/web/pages/passages/list.md and help me use the DataXAPI endpoint web.pages.passages.list (Relevant passages from many pages).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Fpassages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.passages.list%20%28Relevant%20passages%20from%20many%20pages%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Fpassages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.passages.list%20%28Relevant%20passages%20from%20many%20pages%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Bing web results](https://dataxapi.com/apis/bing/results/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/)

Web endpoints: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

Related: [All Web endpoints](https://dataxapi.com/apis/web/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The relevant passages of a page object's fields](https://dataxapi.com/docs/objects/web_passage/)

## Questions

### How much does the Relevant passages from many pages API cost?

$0.0015 per item returned, at least $0.0015 and at most $0.0300 a call. The most one call can cost is $0.0300.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 5 items a page, 20 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/web/pages/passages/list/)
