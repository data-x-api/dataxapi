# Group-buy offer object

The Group-buy offer object has 13 fields and is returned by 1 endpoint on Pinduoduo. A call costs $0.0120. It is a preview structure and may still change.

For machines: [group_offer schema](https://dataxapi.com/openapi.json#/components/schemas/group_offer), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Product ID |
| `title` | text | `compact` | Product title |
| `url` | link | `compact` | Product URL |
| `price` | amount | `compact` | Group price |
| `currency` | text | `compact` | Currency |
| `images` | list of link | `compact` | Product images |
| `display_price` | amount | `compact` | Price displayed after coupons |
| `has_coupon` | yes/no | `compact` | Coupon flag |
| `sales_count_label` | text | `compact` | Sales label |
| `display_sales_count` | integer | `compact` | Displayed units |
| `display_sales_count_estimated` | yes/no | `compact` | Whether displayed units are estimated |
| `shop_id` | text | `compact` | Shop ID |
| `shop_name` | text | `compact` | Shop name |

## Endpoints that return Group-buy offer

### Pinduoduo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search.md) | `GET /v1/pinduoduo/products/search` | Group-buy offer list | $0.0120 / call |

## Example

One item from `pinduoduo.products.search`, as recorded 2026-12-29 18:50 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "148612982652",
  "title": "实测一个月露营推车，结论有点意外",
  "url": "https://www.dataxapi.com/examples/148612982652",
  "price": "45.68",
  "currency": "CNY",
  "images": ["https://images.dataxapi.com/examples/2975f7263762818d.jpg"],
  "display_price": "45.68",
  "has_coupon": false,
  "sales_count_label": "34.5万+",
  "display_sales_count": 345000,
  "display_sales_count_estimated": true,
  "shop_id": "106093137566",
  "shop_name": "木与光家居旗舰店"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/pinduoduo/products/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/group_offer/)
