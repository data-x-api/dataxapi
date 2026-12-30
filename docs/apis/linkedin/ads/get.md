# LinkedIn ad detail API

Get one ad of the LinkedIn Ad Library by its ID or link: advertiser, text, headline, images and videos, landing page, first and last day shown, bracket of impressions, the languages and locations targeted. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/linkedin/ads/get`
- ID: `linkedin.ads.get`
- Also known as: linkedin ad details, one ad of the linkedin ad library, LinkedIn ad
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one ad object
- Returns ad, a preview structure that may still change
- Need the ad ID? [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/) → `id` · $0.0040 for one call each
- `id` is in the link: `linkedin.com/ad-library/detail/<id>`. Or pass the whole link as `url`.
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=linkedin.ads.get&params=%7B%22id%22%3A%221588761774%22%7D)
- In Chinese: [LinkedIn 广告详情 API](https://dataxapi.com/zh/apis/linkedin/ads/get/)

## What you get

The first 3 rows of a response recorded 2026-10-12 22:06 UTC.

| Field | Value |
| --- | --- |
| format | image |
| first_shown_at | 2026-10-10 |
| last_shown_at | 2026-10-12 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | The ad's ID, a string of digits: the last part of its link in the library. Example: `1588761774`. |
| `url` | text | give exactly one of `id`, `url` | The ad's link in the library, written linkedin.com/ad-library/detail/ and the ID. Example: `https://www.linkedin.com/ad-library/detail/1588761774`. Full link: `https://www.linkedin.com/ad-library/detail/1588761774`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one ad object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the ad's get endpoint. | `compact` | Yes |
| `url` | link | The ad's page in the platform's ad library. | `compact` | Yes |
| `format` | text | Format of the creative; other is a format of the platform's own. Values: `video`, `image`, `carousel`, `text`, `other`. | `compact` | Yes |
| `title` | text | Headline. | `compact` | Yes |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `landing_url` | link | Where a click on the ad leads. | `standard` | Yes |
| `advertiser` | object | Advertiser. | `compact` | Yes |
| `advertiser.id` | text | Advertiser ID. | `compact` | Yes |
| `advertiser.name` | text | Advertiser's name. | `compact` | Yes |
| `advertiser.url` | link | The advertiser's page on the platform. | `standard` | Yes |
| `advertiser.avatar_url` | link | The advertiser's picture or logo. | `standard` | Yes |
| `images` | list of link | Addresses of the ad's images. | `standard` | Yes |
| `videos` | list of link | Addresses of the ad's videos; they expire. | `full` | Yes |
| `first_shown_at` | time | When the ad was first shown. | `compact` | Yes |
| `last_shown_at` | time | When the ad was last shown; for an ad still running, when the platform last saw it. | `compact` | Yes |
| `ext.format_label` | text | What the platform itself calls this ad format, as it words it. | `full` | Yes |
| `ext.cta` | text | Text of the call-to-action button. | `full` | Yes |
| `ext.impressions_range` | text | Bracket of total impressions, as the platform words it. | `full` | Yes |
| `ext.targeting_language` | text | Languages targeted, as the platform words it. | `full` | Yes |
| `ext.targeting_location` | text | Locations targeted, as the platform words it. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 776 B, `standard` 1.8 KB, `full` 2.1 KB (measured on the response recorded 2026-10-12 22:06 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/linkedin/ads/get" \
  --data-urlencode "id=1588761774" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.linkedin.ads.get(id="1588761774")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.linkedin.ads.get({ id: "1588761774" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call linkedin.ads.get id=1588761774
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

Add this to your MCP client, then ask your agent to call `linkedin.ads.get`.

## Responses

### 200

From a response recorded 2026-10-12 22:06 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.1 KB in the standard view (1.1 KB compact, 2.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "d846e11e-eeb1-4293-bb25-f8f2847869cd",
  "data": {
    "item": {
      "id": "544442535",
      "url": "https://www.linkedin.com/ad-library/detail/544442535",
      "format": "image",
      "title": null,
      "text": "Weekend hiking essentials, 20% off this week only",
      "landing_url": null,
      "advertiser": {
        "id": "7138786220829374691",
        "name": "Pine & Oak Home",
        "url": "https://www.linkedin.com/company/7138786220829374691",
        "avatar_url": "https://media.licdn.com/dms/image/v2/nqf2u5ivrjmt6lSY/profile-displayphoto-shrink_100_100/0/"
      },
      "images": [
        "https://media.licdn.com/dms/image/v2/GsAXOPXiJ7lIPRuY/feedshare-shrink_800/0/"
      ],
      "first_shown_at": "2026-10-10T00:00:00.000Z",
      "last_shown_at": "2026-10-12T00:00:00.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "linkedin.ads.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T22:06:03.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "5180ca26-5b68-4ff3-b758-a646a50832db",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "2e0d1fd8-b841-4560-8e74-b43e1397e8bf",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.002",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.002). Top up at top_up_url: $10 at least, about 5,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.002）。到 top_up_url 充值：最低 $10，按这次的价格约够 5,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "beffceae-cb17-4ff0-985e-6522df006120",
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
  "request_id": "023e61ad-a82d-4064-895f-be381c42f57e",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

This recorded response is 712 tokens as the platform's own JSON, 636 as DataXAPI's JSON, and 255 as an AI reads it through DataXAPI's MCP server: 64% fewer (counted 2026-11-06).

[This example as a JSON file](https://dataxapi.com/apis/linkedin/ads/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `linkedin.ads.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/linkedin/ads/get.md and help me use the DataXAPI endpoint linkedin.ads.get (LinkedIn ad detail).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fads%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.ads.get%20%28LinkedIn%20ad%20detail%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fads%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.ads.get%20%28LinkedIn%20ad%20detail%29.)

## Related

Part of DataXAPI's Ads data. The same key also works for: Social media, Creators, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [Google ad detail](https://dataxapi.com/apis/google/ads/get/), [Meta ad detail](https://dataxapi.com/apis/meta/ads/get/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/)

More Ads data on other platforms: [Google Ads Transparency Center video links](https://dataxapi.com/apis/google/ads/media/get/), [Google advertiser's ads](https://dataxapi.com/apis/google/advertisers/ads/list/), [Google ads by website domain](https://dataxapi.com/apis/google/domains/ads/list/), [Meta Ad Library search](https://dataxapi.com/apis/meta/ads/search/), [Meta Ad Library history search](https://dataxapi.com/apis/meta/ads/history/search/), [Meta advertiser's ads](https://dataxapi.com/apis/meta/advertisers/ads/list/), [Meta advertiser ad history](https://dataxapi.com/apis/meta/advertisers/ads/history/list/), [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/), [Google advertiser search](https://dataxapi.com/apis/google/advertisers/search/)

LinkedIn endpoints: [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get/), [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/), [LinkedIn company page](https://dataxapi.com/apis/linkedin/companies/get/), [LinkedIn company posts](https://dataxapi.com/apis/linkedin/companies/posts/list/), [LinkedIn post detail](https://dataxapi.com/apis/linkedin/posts/get/), [LinkedIn post search](https://dataxapi.com/apis/linkedin/posts/search/), [LinkedIn video transcript](https://dataxapi.com/apis/linkedin/posts/transcript/get/), [LinkedIn profile](https://dataxapi.com/apis/linkedin/users/get/), [LinkedIn profile posts](https://dataxapi.com/apis/linkedin/users/posts/list/), [LinkedIn job search](https://dataxapi.com/apis/linkedin/jobs/search/), [LinkedIn company search](https://dataxapi.com/apis/linkedin/companies/search/), [LinkedIn post comments](https://dataxapi.com/apis/linkedin/posts/comments/list/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/)

How-to guides and answers: [LinkedIn Ad Library API: search a company's ads by keyword or name (2026)](https://dataxapi.com/answers/linkedin-ad-library-api/)

Related: [All LinkedIn endpoints](https://dataxapi.com/apis/linkedin/), [Ads data](https://dataxapi.com/categories/ads/), [The same thing on 4 platforms, side by side](https://dataxapi.com/roles/ads-get/), [The ad object's fields](https://dataxapi.com/docs/objects/ad/)

## Questions

### How much does the LinkedIn ad detail API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/linkedin/ads/get/)
