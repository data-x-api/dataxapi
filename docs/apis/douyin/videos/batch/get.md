# Douyin posts in bulk API

Get authors and engagement for up to 20 posts, with an outcome per input. Pay per distinct post delivered, subject to a minimum. One object a call; up to 20 in one request with `ids`; $0.00115 per item returned, at least $0.0015 and at most $0.0230 a call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/douyin/videos/batch/get`
- ID: `douyin.videos.batch.get`
- Also known as: Douyin batch video details
- Price: $0.00115 / item
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one each, up to 20 in one request
- Returns the standard post object, the same on every platform
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.videos.batch.get&params=%7B%22ids%22%3A%5B%227298645275365641511%22%2C%227672231366217670825%22%5D%7D)
- In Chinese: [抖音批量作品详情 API](https://dataxapi.com/zh/apis/douyin/videos/batch/get/)

## What you get

The first 6 rows of a response recorded 2026-12-19 11:18 UTC.

| Field | Value |
| --- | --- |
| type | video |
| published_at | 2023-11-07 09:25 UTC |
| metrics.likes | 1,705,537 |
| metrics.comments | 199,046 |
| metrics.shares | 101,205 |
| metrics.favorites | 495,545 |

## Which Douyin creator posts are still gaining engagement?

For a weekly creator report on Dec 26, 2026, we used DataXAPI to pull one public page per Douyin creator (`douyin.users.videos.list`, 3 × $0.002). We took the three newest posts per page and refreshed likes and comments in one `douyin.videos.batch.get` call (9 × $0.00115). The first CSV cost $0.01635. The cap per run is $0.029, including up to $0.023 for the batch.

The pages held 4, 20 and 23 posts. Here is one masked row per creator. Week one sets the baseline. Next week the script checks last week’s picks again, even if they drop off page one. It matches creator and post IDs and subtracts the previous counts. At most 18 posts go into the batch. Missing counts stay blank.

| Post | Likes | Comments | Change in likes |
| --- | --- | --- | --- |
| A1 | 6 | 0 | — |
| B1 | 2743 | 169 | — |
| C1 | 48 | 2 | — |

Use Python 3.9+ and set `DATAXAPI_API_KEY`. Run `git clone https://github.com/data-x-api/douyin-api.git` once and work from the `douyin-api` directory. Omit `--yes` for a free estimate.

Put up to three Douyin `sec_uid` values starting with MS4w in `creators.txt`, one per line. Xingtu IDs won’t work. Keep the CSV intact and run the command yourself next week on the same day in the same folder. You get one snapshot per calendar week.

`python3 examples/creator_week.py creators.txt --english --yes`

Ask your AI “Use DataXAPI to pull one page per creator. Batch the newest three from each with last week’s picks. Show changes in likes and comments by post, with links. Cap spending at $0.029.”

A post gets one more check after it leaves the newest three. Skip this sample if you need to track specific placements indefinitely, verify sponsorship or attribute sales.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `ids` | list of text | Yes | Up to 100 inputs before deduplication. Post IDs or full Douyin /video/ or /note/ URLs containing the ID. No short links. Duplicate positions refer to the first input, starting at zero. Example: `["7298645275365641511","7672231366217670825"]`. At most 20 in one request. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Recheck a batch of trending posts

Use board=low_fan. Pass up to 20 distinct post IDs per batch in ids. Set delivered items per batch under results. Enter the final daily batch separately if smaller. Recheck interactions and comments by ID tomorrow. Liker locations do not describe followers.

Rolling content discovery · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

Douyin trending videos (douyin.videos.trending) · Chart pages per day × Days · $0.002/page · empty result budget $0.002 · cap $0.002 per call

Douyin posts in bulk (douyin.videos.batch.get) · Batches per day × Days · $0.00115/item, minimum $0.0015 per call · empty result budget $0 · cap $0.023 per call

Douyin video comments (douyin.videos.comments.list) · Comment pages per day × Days · $0.002/page · empty result budget $0.002 · cap $0.002 per call

Default estimate $0.0055. Upper bound $0.027. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

For one day with 20 and 1 delivered items, add only the two detail batches. Count the chart page and comment page once each. $0.002 × 2 + $0.023 + $0.0015 = $0.0285

Every request to this endpoint is a POST, with its parameters in the JSON body.

## Returned fields

`data.item` is one post object. Stable: fields are only ever added. With `ids` the answer is `data.items`, and what was not found is listed in `data.missing`.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the get endpoint. | `compact` | Yes |
| `url` | link | Link that opens the post. | `compact` | Yes |
| `type` | text | Content format. Values: `video`, `image`, `text`, `article`. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `lang` | text | Language of the text. | `standard` | Not provided here |
| `published_at` | time | When it was published. | `compact` | Yes |
| `author` | object | Author. | `compact` | Yes |
| `author.id` | text | Author's account ID. | `compact` | Yes |
| `author.username` | text | Author's handle. | `compact` | Yes |
| `author.name` | text | Author's display name. | `compact` | Yes |
| `author.avatar_url` | link | Author's avatar. | `standard` | Yes |
| `author.verified` | yes/no | Whether the author is verified. | `standard` | Not provided here |
| `author.followers` | integer | Author's follower count. | `standard` | Not provided here |
| `metrics` | object | Engagement counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes. | `compact` | Yes |
| `metrics.comments` | integer | Comments. | `compact` | Yes |
| `metrics.shares` | integer | Shares. | `compact` | Yes |
| `metrics.favorites` | integer | Saves. | `compact` | Yes |
| `metrics.views` | integer | Views. | `compact` | Not provided here |
| `metrics.reposts` | integer | Reposts. | `compact` | The platform has none |
| `images` | list of link | Image addresses. | `standard` | Yes |
| `hashtags` | list of text | Hashtags, without the #. | `standard` | Yes |
| `mentions` | list of object | Accounts mentioned in the text. | `standard` | Not provided here |
| `mentions[].id` | text | Account ID. | `standard` | Not provided here |
| `mentions[].username` | text | Handle. | `standard` | Not provided here |
| `mentions[].name` | text | Display name. | `standard` | Not provided here |
| `is_pinned` | yes/no | Whether the author pinned it. | `standard` | Not provided here |
| `post_id` | text | ID of the thread's root post when this is a reply; otherwise null. | `compact` | The platform has none |
| `parent_id` | text | ID of the item it replies to directly; otherwise null. | `compact` | The platform has none |
| `root_id` | text | ID of the first-level reply its thread hangs under. | `compact` | The platform has none |
| `ext.duration` | number | Length of the video, in seconds; an image post has none. | `full` | Yes |
| `ext.cover_url` | link | Address of the cover image. | `full` | Yes |
| `ext.video_url` | link | Address the video plays from: a signed address of the platform's that expires, so use it soon; an image post has none. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 503 B, `standard` 743 B, `full` 1.6 KB (measured on the response recorded 2026-12-19 11:18 UTC).

## Paging

One object per call: there is nothing to page.

Up to 20 objects come back in one call with `ids`; there is no next page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.00115 for each valid item returned, at least $0.0015 a call |
| A batch where some IDs are not found | only the ones found |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0230 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

With `ids`, each ID that was not found is listed in `data.missing` with the reason, and the rest come back; when none is found the result is empty and nothing is charged.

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
curl "https://api.dataxapi.com/v1/douyin/videos/batch/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids":["7298645275365641511","7672231366217670825"]}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.batch.get(ids=["7298645275365641511", "7672231366217670825"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.videos.batch.get({ ids: ["7298645275365641511", "7672231366217670825"] });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call douyin.videos.batch.get ids=7298645275365641511,7672231366217670825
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

Add this to your MCP client, then ask your agent to call `douyin.videos.batch.get`.

## Responses

### 200

From a response recorded 2026-12-19 11:18 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.2 KB in the standard view (1.7 KB compact, 3.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "d30bb3d2-d9f7-427f-b850-5ce27f1aa88e",
  "data": {
    "items": [
      {
        "id": "7242261120835385213",
        "url": "https://www.douyin.com/video/7242261120835385213",
        "type": "video",
        "title": null,
        "text": "把周末露营从头到尾讲清楚，看完少走弯路",
        "published_at": "2023-11-07T09:25:07.000Z",
        "author": {
          "id": "MS4wLjABAAAAWC0xZvE9KqtbxQE89YhLptV8XXo5AepQh876o_Jwoln",
          "username": "lemon_drop_cc",
          "name": "一颗柠檬糖",
          "avatar_url": "https://p3-pc.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-avt-0015_97ea46d41f4f311e9f31.jpeg"
        },
        "metrics": {
          "likes": 1705537,
          "comments": 199046,
          "shares": 101205,
          "favorites": 495545
        },
        "images": null,
        "hashtags": [
          "周末去哪儿",
          "户外生活",
          // … 3 more
        ]
      },
      // … 1 more
    ],
    "missing": []
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.batch.get",
    "result_status": "complete",
    "fetched_at": "2026-12-19T11:18:37.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "metrics.views": "capability",
      "metrics.reposts": "platform",
      "author.verified": "capability",
      "mentions": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform",
      "lang": "capability",
      "author.followers": "capability",
      "is_pinned": "capability"
    },
    "billing": {
      "amount": "0.0023",
      "currency": "USD",
      "balance_after": "9.9977"
    }
  }
}
```

### Empty

From a response recorded 2026-12-19 11:18 UTC. The request ID and balance are made up.

Size as sent: 702 B in the standard view (702 B compact, 702 B full).

```jsonc
{
  "code": "ok",
  "request_id": "5c5c41bb-bef5-4fe2-8721-c1adce240ef6",
  "data": {
    "items": [],
    "missing": [
      { "id": "7940724472452734871", "reason": "not_found" }
    ]
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.batch.get",
    "result_status": "empty",
    "fetched_at": "2026-12-19T11:18:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "metrics.views": "capability",
      "metrics.reposts": "platform",
      "author.verified": "capability",
      "mentions": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform",
      "lang": "capability",
      "author.followers": "capability",
      "is_pinned": "capability"
    },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "416ce5a1-b92c-4f36-9cd1-d5a5c447587d",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["ids is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "9614a33c-78c3-4ac8-9bfd-10352bd25794",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.023",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.023). Top up at top_up_url: $10 at least, about 434 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.023）。到 top_up_url 充值：最低 $10，按这次的价格约够 434 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "4699251e-1003-4b49-b53d-dedfb2a1194e",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douyin/videos/batch/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.videos.batch.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/videos/batch/get.md and help me use the DataXAPI endpoint douyin.videos.batch.get (Douyin posts in bulk).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fvideos%2Fbatch%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.videos.batch.get%20%28Douyin%20posts%20in%20bulk%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fvideos%2Fbatch%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.videos.batch.get%20%28Douyin%20posts%20in%20bulk%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

Related: [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [Social media data](https://dataxapi.com/categories/social/), [The post object's fields](https://dataxapi.com/docs/objects/post/)

## Questions

### How much does the Douyin posts in bulk API cost?

$0.00115 per item returned, at least $0.0015 and at most $0.0230 a call. The most one call can cost is $0.0230.

### When am I not charged?

Errors and timeouts are not charged.

### Can I fetch several in one request?

Up to 20 objects come back in one call with ids; there is no next page.

### What happens if the object does not exist?

With ids, each ID that was not found is listed in data.missing with the reason, and the rest come back; when none is found the result is empty and nothing is charged.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/douyin/videos/batch/get/)
