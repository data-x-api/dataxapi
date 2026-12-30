# Job object

The Job object has 8 fields and is returned by 1 endpoint on LinkedIn. A call costs $0.0008. It is a preview structure and may still change.

For machines: [job schema](https://dataxapi.com/openapi.json#/components/schemas/job), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

A Job is one opening on a platform's jobs board, as its job search lists it: the title, the company hiring and where the work is, with the listing's own `id` and link.

`company.username` is the hiring company's handle on LinkedIn: it goes unchanged to the company page and company posts endpoints, which return the company as an Account. A job is no Post: it has no author, text or counts.

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | ID of the listing: the number in its link |
| `url` | link | `compact` | Link to the listing's page |
| `title` | text | `compact` | Title of the job, as the employer wrote it |
| `company` | object | `compact` | The company hiring |
| `company.name` | text | `compact` | Name of the company |
| `company.username` | text | `compact` | The company's handle on the platform; pass it unchanged to the company page endpoint |
| `company.url` | link | `standard` | The company's page on the platform |
| `company.logo_url` | link | `standard` | The company's logo |
| `location` | text | `compact` | Where the work is, as the platform words it |

## Endpoints that return Job

### LinkedIn

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn job search](https://dataxapi.com/apis/linkedin/jobs/search.md) | `GET /v1/linkedin/jobs/search` | Job list | $0.0008 / call |

## Example

One item from `linkedin.jobs.search`, as recorded 2026-12-02 06:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "4079857869",
  "url": "https://www.linkedin.com/jobs/view/4079857869/",
  "title": "Lead Data Engineer",
  "company": {
    "name": "Pine & Oak Home",
    "username": "pine-and-oak-home",
    "url": "https://www.linkedin.com/company/pine-and-oak-home/",
    "logo_url": "https://media.licdn.com/dms/image/v2/yF9j02OiRTd2dtfk/profile-displayphoto-shrink_100_100/0/"
  },
  "location": "London"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/linkedin/jobs/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/job/)
