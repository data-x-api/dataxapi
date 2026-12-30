# Job vacancy object

5 endpoints on 4 platforms return the Job vacancy object with the same 13 fields, so code written for one platform reads the others unchanged. A call costs from $0.0003. It is a preview structure and may still change.

For machines: [vacancy schema](https://dataxapi.com/openapi.json#/components/schemas/vacancy), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Id |
| `title` | text | `compact` | Title |
| `company` | text | `compact` | Company |
| `parent_id` | text | `compact` | Company ID |
| `location` | text | `compact` | Location |
| `url` | link | `compact` | Job URL |
| `description` | text | `standard` | Description |
| `apply_urls` | list of link | `compact` | Application URLs |
| `salary_min` | amount | `compact` | Salary min |
| `salary_max` | amount | `compact` | Salary max |
| `currency` | text | `compact` | Currency |
| `period` | text | `compact` | Period |
| `published_at` | time | `compact` | Published at |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `parent_id` | Google Search, LinkedIn, Indeed |
| `url` | Google Search, Glassdoor |
| `salary_min` | Google Search, LinkedIn |
| `salary_max` | Google Search, LinkedIn |
| `currency` | Google Search, LinkedIn |
| `period` | Google Search, LinkedIn |
| `published_at` | Google Search, Glassdoor |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Job vacancy

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search.md) | `GET /v1/google_search/jobs/search` | Job vacancy list | $0.0020 / call |

### LinkedIn

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get.md) | `GET /v1/linkedin/jobs/get` | Job vacancy | $0.0030 / call |

### Indeed

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get.md) | `GET /v1/indeed/jobs/get` | Job vacancy | $0.0020 / call |
| [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search.md) | `GET /v1/indeed/jobs/search` | Job vacancy list | $0.0003 / call |

### Glassdoor

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Glassdoor jobs by company](https://dataxapi.com/apis/glassdoor/jobs/search.md) | `GET /v1/glassdoor/jobs/search` | Job vacancy list | $0.0030 / call |

## Example

One item from `google_search.jobs.search`, as recorded 2026-12-17 23:39 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1354652358357828",
  "title": "Coffee Operations Manager",
  "company": "Mill Works Coffee",
  "location": "Chicago, IL",
  "description": "Manage roasting schedules, train baristas and coordinate deliveries to the café.",
  "apply_urls": [
    "https://jobs.example.org/1354652358357828/apply/0",
    "https://jobs.example.org/1354652358357828/apply/1",
    // … 6 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_search/jobs/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/vacancy/)
