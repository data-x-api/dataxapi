# Freelance project object

The Freelance project object has 12 fields and is returned by 1 endpoint on Upwork. A call costs $0.0030. It is a preview structure and may still change.

For machines: [freelance_project schema](https://dataxapi.com/openapi.json#/components/schemas/freelance_project), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Project ID |
| `title` | text | `compact` | Project title |
| `url` | link | `compact` | Project URL |
| `description` | text | `standard` | Project description |
| `contract_type` | text | `compact` | Contract type: `fixed`, `hourly` |
| `budget` | amount | `compact` | Fixed budget |
| `hourly_min` | amount | `compact` | Minimum hourly rate |
| `hourly_max` | amount | `compact` | Maximum hourly rate |
| `currency` | text | `compact` | Currency |
| `published_at` | time | `compact` | Posted at |
| `tags` | list of text | `standard` | Skills |
| `experience` | text | `standard` | Experience level: `entry`, `intermediate`, `expert` |

## Endpoints that return Freelance project

### Upwork

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search.md) | `GET /v1/upwork/jobs/search` | Freelance project list | $0.0030 / call |

## Example

One item from `upwork.jobs.search`, as recorded 2026-12-19 11:19 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1388789776062380",
  "title": "I tried python for 30 days. Here is what happened",
  "url": "https://www.dataxapi.com/examples/1388789776062380",
  "description": "Everything I wish I knew about python before starting.",
  "contract_type": "hourly",
  "budget": null,
  "hourly_min": "10",
  "hourly_max": "30",
  "currency": "USD",
  "published_at": "2026-10-09T23:03:22.000Z",
  "tags": [
    "python",
    "outdoors",
    // … 8 more
  ],
  "experience": "intermediate"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/upwork/jobs/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/freelance_project/)
