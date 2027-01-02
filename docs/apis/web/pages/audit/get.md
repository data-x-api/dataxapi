# Page SEO audit API

Audit one page for SEO: its score, title and description, headings, word count, internal and external links, load time, and which of over thirty checks it fails. For a whole site, list its URLs with web.urls.list, then audit each. One object a call; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/web/pages/audit/get`
- ID: `web.pages.audit.get`
- Also known as: site audit, seo audit, on-page seo checker, page audit, website audit
- Price: $0.0010 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one page seo audit object
- Returns page seo audit, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=web.pages.audit.get&params=%7B%22url%22%3A%22https%3A%2F%2Fexample.org%2F%22%7D)
- In Chinese: [网页 SEO 体检 API](https://dataxapi.com/zh/apis/web/pages/audit/get/)

## What you get

The first 2 rows of a response recorded 2026-12-26 13:48 UTC.

| level |
| --- |
| 1 |
| 2 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | One public page's URL. The HTML it returns is read as it is; scripts are not run. Example: `https://example.org/`. Full link: `https://example.org/`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one page seo audit object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | The address audited. | `compact` | Yes |
| `final_url` | link | Where the site's redirects lead. | `compact` | Yes |
| `score` | number | SEO score, 0 to 100. | `compact` | Yes |
| `status_code` | integer | HTTP status of the page. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `title_length` | integer | Characters in the title. | `compact` | Yes |
| `description` | text | Meta description; null where there is none. | `compact` | Yes |
| `description_length` | integer | Characters in the description. | `compact` | Yes |
| `canonical` | link | Canonical address; null where there is none. | `compact` | Yes |
| `headings` | list of object | Headings by level. | `compact` | Yes |
| `headings[].level` | integer | Level, 1 to 6. | `compact` | Yes |
| `headings[].texts` | list of text | Headings of that level. | `compact` | Yes |
| `words` | integer | Words of text; for Chinese or Japanese, characters is the better figure. | `compact` | Yes |
| `characters` | integer | Characters of text. | `compact` | Yes |
| `internal_links` | integer | Links to the same site. | `compact` | Yes |
| `external_links` | integer | Links to other sites. | `compact` | Yes |
| `images` | integer | Images. | `compact` | Yes |
| `size_bytes` | integer | Size of the page's HTML, in bytes. | `compact` | Yes |
| `load_ms` | integer | Time to fetch that HTML, in milliseconds. | `compact` | Yes |
| `failed_checks` | list of object | Checks the page failed; an empty list when it passed them all. | `compact` | Yes |
| `failed_checks[].check` | text | Name of the check. Values: `not_https`, `no_title`, `title_too_long`, `title_too_short`, `duplicate_title_tag`, `title_unrelated`, `no_description`, `description_unrelated`, `duplicate_meta_tags`, `no_h1`, `no_image_alt`, `no_image_title`, `no_favicon`, `too_little_text`, `too_much_text`, `low_text_share`, `high_text_share`, `hard_to_read`, `placeholder_text`, `slow_load`, `slow_server`, `render_blocking`, `not_compressed`, `page_too_small`, `page_too_large`, `over_3mb`, `no_doctype`, `no_charset`, `deprecated_tags`, `meta_refresh`, `links_to_http`, `uses_flash`, `uses_frames`, `url_not_friendly`. | `compact` | Yes |
| `failed_checks[].problem` | text | What is wrong, in English. | `compact` | Yes |
| `failed_checks[].problem_zh` | text | What is wrong, in Chinese. | `compact` | Yes |
| `checked_at` | time | When it was checked. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 1.2 KB, `standard` 1.2 KB, `full` 1.2 KB (measured on the response recorded 2026-12-26 13:48 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0010, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0010 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

## If the object does not exist

The answer is 404 `not_found` and nothing is charged. `reason` says which: `not_found` (it does not exist) or `private_or_deleted`.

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
| 404 | `not_found` | The object does not exist, is private or was deleted | No | No |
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
curl -G "https://api.dataxapi.com/v1/web/pages/audit/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.audit.get(url="https://example.org/")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.audit.get({ url: "https://example.org/" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call web.pages.audit.get url=https://example.org/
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

Add this to your MCP client, then ask your agent to call `web.pages.audit.get`.

## Responses

### 200

From a response recorded 2026-12-26 13:48 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.5 KB in the standard view (1.5 KB compact, 1.5 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "c9eb23c2-9c66-4c38-9f30-abea75a5efa1",
  "data": {
    "item": {
      "url": "https://example.org/",
      "final_url": "https://example.org/",
      "score": 98.17,
      "status_code": 200,
      "title": "Example Domain Guides",
      "title_length": 21,
      "description": "How to use example domains in documents and in tests",
      "description_length": 52,
      "canonical": null,
      "headings": [
        {
          "level": 1,
          "texts": [
            "Example domains",
            "When to use one",
            // … 3 more
          ]
        },
        {
          "level": 2,
          "texts": [
            "Example domains",
            "When to use one",
            // … 7 more
          ]
        }
      ],
      "words": 516,
      "characters": 3382,
      "internal_links": 66,
      "external_links": 66,
      "images": 1,
      "size_bytes": 51970,
      "load_ms": 25,
      "failed_checks": [
        {
          "check": "title_too_short",
          "problem": "The title is too short",
          "problem_zh": "标题太短"
        },
        {
          "check": "no_image_title",
          "problem": "Images without a title attribute",
          "problem_zh": "有图片没写 title 属性"
        },
        // … 2 more
      ],
      "checked_at": "2026-12-26T13:48:30.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.audit.get",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.001",
      "currency": "USD",
      "balance_after": "9.999"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "caaa7e14-4093-474f-bd30-ae17eaa0e9ae",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "b946de40-038d-4c8e-8c60-046855abdd53",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.001",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.001). Top up at top_up_url: $10 at least, about 10,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.001）。到 top_up_url 充值：最低 $10，按这次的价格约够 10,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "34322566-63f8-48e1-a19c-fcd25027c869",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": false,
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
  "request_id": "ba37b869-4d46-4278-a54b-a88f76275375",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/web/pages/audit/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `web.pages.audit.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/web/pages/audit/get.md and help me use the DataXAPI endpoint web.pages.audit.get (Page SEO audit).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Faudit%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.audit.get%20%28Page%20SEO%20audit%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Faudit%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.audit.get%20%28Page%20SEO%20audit%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/)

Web endpoints: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

Related: [All Web endpoints](https://dataxapi.com/apis/web/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The page seo audit object's fields](https://dataxapi.com/docs/objects/page_audit/)

## Questions

### How much does the Page SEO audit API cost?

$0.0010 per call. The most one call can cost is $0.0010.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/web/pages/audit/get/)
