# Web search result object

6 endpoints on 5 platforms return the Web search result object with the same 7 fields, so code written for one platform reads the others unchanged. A call costs from $0.0009. It is a preview structure and may still change.

For machines: [web_result schema](https://dataxapi.com/openapi.json#/components/schemas/web_result), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `url` | link | `compact` | Page link |
| `title` | text | `compact` | Title |
| `position` | integer | `compact` | Position on this page, starting at one |
| `snippet` | text | `standard` | Result snippet |
| `published_at` | time | `compact` | When the page was published; null where the source does not say |
| `excerpt` | text | `standard` | Passage of the page's text on the query, up to about 2,000 characters, in Markdown |
| `related_searches` | list of text | `standard` | Related searches Google shows on this page; they are the page's, so only the first result carries them and the rest are null |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `published_at` | DuckDuckGo, Brave, Google Search |
| `excerpt` | DuckDuckGo, Brave, Google Search, Bing |
| `related_searches` | Web, DuckDuckGo, Brave, Bing |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Web search result

### Web

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Web search](https://dataxapi.com/apis/web/results/search.md) | `GET /v1/web/results/search` | Web search result list | $0.0015 / call |

### DuckDuckGo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search.md) | `GET /v1/duckduckgo/results/search` | Web search result list | $0.0015 / call |

### Brave

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Brave search results](https://dataxapi.com/apis/brave/results/search.md) | `GET /v1/brave/results/search` | Web search result list | $0.0013 / call |

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google search results](https://dataxapi.com/apis/google_search/results/search.md) | `GET /v1/google_search/results/search` | Web search result list | $0.0009 / call |
| [Google Videos search](https://dataxapi.com/apis/google_search/videos/search.md) | `GET /v1/google_search/videos/search` | Web search result list | $0.0015 / call |

### Bing

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Bing web results](https://dataxapi.com/apis/bing/results/search.md) | `GET /v1/bing/results/search` | Web search result list | $0.0013 / call |

## Example

One item from `web.results.search`, as recorded 2026-12-24 21:45 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "url": "https://www.dataxapi.com/examples/1580576369392509",
  "title": "Ceramic pour over, explained start to finish",
  "position": 1,
  "snippet": "Everything I wish I knew about ceramic pour over before starting.",
  "published_at": null,
  "excerpt": "Everything I wish I knew about ceramic pour over before starting. Ceramic pour over from last night, no filter. Settings in the comments. Three things nobody tells you about ceramic pour over. My honest take on ceramic pour over, a month in."
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/web/results/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/web_result/)
