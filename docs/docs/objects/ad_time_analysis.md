# Ad time analysis object

The Ad time analysis object has 8 fields and is returned by 1 endpoint on TikTok. A call costs $0.0020. It is a preview structure and may still change.

For machines: [ad_time_analysis schema](https://dataxapi.com/openapi.json#/components/schemas/ad_time_analysis), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

An Ad time analysis is one TikTok Creative Center Top Ad second by second, as the material's page shows it under "Interactive time analysis": one metric at each second of the video in `seconds`, the seconds the Creative Center marks in `highlights`, and the material's `percentile` in its industry, with `percentile_of` saying of what.

`id` is the material's ID, the same one the Top Ads search gives and the Top Ad detail takes, which returns the material itself as an Ad.

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | The ad material's ID |
| `metric` | text | `compact` | Which metric the curve is of: click-through rate, conversion rate, clicks, conversions or viewer retention: `ctr`, `cvr`, `clicks`, `conversions`, `retention` |
| `duration` | number | `compact` | Length of the video analysed, in seconds |
| `seconds` | list of object | `compact` | The value at each second of the video, from second 0 |
| `seconds[].second` | integer | `compact` | The second of the video |
| `seconds[].value` | number | `compact` | The value at that second, 0 to 1: for click-through rate, conversion rate, clicks and conversions, against the video's highest second (which is 1); for retention, the share of viewers still watching at that second (1 at second 0) |
| `highlights` | list of integer | `compact` | The seconds the Creative Center marks as highlights; none for retention |
| `percentile` | number | `compact` | Where the material stands in its industry, 0 to 1: 0.99 is the material page's "Top 99% of the industry average"; percentile_of says of what |
| `percentile_of` | text | `compact` | What the percentile is of: the metric itself, but for retention, where it is of impressions: `ctr`, `cvr`, `clicks`, `conversions`, `impressions` |

## Endpoints that return Ad time analysis

### TikTok

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics.md) | `GET /v1/tiktok/creative_center/ads/metrics` | Ad time analysis | $0.0020 / call |

## Example

One item from `tiktok.creative_center.ads.metrics`, as recorded 2026-12-03 16:57 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "7164248178645530613",
  "metric": "ctr",
  "duration": 36,
  "seconds": [
    { "second": 0, "value": 0.10526315789473685 },
    { "second": 1, "value": 0.2030075187969925 },
    // … 34 more
  ],
  "highlights": [
    14,
    24,
    // … 1 more
  ],
  "percentile": 0.99,
  "percentile_of": "ctr"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/ad_time_analysis/)
