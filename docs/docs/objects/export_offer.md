# Alibaba.com offer object

The Alibaba.com offer object has 21 fields and is returned by 1 endpoint on Alibaba.com. A call costs $0.0020. It is a preview structure and may still change.

For machines: [export_offer schema](https://dataxapi.com/openapi.json#/components/schemas/export_offer), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Product ID |
| `title` | text | `compact` | Product title |
| `url` | link | `compact` | Product URL |
| `price` | amount | `compact` | Unit price |
| `currency` | text | `compact` | Currency |
| `images` | list of link | `compact` | Product images |
| `price_type` | text | `compact` | Pricing model, tiered or by_sku: `tiered`, `by_sku` |
| `price_min` | amount | `compact` | Lowest unit price |
| `price_max` | amount | `compact` | Highest unit price |
| `price_tiers` | list of object | `compact` | Volume pricing |
| `price_tiers[].min_quantity` | integer | `compact` | Lower quantity |
| `price_tiers[].max_quantity` | integer | `compact` | Upper quantity |
| `price_tiers[].price` | amount | `compact` | Unit price |
| `skus` | list of object | `compact` | SKU options |
| `skus[].sku_id` | text | `compact` | SKU ID |
| `skus[].options` | list of text | `compact` | Options and values |
| `minimum_order` | integer | `compact` | Minimum order quantity |
| `unit` | text | `compact` | Unit |
| `ship_from` | text | `compact` | Dispatch country code |
| `lead_times` | list of object | `compact` | Lead times by quantity |
| `lead_times[].min_quantity` | integer | `compact` | Lower quantity |
| `lead_times[].max_quantity` | integer | `compact` | Upper quantity |
| `lead_times[].days` | integer | `compact` | Days to dispatch |
| `video` | link | `compact` | Video URL |

## Endpoints that return Alibaba.com offer

### Alibaba.com

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Alibaba.com product details](https://dataxapi.com/apis/alibaba/products/get.md) | `GET /v1/alibaba/products/get` | Alibaba.com offer | $0.0020 / call |

## Example

One item from `alibaba.products.get`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1942685320829262",
  "title": "Weekend hiking: a beginner's guide in 8 minutes",
  "url": "https://www.dataxapi.com/examples/1942685320829262",
  "price": "0.35",
  "currency": "USD",
  "images": [
    "https://images.dataxapi.com/examples/7a660389b0e75435.jpg",
    "https://images.dataxapi.com/examples/f7045fa110b5e027.jpg",
    // … 3 more
  ],
  "price_type": "tiered",
  "price_min": "0.35",
  "price_max": "0.85",
  "price_tiers": [
    { "min_quantity": 11, "max_quantity": 49, "price": "0.85" },
    { "min_quantity": 50, "max_quantity": 99, "price": "0.75" },
    // … 2 more
  ],
  "skus": [
    {
      "sku_id": "110776510408",
      "options": ["Color: Brown"]
    }
  ],
  "minimum_order": 11,
  "unit": "piece",
  "ship_from": "CN",
  "lead_times": [
    { "min_quantity": 1, "max_quantity": 1000, "days": 7 }
  ],
  "video": null
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/alibaba/products/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/export_offer/)
