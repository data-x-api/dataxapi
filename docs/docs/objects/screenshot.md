# Full-page screenshot object

The Full-page screenshot object has 5 fields and is returned by 1 endpoint on Web. A call costs $0.00234. It is a preview structure and may still change.

For machines: [screenshot schema](https://dataxapi.com/openapi.json#/components/schemas/screenshot), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `url` | link | `compact` | URL |
| `final_url` | link | `compact` | Final URL |
| `image_base64` | text | `compact` | Base64-encoded full-page PNG |
| `width` | integer | `compact` | Width |
| `height` | integer | `compact` | Height |

## Endpoints that return Full-page screenshot

### Web

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get.md) | `GET /v1/web/screenshots/get` | Full-page screenshot | $0.00234 / call |

## Example

One item from `web.screenshots.get`, as recorded 2026-12-18 09:09 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "url": "https://example.org/",
  "final_url": "https://example.org/",
  "image_base64": "iVBORw0KGgoAAAANSUhEUgAABQAAAAQ4AQAAAAB+wUwuAAAC70lEQVR42u3asRHAMBDDsN9/6WSFNOY5NjQBKlaaZ/MNICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4B3A+TxAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMCzgBsMEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ8BLgLB8g4M+BMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICLgA6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQE7IGOPYCAMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICNgDHXsAAWUGEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBCwBzr2AALKDCAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgYA907AEElBlAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMAe6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBDwD+AKL0jACri5FSAAAAABJRU5ErkJggg==",
  "width": 1280,
  "height": 1080
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/web/screenshots/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/screenshot/)
