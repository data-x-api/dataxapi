# Website audience object

The Website audience object has 10 fields and is returned by 1 endpoint on Similarweb. A call costs $0.0020. It is a preview structure and may still change.

For machines: [site_audience schema](https://dataxapi.com/openapi.json#/components/schemas/site_audience), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `domain` | text | `compact` | Domain |
| `snapshot` | time | `compact` | Reporting month |
| `male_share` | number | `compact` | Share of men (0 to 1); null if unknown |
| `female_share` | number | `compact` | Share of women (0 to 1); null if unknown |
| `age_distribution` | list of object | `compact` | Visitors aged 18 and over in six age groups, youngest first; null if unknown |
| `age_distribution[].min_age` | integer | `compact` | Youngest age in the group |
| `age_distribution[].max_age` | integer | `compact` | Oldest age in the group; null for 65 and over |
| `age_distribution[].share` | number | `compact` | Share of visitors (0 to 1) |
| `interested_websites` | list of text | `compact` | Other websites these visitors go to, five at most |
| `interested_topics` | list of text | `compact` | Topics these visitors are interested in, five at most |
| `interested_categories` | list of text | `compact` | Site categories these visitors browse, as group/category, five at most |

## Endpoints that return Website audience

### Similarweb

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get.md) | `POST /v1/similarweb/sites/audience/get` | Website audience | $0.0020 / call |

## Example

One item from `similarweb.sites.audience.get`, as recorded 2026-12-24 16:51 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "domain": "example.org",
  "snapshot": "2026-11-01T00:00:00.000Z",
  "male_share": 0.6582982392491744,
  "female_share": 0.3417017607508256,
  "age_distribution": [
    { "min_age": 18, "max_age": 24, "share": 0.27199773188561316 },
    { "min_age": 25, "max_age": 34, "share": 0.3051343636294833 },
    // … 4 more
  ],
  "interested_websites": [
    "news.example.com",
    "news.example.com",
    // … 3 more
  ],
  "interested_topics": [
    "programming",
    "programming",
    // … 3 more
  ],
  "interested_categories": [
    "computers_electronics_and_technology/programming_and_developer_software",
    "computers_electronics_and_technology/programming_and_developer_software",
    // … 3 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/similarweb/sites/audience/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/site_audience/)
