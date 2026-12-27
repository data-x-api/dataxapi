# TikTok sound detail API

Get one TikTok sound (music) by its ID or the link to its music page: name, author, length, album, cover, and the number of videos posted with it as TikTok counts them. A song of the library or a video's original sound. One object a call; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/tiktok/music/get`
- ID: `tiktok.music.get`
- Also known as: tiktok song detail, tiktok music info, tiktok sound info
- Price: $0.0010 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one music object
- Returns the standard music object, the same on every platform
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=tiktok.music.get&params=%7B%22id%22%3A%227085461187713828866%22%7D)
- In Chinese: [TikTok 音乐详情 API](https://dataxapi.com/zh/apis/tiktok/music/get/)

## What you get

Figures, prices and dates recorded 2026-12-02 13:08 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Name of the music | Summit (Acoustic) |
| Author or performer | Northbound |
| Length | 60 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Sound (music) ID, a string of digits: the number at the end of the link to its TikTok music page. Example: `7085461187713828866`. |
| `url` | text | give exactly one of `id`, `url` | Link to the TikTok music page, written https://www.tiktok.com/music/name-ID. Example: `https://www.tiktok.com/music/Interstellar-on-Piano-7085461187713828866`. Full link: `https://www.tiktok.com/music/Interstellar-on-Piano-7085461187713828866`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one music object. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Music ID; pass it unchanged to the music endpoint. | `compact` | Yes |
| `title` | text | Name of the music. | `compact` | Yes |
| `author` | text | Author or performer, by the name the platform shows. | `compact` | Yes |
| `duration` | number | Length, in seconds. | `compact` | Yes |
| `audio_url` | link | Address of the audio file (mostly an MP3). | `compact` | Not provided here |
| `cover_url` | link | Address of the cover image. | `standard` | Yes |
| `is_commercial` | yes/no | Whether Douyin marks the music as commercial music (in Douyin's commercial music library); the platform's mark, not a licence to use it. | `compact` | Not provided here |
| `is_original` | yes/no | Whether it is a video's original sound rather than a song of the library. | `standard` | Not provided here |
| `users` | integer | People who have posted with the music (the platform's count of its uses). | `compact` | Not provided here |
| `ext.album` | text | The album it is from, as the platform words it; null where there is none, as for a video's original sound. | `full` | Yes |
| `ext.videos` | integer | Videos posted with the sound, as TikTok counts them; a new sound's count may lag behind. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 99 B, `standard` 217 B, `full` 273 B (measured on the response recorded 2026-12-02 13:08 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0010, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0010 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-27 06:22 UTC, under price book 184, in effect since 2026-12-27 06:20 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/tiktok/music/get" \
  --data-urlencode "id=7085461187713828866" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.music.get(id="7085461187713828866")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.music.get({ id: "7085461187713828866" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call tiktok.music.get id=7085461187713828866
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

Add this to your MCP client, then ask your agent to call `tiktok.music.get`.

## Responses

### 200

From a response recorded 2026-12-02 13:08 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 632 B in the standard view (514 B compact, 688 B full).

```jsonc
{
  "code": "ok",
  "request_id": "01f252ee-cc2a-4928-8294-ae555ec5a99a",
  "data": {
    "item": {
      "id": "7731790573494440867",
      "title": "Summit (Acoustic)",
      "author": "Northbound",
      "duration": 60,
      "cover_url": "https://p16-sign-va.tiktokcdn.com/tos-maliva-p-0068/7dc222083bfb2de27c6d~c5_720x720.jpeg"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.music.get",
    "result_status": "complete",
    "fetched_at": "2026-12-02T13:08:12.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "audio_url": "capability",
      "is_commercial": "capability",
      "is_original": "capability",
      "users": "capability"
    },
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
  "request_id": "a46de69f-9068-4093-b26a-f97a74ab097a",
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
  "request_id": "59845fdf-7774-4844-a9ff-067991a4a0b9",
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
  "request_id": "c4d2555d-743a-4790-9f8e-1f01b0dd3a9a",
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
  "request_id": "24d9e730-5974-4f64-8912-64646826587d",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/tiktok/music/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `tiktok.music.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/tiktok/music/get.md and help me use the DataXAPI endpoint tiktok.music.get (TikTok sound detail).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fmusic%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.music.get%20%28TikTok%20sound%20detail%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fmusic%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.music.get%20%28TikTok%20sound%20detail%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

TikTok endpoints: [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok hashtag videos](https://dataxapi.com/apis/tiktok/hashtags/videos/list/), [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get/), [TikTok user search](https://dataxapi.com/apis/tiktok/users/search/), [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [TikTok video detail](https://dataxapi.com/apis/tiktok/videos/get/), [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/), [TikTok video transcript](https://dataxapi.com/apis/tiktok/videos/transcript/get/), [TikTok user followers](https://dataxapi.com/apis/tiktok/users/followers/list/), [TikTok trending hashtags](https://dataxapi.com/apis/tiktok/trends/list/), [TikTok user following](https://dataxapi.com/apis/tiktok/users/following/list/), [TikTok For You feed sample](https://dataxapi.com/apis/tiktok/videos/trending/), [TikTok sound detail](https://dataxapi.com/apis/tiktok/music/get/), [TikTok sound videos](https://dataxapi.com/apis/tiktok/music/videos/list/), [TikTok video downloader, no watermark](https://dataxapi.com/apis/tiktok/videos/media/get/), [TikTok audience by country](https://dataxapi.com/apis/tiktok/users/audience/metrics/), [TikTok account region](https://dataxapi.com/apis/tiktok/users/region/get/), [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list/)

TikTok Creative Center endpoints: [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/)

TikTok Shop endpoints: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/), [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/), [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/), [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/), [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/), [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/), [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/)

Related: [All TikTok endpoints](https://dataxapi.com/apis/tiktok/), [Social media data](https://dataxapi.com/categories/social/), [The music object's fields](https://dataxapi.com/docs/objects/music/)

## Questions

### How much does the TikTok sound detail API cost?

$0.0010 per call. The most one call can cost is $0.0010.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/tiktok/music/get/)
