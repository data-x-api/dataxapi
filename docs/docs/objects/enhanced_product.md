# Product and placement object

The Product and placement object has 14 fields and is returned by 1 endpoint on Amazon. A call costs $0.00594. It is a preview structure and may still change.

For machines: [enhanced_product schema](https://dataxapi.com/openapi.json#/components/schemas/enhanced_product), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `position` | integer | `compact` | Position |
| `title` | text | `compact` | Title |
| `url` | link | `compact` | URL |
| `product_id` | text | `compact` | Product ID |
| `price` | number | `compact` | Price |
| `price_text` | text | `compact` | Price text |
| `original_price` | number | `compact` | Original price |
| `currency` | text | `compact` | Currency |
| `seller` | text | `compact` | Seller |
| `brand` | text | `compact` | Brand |
| `image_url` | link | `compact` | Image |
| `review_count` | integer | `compact` | Review count |
| `rating` | number | `compact` | Rating |
| `sponsored` | yes/no | `compact` | Sponsored placement |

## Endpoints that return Product and placement

### Amazon

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search.md) | `GET /v1/amazon/enhanced/products/search` | Product and placement list | $0.00594 / call |

## Example

One item from `amazon.enhanced.products.search`, as recorded 2026-12-18 09:15 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "position": 1,
  "title": "Coffee Grinder",
  "url": "https://shop.example.org/products/B0VVCDY4XX",
  "product_id": "B0VVCDY4XX",
  "price": 40.84,
  "price_text": "$40.84",
  "currency": "USD",
  "review_count": 5300,
  "rating": 4.3,
  "sponsored": false
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/amazon/enhanced/products/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/enhanced_product/)
