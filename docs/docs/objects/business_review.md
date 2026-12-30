# App or business review object

6 endpoints on 6 platforms return the App or business review object with the same 9 fields, so code written for one platform reads the others unchanged. A call costs from $0.0003. It is a preview structure and may still change.

For machines: [business_review schema](https://dataxapi.com/openapi.json#/components/schemas/business_review), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Id |
| `parent_id` | text | `compact` | Reviewed object ID |
| `text` | text | `compact` | Text |
| `rating` | number | `compact` | Rating out of five |
| `title` | text | `compact` | Title |
| `published_at` | time | `compact` | Published at |
| `version` | text | `compact` | Version |
| `reply` | text | `standard` | Reply |
| `url` | link | `compact` | Review URL |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `parent_id` | Trustpilot |
| `title` | Google Play, Airbnb, Yelp |
| `version` | Trustpilot, Airbnb, Tripadvisor, Yelp |
| `reply` | App Store, Trustpilot, Tripadvisor, Yelp |
| `url` | App Store, Airbnb |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return App or business review

### App Store

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list.md) | `GET /v1/app_store/apps/reviews/list` | App or business review list | $0.0030 / call |

### Google Play

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list.md) | `GET /v1/google_play/apps/reviews/list` | App or business review list | $0.0030 / call |

### Trustpilot

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Trustpilot reviews](https://dataxapi.com/apis/trustpilot/companies/reviews/list.md) | `GET /v1/trustpilot/companies/reviews/list` | App or business review list | $0.0020 / call |

### Airbnb

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list.md) | `GET /v1/airbnb/listings/reviews/list` | App or business review list | $0.0030 / call |

### Tripadvisor

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Tripadvisor reviews](https://dataxapi.com/apis/tripadvisor/places/reviews/list.md) | `GET /v1/tripadvisor/places/reviews/list` | App or business review list | $0.0009 / call |

### Yelp

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Yelp reviews](https://dataxapi.com/apis/yelp/places/reviews/list.md) | `GET /v1/yelp/places/reviews/list` | App or business review list | $0.0003 / call |

## Example

One item from `app_store.apps.reviews.list`, as recorded 2026-12-17 23:39 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1162216959062708",
  "parent_id": "1455806316598286",
  "text": "The instructions were clear and easy to follow.",
  "rating": 5,
  "title": "Easy to follow",
  "published_at": "2026-12-16T13:42:02.000Z",
  "version": "3.8.2"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/app_store/apps/reviews/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/business_review/)
