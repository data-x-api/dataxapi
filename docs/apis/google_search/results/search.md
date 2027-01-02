# Google search results API

Get Google's organic results for a query: position, title, link and snippet, by country, language and city, up to two pages. About 10 items a call, 20 at most; $0.0009 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_search/results/search`
- ID: `google_search.results.search`
- Also known as: Google search, Google search API, SERP API, Google SERP, Google organic SERP
- Price: $0.0009 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 20 a page, a page, with a cursor for the next
- Returns web search result, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.results.search&params=%7B%22query%22%3A%22ceramic+pour+over%22%7D)
- In Chinese: [Google 搜索结果 API](https://dataxapi.com/zh/apis/google_search/results/search/)

## What you get

Figures, prices and dates recorded 2026-12-24 21:44 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Ceramic pour over: a beginner's guide in 8 minutes |
| Result snippet | My honest take on ceramic pour over, a month in. |
| Position on this page | 1 |
| Related searches Google shows on this page | ceramic pour over for beginners, ceramic pour over near me |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `ceramic pour over`. |
| `region` | text |  | Two uppercase country letters, default US. Example: `GB`. |
| `lang` | text |  | Two lowercase language letters, default en. Example: `en`. |
| `location` | text |  | Search location as city, state or province, and country. Example: `Boston, Massachusetts, United States`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 10) pages, at most 10, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Budget a repeat ranking check

Use query=coffee grinder, region=US, lang=en. Use one default device group and omit device. Restart daily in the same time zone and follow the cursor for page two if present. Keep page and position. Compare the first organic occurrence of the domain in retrieval order and record coverage if absent. Report search calls, monthly search volume and site visits separately. Use prompt and country for AI Overviews. A no_answer status counts as a result. Optional quantities cover the entire period. Enter 0 to skip.

Site traffic only · https://github.com/data-x-api/seo-research-skills/blob/main/skills/bulk-website-traffic/scripts/site_traffic.py

Google search results (google_search.results.search) · Keywords × Regions × Device groups (1 only) × Depth (1–2) × Days · $0.0009/page · empty result budget $0.0009 · cap $0.0009 per call

Optional · Google AI Overviews (google_search.ai_overviews.get) · AI Overview calls · $0.00192/call · cap $0.00192 per call

Optional · Keywords a site ranks for (seo.domains.ranked_keywords.list) · Ranked keyword pages · $0.065/page · empty result budget $0.065 · cap $0.065 per call

Optional · Backlinks of a site or page in detail (seo.backlinks.list) · Backlink calls · $0.05/call · empty result budget $0.05 · cap $0.05 per call

Optional · Similarweb website traffic (similarweb.sites.metrics) · Site traffic calls · $0.002/call · not-found budget $0.002 · cap $0.002 per call

Default estimate $0.0009. Upper bound $0.0009. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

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
| `related_searches` | list of text | Related searches Google shows on this page; they are the page's, so only the first result carries them and the rest are null. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 153 B, `standard` 354 B, `full` 354 B (measured on the response recorded 2026-12-24 21:44 UTC).

## Paging

About 10 items a page, 20 at most. The page size is the platform's; with `limit` one request gets several pages, at most 10, each charged as one call ($0.0009), so at most $0.009.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0009, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0009 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 10 pages: $0.0090 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 400 | `cursor_invalid` | The cursor does not exist | No | No |
| 400 | `cursor_mismatch` | The cursor was issued for another endpoint or other parameters | No | After a fix |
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
| 410 | `cursor_expired` | The cursor expired; start again from the first page | No | No |
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 502 | `cursor_unavailable` | This cursor is unavailable just now; retry later or start again from the first page | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/google_search/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.results.search(query="ceramic pour over")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.results.search({ query: "ceramic pour over" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_search.results.search 'query=ceramic pour over'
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

Add this to your MCP client, then ask your agent to call `google_search.results.search`.

## Responses

### 200

From a response recorded 2026-12-24 21:44 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.2 KB in the standard view (1.7 KB compact, 3.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "32d6ed64-9eea-4fb4-bbb5-dd205ee141d8",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1966862550875733",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "position": 1,
        "snippet": "My honest take on ceramic pour over, a month in.",
        "related_searches": [
          "ceramic pour over for beginners",
          "ceramic pour over near me",
          // … 6 more
        ]
      },
      // … 7 more
    ]
  },
  "page": {
    "next_cursor": "c1.HRtsfIpQdMOrZSL80aDtTii1yREFc4HU0pi6GeU-",
    "cursor_expires_at": "2026-12-24T22:44:31.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T21:44:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "published_at": "capability", "excerpt": "capability" },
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

Size as sent: 461 B in the standard view (461 B compact, 461 B full).

```jsonc
{
  "code": "ok",
  "request_id": "e17eba3d-36b8-4098-96dd-253da59691fe",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.results.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:40:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "published_at": "capability", "excerpt": "capability" },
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
  "request_id": "06b0de2e-095a-444b-968a-024859ddac51",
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
  "request_id": "a6dfbcf7-581e-439c-9e8e-7adfe643e41e",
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
  "request_id": "315a10d3-49a7-4897-8ae2-a386b0820ce0",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/results/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.results.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/results/search.md and help me use the DataXAPI endpoint google_search.results.search (Google search results).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.results.search%20%28Google%20search%20results%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fresults%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.results.search%20%28Google%20search%20results%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [Web search](https://dataxapi.com/apis/web/results/search/), [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Bing web results](https://dataxapi.com/apis/bing/results/search/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

How-to guides and answers: [Bing Search API is retired: what to use instead](https://dataxapi.com/answers/bing-search-api-alternative/), [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents/), [DuckDuckGo search API: what the official one returns](https://dataxapi.com/answers/duckduckgo-search-api/), [Google SERP API pricing: 5 services compared](https://dataxapi.com/compare/google-serp-apis/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The web search result object's fields](https://dataxapi.com/docs/objects/web_result/)

## Questions

### How much does the Google search results API cost?

$0.0009 per call. The most one call (one page) can cost is $0.0009. With limit, one request is at most 10 pages, $0.0090.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 10 items a page, 20 at most. The page size is the platform's; with limit one request gets several pages, at most 10, each charged as one call ($0.0009), so at most $0.009. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/google_search/results/search/)
