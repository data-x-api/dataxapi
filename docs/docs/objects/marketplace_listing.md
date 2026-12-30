# Marketplace listing object

The Marketplace listing object has 12 fields and is returned by 1 endpoint on Facebook. A call costs $0.0020. It is a preview structure and may still change.

For machines: [marketplace_listing schema](https://dataxapi.com/openapi.json#/components/schemas/marketplace_listing), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Listing ID |
| `url` | link | `compact` | Listing URL |
| `title` | text | `compact` | Title |
| `description` | text | `standard` | Description |
| `price` | amount | `compact` | Asking price |
| `currency` | text | `compact` | Currency |
| `condition` | text | `compact` | Condition |
| `location` | text | `compact` | Location |
| `sold` | yes/no | `compact` | Sold |
| `pending` | yes/no | `compact` | Pending |
| `published_at` | time | `compact` | Listed at |
| `images` | list of link | `standard` | Image URLs |

## Endpoints that return Marketplace listing

### Facebook

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Facebook Marketplace listing details](https://dataxapi.com/apis/facebook/marketplace/products/get.md) | `GET /v1/facebook/marketplace/products/get` | Marketplace listing | $0.0020 / call |

## Example

One item from `facebook.marketplace.products.get`, as recorded 2026-12-19 11:20 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1560060587441536",
  "url": "https://www.facebook.com/100023297005543/posts/1560060587441536",
  "title": "Weekend hiking: a beginner's guide in 8 minutes",
  "description": "Three things nobody tells you about weekend hiking.",
  "price": "55",
  "currency": "USD",
  "condition": "Used - Good",
  "location": "Portland, OR",
  "sold": false,
  "pending": false,
  "published_at": "2026-09-20T19:07:56.000Z",
  "images": [
    "https://scontent.xx.fbcdn.net/v/t39.35426-6/495611484_176368119095486_n.jpg",
    "https://scontent.xx.fbcdn.net/v/t39.35426-6/476985655_159725211038813_n.jpg",
    // … 1 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/facebook/marketplace/products/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/marketplace_listing/)
