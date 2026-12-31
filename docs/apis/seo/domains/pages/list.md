# Pages of a site with Google traffic API

Enter a domain to see which of its pages get traffic from Google: the pages that rank for the most keywords, up to 100, each with estimated monthly organic traffic, its ad value and keywords in the top 3 and top 10. Up to 100 items a call; $0.0450 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/seo/domains/pages/list`
- ID: `seo.domains.pages.list`
- Also known as: top pages of a website, top organic pages, which pages get traffic
- Price: $0.0450 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 100 a page, everything in one answer, no paging
- Returns page with search traffic, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=seo.domains.pages.list&params=%7B%22domain%22%3A%22example.org%22%7D)
- In Chinese: [网站有搜索流量的页面 API](https://dataxapi.com/zh/apis/seo/domains/pages/list/)

## What you get

The first 8 rows of a response recorded 2026-12-26 09:22 UTC.

| Field | Value |
| --- | --- |
| monthly_traffic | 55,417.32 |
| traffic_value_usd | 703,929.28 |
| keywords | 2,419 |
| keywords_top_3 | 304 |
| keywords_top_10 | 516 |
| keywords_new | 2,108 |
| keywords_up | 32 |
| keywords_down | 126 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `domain` | text | Yes | The website's main domain, such as example.com, without https:// or a path. Its subdomains are included; a subdomain alone has no figures. Example: `example.org`. |
| `region` | text |  | Two uppercase country letters, default US; 94 countries and territories. Google has no figures for mainland China, so CN is not taken. Example: `GB`. |
| `lang` | text |  | Two lowercase language letters, one the country has figures in; left out, the country's main one, en for the US. Example: `en`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of page with search traffic objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | The page. | `compact` | Yes |
| `monthly_traffic` | number | Estimated visits a month from Google's organic results. | `compact` | Yes |
| `traffic_value_usd` | number | What those visits would cost a month as ads, in US dollars. | `compact` | Yes |
| `keywords` | integer | Keywords it ranks in the top 100 for. | `compact` | Yes |
| `keywords_top_3` | integer | Keywords it ranks in the top 3 for. | `compact` | Yes |
| `keywords_top_10` | integer | Keywords it ranks in the top 10 for. | `compact` | Yes |
| `keywords_new` | integer | Keywords new to the top 100. | `standard` | Yes |
| `keywords_up` | integer | Keywords that moved up. | `standard` | Yes |
| `keywords_down` | integer | Keywords that moved down. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 189 B, `standard` 244 B, `full` 244 B (measured on the response recorded 2026-12-26 09:22 UTC).

## Paging

100 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0450, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0450 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

An absent target can also return an empty list.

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
curl -G "https://api.dataxapi.com/v1/seo/domains/pages/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.domains.pages.list(domain="example.org")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.domains.pages.list({ domain: "example.org" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call seo.domains.pages.list domain=example.org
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

Add this to your MCP client, then ask your agent to call `seo.domains.pages.list`.

## Responses

### 200

From a response recorded 2026-12-26 09:22 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 24.2 KB in the standard view (18.9 KB compact, 24.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "4b1329e0-88f7-470a-8aba-4d1bb017b2d8",
  "data": {
    "items": [
      {
        "url": "https://example.org/",
        "monthly_traffic": 55417.31838732505,
        "traffic_value_usd": 703929.2805016022,
        "keywords": 2419,
        "keywords_top_3": 304,
        "keywords_top_10": 516,
        "keywords_new": 2108,
        "keywords_up": 32,
        "keywords_down": 126
      },
      // … 99 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.pages.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T09:22:15.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### Empty

From a response recorded 2026-12-26 09:22 UTC. The request ID and balance are made up.

Size as sent: 405 B in the standard view (405 B compact, 405 B full).

```jsonc
{
  "code": "ok",
  "request_id": "52152f56-bfe9-49f7-94ab-4862b60f2c2f",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.pages.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T09:22:15.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "49d60e44-1a5e-43e9-9111-48b9bbdfa6bd",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["domain is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "726a55e4-e878-43a4-a35a-c431af09e7de",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.045",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.045). Top up at top_up_url: $10 at least, about 222 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.045）。到 top_up_url 充值：最低 $10，按这次的价格约够 222 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "1c05194b-97b4-4c45-a7d1-2c2c4c7ccb54",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/seo/domains/pages/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `seo.domains.pages.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/seo/domains/pages/list.md and help me use the DataXAPI endpoint seo.domains.pages.list (Pages of a site with Google traffic).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fdomains%2Fpages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.domains.pages.list%20%28Pages%20of%20a%20site%20with%20Google%20traffic%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fdomains%2Fpages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.domains.pages.list%20%28Pages%20of%20a%20site%20with%20Google%20traffic%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/), [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/)

SEO data endpoints: [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/)

Related: [All SEO data endpoints](https://dataxapi.com/apis/seo/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The page with search traffic object's fields](https://dataxapi.com/docs/objects/ranking_page/)

## Questions

### How much does the Pages of a site with Google traffic API cost?

$0.0450 per call. The most one call can cost is $0.0450.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

100 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

An absent target can also return an empty list.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/seo/domains/pages/list/)
