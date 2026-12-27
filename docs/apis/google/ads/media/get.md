# Google Ads Transparency Center video links API

Get a Google Ads Transparency Center ad's available YouTube IDs and watch links, or its still images and their text. Ask by the ad's ID or link, with view=full. Not every variation has a YouTube video: one the center plays itself comes with its video file's address where that address lasts, and with none where it is good only for the one who asked; one of words alone comes with its words only; length, headline, description and button text come where the variation has them. Some ads take about 15 seconds. One object a call; $0.0030 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google/ads/media/get`
- ID: `google.ads.media.get`
- Also known as: google video ad links, google ads transparency center video, google ad image text
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one ad object
- Returns ad, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google.ads.media.get&params=%7B%22id%22%3A%22AR00793796405402533889%2FCR12678228104666152961%22%2C%22view%22%3A%22full%22%7D)
- In Chinese: [Google 广告透明度中心视频原片链接 API](https://dataxapi.com/zh/apis/google/ads/media/get/)

## What you get

The first 5 rows of a response recorded 2026-12-08 15:33 UTC.

| Field | Value |
| --- | --- |
| format | video |
| videos | 4 |
| last_shown_at | 2026-12-08 08:06 UTC |
| ext.previews | 5 |
| ext.previews[].kind | youtube |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | The ad's ID: the advertiser's ID and the creative's joined by a slash, as in AR…/CR…. Example: `AR00793796405402533889/CR12678228104666152961`. |
| `url` | text | give exactly one of `id`, `url` | The ad's link in the center: adstransparency.google.com/advertiser/AR…/creative/CR…. Example: `https://adstransparency.google.com/advertiser/AR00793796405402533889/creative/CR12678228104666152961`. Full link: `https://adstransparency.google.com/advertiser/AR00793796405402533889/creative/CR12678228104666152961`. |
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
| `advertiser.name` | text | Advertiser's name. | `compact` | Not provided here |
| `advertiser.url` | link | The advertiser's page on the platform. | `standard` | The platform has none |
| `advertiser.avatar_url` | link | The advertiser's picture or logo. | `standard` | The platform has none |
| `images` | list of link | Addresses of the ad's images. | `standard` | Yes |
| `videos` | list of link | Deduplicated YouTube watch URLs; an empty array when none of the ad's variations has a YouTube link. Each variation is in ext.previews. | `full` | Yes |
| `first_shown_at` | time | When the ad was first shown. | `compact` | Yes |
| `last_shown_at` | time | When the ad was last shown; for an ad still running, when the platform last saw it. | `compact` | Yes |
| `ext.previews` | list of object | What the center's page shows for each variation, in the page's order; read each one by its kind. A video ad can have still variations, and one YouTube video can be in several variations. | `full` | Yes |
| `ext.previews[].kind` | text | How the variation is shown: youtube is a YouTube video; video is a video file the center plays itself, with no YouTube ID, its address in video_url where that address lasts; picture is a still image; text has no video or image, with its words where it has any. Values: `youtube`, `video`, `picture`, `text`. | `full` | Yes |
| `ext.previews[].youtube_id` | text | The YouTube video's ID, as in https://www.youtube.com/watch?v=ID. | `full` | Yes |
| `ext.previews[].youtube_url` | link | The YouTube video's watch page. | `full` | Yes |
| `ext.previews[].thumbnail_url` | link | The YouTube video's thumbnail. | `full` | Yes |
| `ext.previews[].video_url` | link | The address of the video file the center plays itself: a lasting link on Google's ad CDN, an MP4 or an HLS playlist; null where there is no such link (a temporary address good only for whoever asked is not given). | `full` | Yes |
| `ext.previews[].duration` | integer | Length of the video, in seconds. | `full` | Yes |
| `ext.previews[].title` | text | The variation's headline. | `full` | Yes |
| `ext.previews[].text` | text | The variation's description. | `full` | Yes |
| `ext.previews[].call_to_action` | text | The button's words, as the ad has them. | `full` | Yes |
| `ext.previews[].destination` | text | Where the variation leads: its landing page, or else the address the ad shows, which may be a bare domain. | `full` | Yes |
| `ext.previews[].image_url` | link | The image of a still variation. | `full` | Yes |
| `ext.previews[].screen_text` | text | All the words read off a still variation's image, joined in the order read; null for a video variation and where no words were read. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 343 B, `standard` 414 B, `full` 2.4 KB (measured on the response recorded 2026-12-08 15:33 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-27 06:22 UTC, under price book 184, in effect since 2026-12-27 06:20 UTC; the Playground reads the price in force before a run.

## If the object does not exist

If the requested ad cannot be found, the answer is HTTP 404 (`code=not_found`) and nothing is charged. Check the ad ID, or copy the creative's link again from the Ads Transparency Center.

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
curl -G "https://api.dataxapi.com/v1/google/ads/media/get" \
  --data-urlencode "id=AR00793796405402533889/CR12678228104666152961" \
  --data-urlencode "view=full" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google.ads.media.get(id="AR00793796405402533889/CR12678228104666152961", view="full")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google.ads.media.get({ id: "AR00793796405402533889/CR12678228104666152961", view: "full" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call google.ads.media.get id=AR00793796405402533889/CR12678228104666152961 view=full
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

Add this to your MCP client, then ask your agent to call `google.ads.media.get`.

## Responses

### 200

From a response recorded 2026-12-08 15:33 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 825 B in the standard view (754 B compact, 2.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "8b03e4cd-af99-4b4d-8eb8-3f845aff76ad",
  "data": {
    "item": {
      "id": "AR10877646409713469438/CR15465347831714844537",
      "url": "https://adstransparency.google.com/advertiser/AR10877646409713469438/creative/CR15465347831714844537",
      "format": "video",
      "title": "Weekend hiking essentials, 20% off this week only",
      "text": null,
      "landing_url": "https://www.pineandoak-home.com/fall?utm_source=google",
      "advertiser": { "id": "AR10877646409713469438" },
      "images": [],
      "videos": [
        "https://www.youtube.com/watch?v=1EDEF45-ySz",
        "https://www.youtube.com/watch?v=QcDXrHBNGNt",
        // … 2 more
      ],
      "first_shown_at": null,
      "last_shown_at": "2026-12-08T08:06:28.000Z",
      "ext": {
        "previews": [
          {
            "kind": "youtube",
            "youtube_id": "1EDEF45-ySz",
            "youtube_url": "https://www.youtube.com/watch?v=1EDEF45-ySz",
            "thumbnail_url": "https://i.ytimg.com/vi/1EDEF45-ySz/hqdefault.jpg",
            "video_url": null,
            "duration": null,
            "title": "Weekend hiking essentials, 20% off this week only",
            "text": null,
            "call_to_action": null,
            "destination": "https://www.pineandoak-home.com/fall?utm_source=google",
            "image_url": null,
            "screen_text": null
          },
          {
            "kind": "youtube",
            "youtube_id": "QcDXrHBNGNt",
            "youtube_url": "https://www.youtube.com/watch?v=QcDXrHBNGNt",
            "thumbnail_url": "https://i.ytimg.com/vi/QcDXrHBNGNt/hqdefault.jpg",
            "video_url": null,
            "duration": null,
            "title": "Weekend hiking essentials, 20% off this week only",
            "text": null,
            "call_to_action": null,
            "destination": "https://www.pineandoak-home.com/fall?utm_source=google",
            "image_url": null,
            "screen_text": null
          },
          // … 3 more
        ]
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google.ads.media.get",
    "result_status": "complete",
    "fetched_at": "2026-12-08T15:33:02.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "advertiser.name": "capability",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "54ddc598-169f-467a-b9f9-35f6c751528b",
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
  "request_id": "37b6dba9-d593-4329-b5f4-b83f68666b5e",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "c5cd251d-ee29-470e-9835-c1d93a2e3556",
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
  "request_id": "b11e6708-cd6f-4a40-a62c-a9beea2f4a45",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google/ads/media/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google.ads.media.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google/ads/media/get.md and help me use the DataXAPI endpoint google.ads.media.get (Google Ads Transparency Center video links).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle%2Fads%2Fmedia%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google.ads.media.get%20%28Google%20Ads%20Transparency%20Center%20video%20links%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle%2Fads%2Fmedia%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google.ads.media.get%20%28Google%20Ads%20Transparency%20Center%20video%20links%29.)

## Related

Part of DataXAPI's Ads data. The same key also works for: Social media, Creators, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Ads data on other platforms: [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get/), [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/), [Meta ad detail](https://dataxapi.com/apis/meta/ads/get/), [Meta Ad Library search](https://dataxapi.com/apis/meta/ads/search/), [Meta Ad Library history search](https://dataxapi.com/apis/meta/ads/history/search/), [Meta advertiser's ads](https://dataxapi.com/apis/meta/advertisers/ads/list/), [Meta advertiser ad history](https://dataxapi.com/apis/meta/advertisers/ads/history/list/), [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/), [Meta advertiser search](https://dataxapi.com/apis/meta/advertisers/search/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/)

Google Ads endpoints: [Google ad detail](https://dataxapi.com/apis/google/ads/get/), [Google Ads Transparency Center video links](https://dataxapi.com/apis/google/ads/media/get/), [Google advertiser's ads](https://dataxapi.com/apis/google/advertisers/ads/list/), [Google ads by website domain](https://dataxapi.com/apis/google/domains/ads/list/), [Google advertiser search](https://dataxapi.com/apis/google/advertisers/search/)

Related: [All Google Ads endpoints](https://dataxapi.com/apis/google/), [Ads data](https://dataxapi.com/categories/ads/), [The ad object's fields](https://dataxapi.com/docs/objects/ad/)

## Questions

### How much does the Google Ads Transparency Center video links API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

If the requested ad cannot be found, the answer is HTTP 404 (code=not_found) and nothing is charged. Check the ad ID, or copy the creative's link again from the Ads Transparency Center.

### What comes back for an ad shown only as a still image?

Its variation's kind is picture, with the image in image_url and the text captured from it in screen_text; videos is then an empty array. An ad recorded 2026-12-08 15:32 UTC came back so: a video ad the center shows as one still image.

---

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/google/ads/media/get/)
