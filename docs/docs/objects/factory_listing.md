# Factory listing object

The Factory listing object has 10 fields and is returned by 1 endpoint on 1688. A call costs $0.0200. It is a preview structure and may still change.

For machines: [factory_listing schema](https://dataxapi.com/openapi.json#/components/schemas/factory_listing), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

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
| `is_sponsored` | yes/no | `compact` | Sponsored listing |
| `rank` | integer | `compact` | Position including sponsored listings |

## Endpoints that return Factory listing

### 1688

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search.md) | `GET /v1/alibaba_1688/factories/search` | Factory listing list | $0.0200 / call |

## Example

One item from `alibaba_1688.factories.search`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "member_id": "b2b-e5eef42ad28a1220da",
  "shop_name": "一日三餐厨房旗舰店",
  "location": "邢台",
  "main_products": [
    "营地推车",
    "野营折叠桌椅",
    // … 1 more
  ],
  "factory_area_m2": 1500,
  "employee_count": 19,
  "trust_pass_years": 2,
  "url": "https://www.dataxapi.com/examples/1803928521782311",
  "is_sponsored": true,
  "rank": 1
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/alibaba_1688/factories/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/factory_listing/)
