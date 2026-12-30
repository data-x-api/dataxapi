# Estimated site visits object

The Estimated site visits object has 29 fields and is returned by 1 endpoint on Similarweb. A call costs $0.0020. It is a preview structure and may still change.

For machines: [site_traffic schema](https://dataxapi.com/openapi.json#/components/schemas/site_traffic), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `domain` | text | `compact` | Domain |
| `snapshot` | time | `compact` | Reporting month |
| `monthly_visits` | number | `compact` | Estimated monthly visits |
| `direct_share` | number | `standard` | Direct visit share (0 to 1) |
| `organic_search_share` | number | `standard` | Organic search share (0 to 1) |
| `paid_search_share` | number | `standard` | Paid search share (0 to 1) |
| `referral_share` | number | `standard` | Referral share (0 to 1) |
| `global_rank` | integer | `compact` | Global rank |
| `bounce_rate` | number | `compact` | Bounce rate (0 to 1) |
| `pages_per_visit` | number | `compact` | Pages per visit |
| `visit_seconds` | number | `compact` | Average visit duration in seconds |
| `visits_history` | list of object | `compact` | Estimated visits in each recent month, oldest first, usually the last three |
| `visits_history[].month` | text | `compact` | Month, such as 2026-11 |
| `visits_history[].visits` | number | `compact` | Estimated visits in the month |
| `top_countries` | list of object | `compact` | The countries or regions that send the most visits, largest first, five at most |
| `top_countries[].country` | text | `compact` | Country or region name |
| `top_countries[].code` | text | `compact` | Two-letter uppercase country or region code |
| `top_countries[].share` | number | `compact` | Share of all visits (0 to 1) |
| `country_code` | text | `compact` | Two-letter code of the main country or region, the one country_rank is for |
| `country_rank` | integer | `compact` | Rank in the main country or region |
| `category` | text | `compact` | Site category, as group/category |
| `category_rank` | integer | `compact` | Rank in its category |
| `organic_social_share` | number | `standard` | Organic social share (0 to 1) |
| `paid_social_share` | number | `standard` | Paid social share (0 to 1) |
| `display_ads_share` | number | `standard` | Display ads share (0 to 1) |
| `email_share` | number | `standard` | Email share (0 to 1) |
| `affiliate_share` | number | `standard` | Affiliate share (0 to 1) |
| `gen_ai_share` | number | `standard` | Share from AI chat tools (0 to 1) |
| `top_keywords` | list of object | `standard` | The search terms that bring the most traffic, five at most |
| `top_keywords[].keyword` | text | `standard` | Search term |
| `top_keywords[].volume` | integer | `standard` | Estimated search volume |
| `top_keywords[].cpc_usd` | number | `standard` | Cost per click in USD |

## Endpoints that return Estimated site visits

### Similarweb

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics.md) | `GET /v1/similarweb/sites/metrics` | Estimated site visits | $0.0020 / call |

## Example

One item from `similarweb.sites.metrics`, as recorded 2026-12-17 23:39 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "domain": "example.org",
  "snapshot": "2026-11-01T00:00:00.000Z",
  "monthly_visits": 10411768,
  "direct_share": 0.3288004864966133,
  "organic_search_share": 0.503302666580568,
  "paid_search_share": 0.00007051531352093819,
  "referral_share": 0.059661099206978235,
  "global_rank": 5762,
  "bounce_rate": 0.45444815795485766,
  "pages_per_visit": 2.7881309558618184,
  "visit_seconds": 137.6975695044914,
  "visits_history": [
    { "month": "2026-09", "visits": 10535583 },
    { "month": "2026-10", "visits": 11209673 },
    // … 1 more
  ],
  "top_countries": [
    {
      "country": "United States",
      "code": "US",
      "share": 0.16783162465651272
    },
    {
      "country": "United Kingdom",
      "code": "GB",
      "share": 0.11427232019343711
    },
    // … 3 more
  ],
  "country_code": "US",
  "country_rank": 7517,
  "category": "computers_electronics_and_technology/programming_and_developer_software",
  "category_rank": 173,
  "organic_social_share": 0.036365666667312585,
  "paid_social_share": 0.00011363208118959846,
  "display_ads_share": 0.0005215106524874367,
  "email_share": 0.003335523818985849,
  "affiliate_share": 0.000004606046345425813,
  "gen_ai_share": 0.06782429313599832,
  "top_keywords": [
    { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
    { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
    // … 3 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/similarweb/sites/metrics.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/site_traffic/)
