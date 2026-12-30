# Store app object

4 endpoints on 2 platforms return the Store app object with the same 13 fields, so code written for one platform reads the others unchanged. A call costs $0.0009. It is a preview structure and may still change.

For machines: [store_app schema](https://dataxapi.com/openapi.json#/components/schemas/store_app), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Store ID or Android package name |
| `title` | text | `compact` | Title |
| `url` | link | `compact` | Store URL |
| `developer` | text | `compact` | Developer |
| `description` | text | `standard` | Description |
| `rating` | number | `compact` | Rating |
| `rating_count` | integer | `compact` | Rating count |
| `price` | amount | `compact` | Price |
| `currency` | text | `compact` | Currency |
| `version` | text | `compact` | Version |
| `updated_at` | time | `compact` | Updated at |
| `installs` | text | `compact` | Install range |
| `image` | link | `standard` | Icon URL |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `version` | Google Play |
| `installs` | App Store |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Store app

### App Store

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [App Store app details](https://dataxapi.com/apis/app_store/apps/get.md) | `GET /v1/app_store/apps/get` | Store app | $0.0009 / call |
| [App Store search](https://dataxapi.com/apis/app_store/apps/search.md) | `GET /v1/app_store/apps/search` | Store app list | $0.0009 / call |

### Google Play

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Play app details](https://dataxapi.com/apis/google_play/apps/get.md) | `GET /v1/google_play/apps/get` | Store app | $0.0009 / call |
| [Google Play search](https://dataxapi.com/apis/google_play/apps/search.md) | `GET /v1/google_play/apps/search` | Store app list | $0.0009 / call |

## Example

One item from `app_store.apps.get`, as recorded 2026-12-17 23:38 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "6700637786",
  "title": "Brewleaf Coffee Journal",
  "url": "https://apps.example.org/brewleaf",
  "developer": "Brewleaf Studio",
  "description": "Track grind settings, brew times and tasting notes for each coffee.",
  "rating": 4.5,
  "price": "0",
  "currency": null,
  "version": "3.8.2",
  "updated_at": "2026-12-17T00:00:00.000Z",
  "image": "https://apps.example.org/brewleaf.png"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/app_store/apps/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/store_app/)
