# Domain SEO overview object

The Domain SEO overview object has 23 fields and is returned by 1 endpoint on Semrush. A call costs $0.0080. It is a preview structure and may still change.

For machines: [domain_overview schema](https://dataxapi.com/openapi.json#/components/schemas/domain_overview), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `domain` | text | `compact` | The domain asked about |
| `region` | text | `compact` | Country or region the search figures are for, two uppercase letters |
| `authority_score` | integer | `compact` | Authority Score, 0 to 100 |
| `organic_traffic` | integer | `compact` | Estimated monthly visits from organic search |
| `organic_keywords` | integer | `compact` | Keywords it ranks for organically |
| `organic_traffic_value_usd` | number | `compact` | What that organic traffic would cost a month as ads, in US dollars |
| `paid_traffic` | integer | `compact` | Estimated monthly visits from search ads |
| `paid_keywords` | integer | `compact` | Keywords it buys search ads on |
| `paid_traffic_cost_usd` | number | `compact` | Estimated monthly spend on search ads, in US dollars |
| `backlinks` | integer | `compact` | Backlinks |
| `follow_backlinks` | integer | `standard` | Follow backlinks |
| `nofollow_backlinks` | integer | `standard` | Nofollow backlinks |
| `referring_domains` | integer | `compact` | Websites that link to it |
| `ai_visibility` | integer | `compact` | Visibility score in AI answers, 0 to 100 |
| `top_region` | text | `compact` | Country or region that brings it the most organic traffic, two uppercase letters |
| `top_keywords` | list of object | `compact` | The organic keywords that bring the most traffic, up to 10 |
| `top_keywords[].keyword` | text | `compact` | Keyword |
| `top_keywords[].position` | integer | `compact` | Organic position |
| `top_keywords[].volume` | integer | `compact` | Monthly searches |
| `top_keywords[].traffic` | integer | `compact` | Estimated monthly visits it brings |
| `top_keywords[].difficulty` | integer | `compact` | Difficulty, 0 to 100 |
| `top_keywords[].cpc_usd` | number | `standard` | Average cost per click, in US dollars |
| `top_keywords[].intents` | list of text | `standard` | Search intent: `informational`, `navigational`, `commercial`, `transactional` |
| `top_keywords[].url` | link | `compact` | The page that ranks |

## Endpoints that return Domain SEO overview

### Semrush

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics.md) | `GET /v1/semrush/domains/metrics` | Domain SEO overview | $0.0080 / call |

## Example

One item from `semrush.domains.metrics`, as recorded 2026-12-26 07:32 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "domain": "example.org",
  "region": "US",
  "authority_score": 100,
  "organic_traffic": 16989973,
  "organic_keywords": 6196703,
  "organic_traffic_value_usd": 27271148,
  "paid_traffic": 9860,
  "paid_keywords": 209,
  "paid_traffic_cost_usd": 69895,
  "backlinks": 5986692838,
  "follow_backlinks": 5132476648,
  "nofollow_backlinks": 846214518,
  "referring_domains": 4744151,
  "ai_visibility": 62,
  "top_region": "US",
  "top_keywords": [
    {
      "keyword": "example domain",
      "position": 1,
      "volume": 1500000,
      "traffic": 1200000,
      "difficulty": 91,
      "cpc_usd": 3.44,
      "intents": [],
      "url": "https://www.dataxapi.com/examples/1107501121939601"
    },
    {
      "keyword": "example org",
      "position": 1,
      "volume": 1220000,
      "traffic": 161040,
      "difficulty": 42,
      "cpc_usd": 0.01,
      "intents": ["navigational"],
      "url": "https://www.dataxapi.com/examples/1125779839944754"
    },
    // … 5 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/semrush/domains/metrics.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/domain_overview/)
