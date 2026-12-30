# Shopping answer object

The Shopping answer object has 11 fields and is returned by 1 endpoint on Qwen. A call costs $0.0600. It is a preview structure and may still change.

For machines: [shopping_answer schema](https://dataxapi.com/openapi.json#/components/schemas/shopping_answer), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `question` | text | `compact` | Shopping question |
| `answer` | text | `compact` | Full answer |
| `cards` | list of object | `compact` | Product cards in answer order |
| `cards[].item_id` | text | `compact` | Product ID |
| `cards[].title` | text | `compact` | Product title |
| `cards[].shop_name` | text | `compact` | Store name |
| `cards[].price` | text | `compact` | Price text |
| `cards[].origin_price` | text | `compact` | Original price label |
| `cards[].sales` | text | `compact` | Sales label |
| `cards[].pos` | integer | `compact` | Zero-based position |
| `cards[].image` | link | `compact` | Product image |
| `cards[].url` | link | `compact` | Product URL |

## Endpoints that return Shopping answer

### Qwen

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get.md) | `POST /v1/qwen/shopping/get` | Shopping answer | $0.0600 / call |

## Example

One item from `qwen.shopping.get`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "question": "家用咖啡机推荐哪款性价比高",
  "answer": "家用咖啡机可以先按台面大小和每天杯数选。只冲一杯可以看松桥小型款，常做拿铁可以比较带蒸汽棒的款式。",
  "cards": [
    {
      "item_id": "113250292323",
      "title": "松桥家用咖啡机 1 型",
      "shop_name": "Pine & Oak Home旗舰店",
      "price": "1098.30",
      "origin_price": "￥2999",
      "sales": "2000+人付款",
      "pos": 0,
      "image": "https://www.dataxapi.com/examples/1928090812886626",
      "url": "https://www.dataxapi.com/examples/1017725362176602"
    },
    {
      "item_id": "190022476330",
      "title": "松桥家用咖啡机 2 型",
      "shop_name": "Lumen Outdoor旗舰店",
      "price": "538.99",
      "origin_price": "￥1599",
      "sales": "1000+人付款",
      "pos": 1,
      "image": "https://www.dataxapi.com/examples/1791329639150239",
      "url": "https://www.dataxapi.com/examples/1853101147377733"
    },
    // … 2 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/qwen/shopping/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/shopping_answer/)
