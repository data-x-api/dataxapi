# Factory profile object

The Factory profile object has 17 fields and is returned by 1 endpoint on 1688. A call costs $0.0030. It is a preview structure and may still change.

For machines: [factory_profile schema](https://dataxapi.com/openapi.json#/components/schemas/factory_profile), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `member_id` | text | `compact` | Factory member ID |
| `shop_name` | text | `compact` | Store name |
| `location` | text | `compact` | Location |
| `main_products` | list of text | `compact` | Main products |
| `factory_area_m2` | number | `compact` | Floor area in square metres |
| `employee_count` | integer | `compact` | Employee count |
| `trust_pass_years` | integer | `compact` | Years in TrustPass |
| `url` | link | `compact` | Storefront |
| `is_factory` | yes/no | `compact` | Factory flag |
| `established_at` | text | `compact` | Establishment date |
| `production_line_count` | integer | `compact` | Production lines |
| `equipment` | list of object | `compact` | Equipment |
| `equipment[].name` | text | `compact` | Equipment |
| `equipment[].model` | text | `compact` | Model |
| `equipment[].count` | integer | `compact` | Units |
| `processing_modes` | list of text | `compact` | Processing services |
| `annual_trade_volume_label` | text | `compact` | Annual trade volume bracket |
| `minimum_order` | text | `compact` | Minimum order label |

## Endpoints that return Factory profile

### 1688

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get.md) | `GET /v1/alibaba_1688/factories/get` | Factory profile | $0.0030 / call |

## Example

One item from `alibaba_1688.factories.get`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "member_id": "b2b-22211672588606e7aa",
  "shop_name": "轻山户外旗舰店",
  "location": "邢台",
  "main_products": [
    "营地推车",
    "野营折叠桌椅",
    // … 1 more
  ],
  "factory_area_m2": 1500,
  "employee_count": 19,
  "trust_pass_years": 2,
  "url": "https://www.dataxapi.com/examples/1674803981092473",
  "is_factory": true,
  "established_at": "2025-11-06",
  "production_line_count": 1,
  "equipment": [
    { "name": "铆钉机", "model": "大中小", "count": 50 }
  ],
  "processing_modes": [
    "清加工",
    "来样加工",
    // … 2 more
  ],
  "annual_trade_volume_label": "2000万以上",
  "minimum_order": "1个"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/alibaba_1688/factories/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/factory_profile/)
