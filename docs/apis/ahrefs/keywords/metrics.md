# Ahrefs keyword difficulty and volume API

Get Ahrefs' exact figures for the one keyword you enter: difficulty (0 to 100), monthly searches, cost per click and how many linking websites the top 10 takes. For related keywords, use ahrefs.keywords.related. It takes 12 to 29 seconds; for search volume alone, semrush.keywords.metrics is quicker. One object a call; $0.0080 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/ahrefs/keywords/metrics`
- ID: `ahrefs.keywords.metrics`
- Also known as: Ahrefs keyword difficulty, Ahrefs KD checker, Ahrefs search volume
- Price: $0.0080 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one keyword metrics object
- Returns keyword metrics, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=ahrefs.keywords.metrics&params=%7B%22keyword%22%3A%22ceramic+mug%22%7D)
- In Chinese: [Ahrefs 关键词难度与搜索量 API](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)

## What you get

The first 5 rows of a response recorded 2026-12-26 07:32 UTC.

| Field | Value |
| --- | --- |
| volume | 300,000 |
| difficulty | 79 |
| cpc_usd | 5.06 |
| referring_domains_needed | 329 |
| updated_at | 2026-12-24 21:15 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `keyword` | text | Yes | One keyword a call. Example: `ceramic mug`. |
| `region` | text |  | Two uppercase country letters, default US; 94 countries and territories, mainland China not among them. Example: `GB`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one keyword metrics object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `keyword` | text | The keyword. | `compact` | Yes |
| `region` | text | Country or region the figures are for, two uppercase letters. | `compact` | Yes |
| `volume` | integer | Monthly searches. | `compact` | Yes |
| `difficulty` | integer | How hard it is to rank in the organic top 10, 0 to 100. | `compact` | Yes |
| `cpc_usd` | number | Average cost per click of a search ad, in US dollars. | `compact` | Yes |
| `referring_domains_needed` | integer | About how many websites must link to a page for it to reach the top 10. | `compact` | Yes |
| `referring_domains_median` | integer | Median number of websites linking to the pages that rank now. | `compact` | Not provided here |
| `competition` | number | Competition among advertisers, 0 to 1. | `compact` | Not provided here |
| `competition_level` | text | Competition among advertisers: low, medium or high. Values: `low`, `medium`, `high`. | `compact` | Not provided here |
| `bid_low_usd` | number | Low end of what advertisers bid to be above the results, in US dollars. | `standard` | Not provided here |
| `bid_high_usd` | number | High end of what advertisers bid to be above the results, in US dollars. | `standard` | Not provided here |
| `monthly` | list of object | Searches in each of the last 12 months, the oldest first. | `standard` | Not provided here |
| `monthly[].month` | text | Year and month, such as 2026-11. | `standard` | Not provided here |
| `monthly[].volume` | integer | Searches that month. | `standard` | Not provided here |
| `intents` | list of text | Search intent: informational, navigational, commercial or transactional. Values: `informational`, `navigational`, `commercial`, `transactional`. | `compact` | Not provided here |
| `related_keywords` | list of object | Related keywords, up to 30, the most searched first. | `compact` | Not provided here |
| `related_keywords[].keyword` | text | Keyword. | `compact` | Not provided here |
| `related_keywords[].volume` | integer | Monthly searches. | `compact` | Not provided here |
| `related_keywords[].difficulty` | integer | Difficulty, 0 to 100; null where there is no figure. | `compact` | Not provided here |
| `questions` | list of object | Questions people search, up to 30, the most searched first. | `compact` | Not provided here |
| `questions[].keyword` | text | Keyword. | `compact` | Not provided here |
| `questions[].volume` | integer | Monthly searches. | `compact` | Not provided here |
| `questions[].difficulty` | integer | Difficulty, 0 to 100; null where there is no figure. | `compact` | Not provided here |
| `updated_at` | time | When the figures were updated. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 157 B, `standard` 157 B, `full` 157 B (measured on the response recorded 2026-12-26 07:32 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0080, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0080 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

The answer is 404 `not_found`. `charged` and `amount` in the body say what this one cost. `reason` says which: `not_found` (it does not exist) or `private_or_deleted`.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | As the answer's charged field says | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `not_found` | The object does not exist, is private or was deleted | As the answer's charged field says | No |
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
curl -G "https://api.dataxapi.com/v1/ahrefs/keywords/metrics" \
  --data-urlencode "keyword=ceramic mug" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.ahrefs.keywords.metrics(keyword="ceramic mug")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.ahrefs.keywords.metrics({ keyword: "ceramic mug" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call ahrefs.keywords.metrics 'keyword=ceramic mug'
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

Add this to your MCP client, then ask your agent to call `ahrefs.keywords.metrics`.

## Responses

### 200

From a response recorded 2026-12-26 07:32 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 735 B in the standard view (735 B compact, 735 B full).

```jsonc
{
  "code": "ok",
  "request_id": "f7f79a46-f177-49e8-be28-b282261c9f31",
  "data": {
    "item": {
      "keyword": "ceramic mug",
      "region": "US",
      "volume": 300000,
      "difficulty": 79,
      "cpc_usd": 5.06,
      "referring_domains_needed": 329,
      "updated_at": "2026-12-24T21:15:34.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "ahrefs.keywords.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:32:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "referring_domains_median": "capability",
      "competition": "capability",
      "intents": "capability",
      "related_keywords": "capability",
      "questions": "capability",
      "competition_level": "capability",
      "bid_low_usd": "capability",
      "bid_high_usd": "capability",
      "monthly": "capability"
    },
    "billing": {
      "amount": "0.008",
      "currency": "USD",
      "balance_after": "9.992"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "981490c1-3fd7-4505-92ff-27053afecdaf",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "17edbd22-589c-4557-97df-f6a9a8a7bc10",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.008",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.008). Top up at top_up_url: $10 at least, about 1,250 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.008）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,250 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "529718e4-64fe-4734-aba7-3544206f8495",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.008",
  "retry": "no",
  "retry_after_seconds": null,
  "param": null,
  "reason": "not_found",
  "docs_url": "https://dataxapi.com/docs/errors#not_found"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "98aeb60e-d842-4b1e-9052-5577dcdc8f5f",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/ahrefs/keywords/metrics.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `ahrefs.keywords.metrics`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/ahrefs/keywords/metrics.md and help me use the DataXAPI endpoint ahrefs.keywords.metrics (Ahrefs keyword difficulty and volume).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fahrefs%2Fkeywords%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20ahrefs.keywords.metrics%20%28Ahrefs%20keyword%20difficulty%20and%20volume%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fahrefs%2Fkeywords%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20ahrefs.keywords.metrics%20%28Ahrefs%20keyword%20difficulty%20and%20volume%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/), [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/)

Ahrefs endpoints: [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/)

Related: [All Ahrefs endpoints](https://dataxapi.com/apis/ahrefs/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The keyword metrics object's fields](https://dataxapi.com/docs/objects/keyword_metrics/)

## Questions

### How much does the Ahrefs keyword difficulty and volume API cost?

$0.0080 per call. The most one call can cost is $0.0080.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

The answer is 404 not_found. charged and amount in the body say what this one cost. reason says which: not_found (it does not exist) or private_or_deleted.

### How is it different from Ahrefs keyword ideas (ahrefs.keywords.related)?

This one looks up the keyword you enter and gives exact figures: monthly searches, a difficulty score from 0 to 100, cost per click and about how many linking websites the top 10 takes. ahrefs.keywords.related finds more keywords, up to 40 a call, with volumes as ranges and difficulty as bands such as Easy or Hard. Find keywords there, then check each one here.

### How many keywords can one call take?

One a call, $0.0080 each. For a batch, send several requests side by side.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/ahrefs/keywords/metrics/)
