# Keyword metrics object

4 endpoints on 3 platforms return the Keyword metrics object with the same 21 fields, so code written for one platform reads the others unchanged. A call costs from $0.0080. It is a preview structure and may still change.

For machines: [keyword_metrics schema](https://dataxapi.com/openapi.json#/components/schemas/keyword_metrics), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `keyword` | text | `compact` | The keyword |
| `region` | text | `compact` | Country or region the figures are for, two uppercase letters |
| `volume` | integer | `compact` | Monthly searches |
| `difficulty` | integer | `compact` | How hard it is to rank in the organic top 10, 0 to 100 |
| `cpc_usd` | number | `compact` | Average cost per click of a search ad, in US dollars |
| `referring_domains_needed` | integer | `compact` | About how many websites must link to a page for it to reach the top 10 |
| `referring_domains_median` | integer | `compact` | Median number of websites linking to the pages that rank now |
| `competition` | number | `compact` | Competition among advertisers, 0 to 1 |
| `competition_level` | text | `compact` | Competition among advertisers: low, medium or high: `low`, `medium`, `high` |
| `bid_low_usd` | number | `standard` | Low end of what advertisers bid to be above the results, in US dollars |
| `bid_high_usd` | number | `standard` | High end of what advertisers bid to be above the results, in US dollars |
| `monthly` | list of object | `standard` | Searches in each of the last 12 months, the oldest first |
| `monthly[].month` | text | `standard` | Year and month, such as 2026-11 |
| `monthly[].volume` | integer | `standard` | Searches that month |
| `intents` | list of text | `compact` | Search intent: informational, navigational, commercial or transactional: `informational`, `navigational`, `commercial`, `transactional` |
| `related_keywords` | list of object | `compact` | Related keywords, up to 30, the most searched first |
| `related_keywords[].keyword` | text | `compact` | Keyword |
| `related_keywords[].volume` | integer | `compact` | Monthly searches |
| `related_keywords[].difficulty` | integer | `compact` | Difficulty, 0 to 100; null where there is no figure |
| `questions` | list of object | `compact` | Questions people search, up to 30, the most searched first |
| `questions[].keyword` | text | `compact` | Keyword |
| `questions[].volume` | integer | `compact` | Monthly searches |
| `questions[].difficulty` | integer | `compact` | Difficulty, 0 to 100; null where there is no figure |
| `updated_at` | time | `compact` | When the figures were updated |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `referring_domains_needed` | SEO data, Semrush |
| `referring_domains_median` | SEO data, Ahrefs |
| `competition` | SEO data, Ahrefs |
| `competition_level` | Ahrefs, Semrush |
| `bid_low_usd` | Ahrefs, Semrush |
| `bid_high_usd` | Ahrefs, Semrush |
| `monthly[].month` | Ahrefs, Semrush |
| `monthly[].volume` | Ahrefs, Semrush |
| `intents` | Ahrefs |
| `related_keywords[].keyword` | SEO data, Ahrefs |
| `related_keywords[].volume` | SEO data, Ahrefs |
| `related_keywords[].difficulty` | SEO data, Ahrefs |
| `questions[].keyword` | SEO data, Ahrefs |
| `questions[].volume` | SEO data, Ahrefs |
| `questions[].difficulty` | SEO data, Ahrefs |
| `updated_at` | Semrush |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Keyword metrics

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list.md) | `POST /v1/seo/keywords/metrics/list` | Keyword metrics list | $0.0450 / call |
| [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list.md) | `GET /v1/seo/keywords/suggestions/list` | Keyword metrics list | $0.0450 / call |

### Ahrefs

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics.md) | `GET /v1/ahrefs/keywords/metrics` | Keyword metrics | $0.0080 / call |

### Semrush

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics.md) | `GET /v1/semrush/keywords/metrics` | Keyword metrics | $0.0080 / call |

## Example

One item from `seo.keywords.metrics.list`, as recorded 2026-12-26 09:22 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "keyword": "weekend hiking",
  "region": "US",
  "volume": 12100,
  "difficulty": 6,
  "cpc_usd": 1.27,
  "competition_level": "high",
  "bid_low_usd": 0.15,
  "bid_high_usd": 1.48,
  "monthly": [
    { "month": "2025-12", "volume": 6600 },
    { "month": "2026-01", "volume": 6600 },
    // … 10 more
  ],
  "intents": ["commercial"],
  "updated_at": "2026-12-15T09:02:07.000Z"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/seo/keywords/metrics/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/keyword_metrics/)
