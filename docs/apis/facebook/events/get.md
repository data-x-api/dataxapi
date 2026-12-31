# Facebook event detail API

Get a public Facebook event by its ID or link: name, description, start and end, the time as the page words it in local time, place (name, address, city, latitude and longitude), whether online, whether canceled, going and interested counts, cover. One object a call; $0.0007 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/facebook/events/get`
- ID: `facebook.events.get`
- Also known as: facebook event details, facebook event info, fb event page
- Price: $0.0007 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one event object
- Returns event, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=facebook.events.get&params=%7B%22id%22%3A%221024718534541948%22%7D)
- In Chinese: [Facebook 活动详情 API](https://dataxapi.com/zh/apis/facebook/events/get/)

## What you get

The first 8 rows of a response recorded 2026-12-02 08:23 UTC.

| Field | Value |
| --- | --- |
| start_time | 2027-03-15 22:30 UTC |
| end_time | 2027-03-16 01:00 UTC |
| is_online | false |
| is_canceled | false |
| place.latitude | 40.75 |
| place.longitude | -73.99 |
| metrics.going | 197 |
| metrics.interested | 663 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Event ID: the number after /events/ in the event's link. Example: `1024718534541948`. |
| `url` | text | give exactly one of `id`, `url` | Link to the event, written facebook.com/events/number. Example: `https://www.facebook.com/events/1024718534541948/`. Full link: `https://www.facebook.com/events/1024718534541948/`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one event object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID of the event, the number in its link; pass it unchanged to the event detail endpoint. | `compact` | Yes |
| `url` | link | Link to the event's page. | `compact` | Yes |
| `name` | text | Name of the event, as its host wrote it. | `compact` | Yes |
| `description` | text | What the host wrote about the event; null where they wrote nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `start_time` | time | When it starts. | `compact` | Yes |
| `end_time` | time | When it ends; null where no end is given. | `standard` | Yes |
| `time_text` | text | The event's time as the platform shows it, in the event's local time and time zone. | `standard` | Yes |
| `is_online` | yes/no | Whether the event is online. | `standard` | Yes |
| `is_canceled` | yes/no | Whether the event is canceled. | `standard` | Yes |
| `place` | object | Where it is held; null for an event online or one that names no place. | `compact` | Yes |
| `place.id` | text | ID of the place on the platform. | `standard` | Yes |
| `place.name` | text | Name of the place, as the platform shows it (for some it is an address). | `compact` | Yes |
| `place.address` | text | Full address, as the platform shows it. | `standard` | Yes |
| `place.city` | text | The city it is in, as the platform shows it. | `standard` | Yes |
| `place.latitude` | number | Latitude, in decimal degrees. | `standard` | Yes |
| `place.longitude` | number | Longitude, in decimal degrees. | `standard` | Yes |
| `metrics` | object | Event counts. | `compact` | Yes |
| `metrics.going` | integer | People who said they are going. | `compact` | Yes |
| `metrics.interested` | integer | People who said they are interested. | `compact` | Yes |
| `cover_url` | link | The event's cover picture. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 286 B, `standard` 3.9 KB, `full` 3.9 KB (measured on the response recorded 2026-12-02 08:23 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0007, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0007 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/facebook/events/get" \
  --data-urlencode "id=1024718534541948" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.facebook.events.get(id="1024718534541948")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.facebook.events.get({ id: "1024718534541948" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call facebook.events.get id=1024718534541948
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

Add this to your MCP client, then ask your agent to call `facebook.events.get`.

## Responses

### 200

From a response recorded 2026-12-02 08:23 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 4.2 KB in the standard view (603 B compact, 4.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "128aebf5-2139-49a3-80bd-3dc2fa63227f",
  "data": {
    "item": {
      "id": "1630115144302520",
      "url": "https://www.facebook.com/events/1630115144302520/",
      "name": "Trail Run Meetup",
      "description": "An easy 5 km loop, all paces welcome. Coffee after.",
      "start_time": "2027-03-15T22:30:00.000Z",
      "end_time": "2027-03-16T01:00:00.000Z",
      "time_text": "Mon, Mar 15, 2027, 6:30 PM – 9:00 PM EDT",
      "is_online": false,
      "is_canceled": false,
      "place": {
        "id": "1217957999541215",
        "name": "Riverside Hall",
        "address": "869 W 34th St, New York, NY 10001",
        "city": "New York",
        "latitude": 40.75036,
        "longitude": -73.9868
      },
      "metrics": { "going": 197, "interested": 663 },
      "cover_url": "https://scontent.xx.fbcdn.net/v/t39.35426-6/452193631_144493014799219_n.jpg"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.events.get",
    "result_status": "complete",
    "fetched_at": "2026-12-02T08:23:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0007",
      "currency": "USD",
      "balance_after": "9.9993"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "733162c8-6634-4eba-9285-499efe3fbd7b",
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
  "request_id": "5edf8df8-c26f-4e41-8295-43980a432c1e",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0007",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0007). Top up at top_up_url: $10 at least, about 14,285 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0007）。到 top_up_url 充值：最低 $10，按这次的价格约够 14,285 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "d89e2cba-1811-4a2c-b6eb-651e77ccb7bb",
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
  "request_id": "ffb1da30-9f88-4254-926d-fbbb466eb2a5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/facebook/events/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `facebook.events.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/facebook/events/get.md and help me use the DataXAPI endpoint facebook.events.get (Facebook event detail).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fevents%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.events.get%20%28Facebook%20event%20detail%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fevents%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.events.get%20%28Facebook%20event%20detail%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list/), [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/), [Bilibili video transcript (video to text)](https://dataxapi.com/apis/bilibili/videos/transcript/get/), [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search/), [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending/), [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Facebook endpoints: [Facebook page profile](https://dataxapi.com/apis/facebook/pages/get/), [Facebook page posts](https://dataxapi.com/apis/facebook/pages/posts/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Facebook post detail](https://dataxapi.com/apis/facebook/posts/get/), [Facebook page reels](https://dataxapi.com/apis/facebook/pages/reels/list/), [Facebook group posts](https://dataxapi.com/apis/facebook/groups/posts/list/), [Facebook event search](https://dataxapi.com/apis/facebook/events/search/), [Facebook event detail](https://dataxapi.com/apis/facebook/events/get/), [Facebook post search](https://dataxapi.com/apis/facebook/posts/search/), [Facebook video transcript](https://dataxapi.com/apis/facebook/posts/transcript/get/), [Facebook page search](https://dataxapi.com/apis/facebook/pages/search/), [Facebook Marketplace listing details](https://dataxapi.com/apis/facebook/marketplace/products/get/)

Related: [All Facebook endpoints](https://dataxapi.com/apis/facebook/), [Social media data](https://dataxapi.com/categories/social/), [The event object's fields](https://dataxapi.com/docs/objects/event/)

## Questions

### How much does the Facebook event detail API cost?

$0.0007 per call. The most one call can cost is $0.0007.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/facebook/events/get/)
