# Page SEO audit object

The Page SEO audit object has 22 fields and is returned by 1 endpoint on Web. A call costs $0.0010. It is a preview structure and may still change.

For machines: [page_audit schema](https://dataxapi.com/openapi.json#/components/schemas/page_audit), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `url` | link | `compact` | The address audited |
| `final_url` | link | `compact` | Where the site's redirects lead |
| `score` | number | `compact` | SEO score, 0 to 100 |
| `status_code` | integer | `compact` | HTTP status of the page |
| `title` | text | `compact` | Title |
| `title_length` | integer | `compact` | Characters in the title |
| `description` | text | `compact` | Meta description; null where there is none |
| `description_length` | integer | `compact` | Characters in the description |
| `canonical` | link | `compact` | Canonical address; null where there is none |
| `headings` | list of object | `compact` | Headings by level |
| `headings[].level` | integer | `compact` | Level, 1 to 6 |
| `headings[].texts` | list of text | `compact` | Headings of that level |
| `words` | integer | `compact` | Words of text; for Chinese or Japanese, characters is the better figure |
| `characters` | integer | `compact` | Characters of text |
| `internal_links` | integer | `compact` | Links to the same site |
| `external_links` | integer | `compact` | Links to other sites |
| `images` | integer | `compact` | Images |
| `size_bytes` | integer | `compact` | Size of the page's HTML, in bytes |
| `load_ms` | integer | `compact` | Time to fetch that HTML, in milliseconds |
| `failed_checks` | list of object | `compact` | Checks the page failed; an empty list when it passed them all |
| `failed_checks[].check` | text | `compact` | Name of the check: `not_https`, `no_title`, `title_too_long`, `title_too_short`, `duplicate_title_tag`, `title_unrelated`, `no_description`, `description_unrelated`, `duplicate_meta_tags`, `no_h1`, `no_image_alt`, `no_image_title`, `no_favicon`, `too_little_text`, `too_much_text`, `low_text_share`, `high_text_share`, `hard_to_read`, `placeholder_text`, `slow_load`, `slow_server`, `render_blocking`, `not_compressed`, `page_too_small`, `page_too_large`, `over_3mb`, `no_doctype`, `no_charset`, `deprecated_tags`, `meta_refresh`, `links_to_http`, `uses_flash`, `uses_frames`, `url_not_friendly` |
| `failed_checks[].problem` | text | `compact` | What is wrong, in English |
| `failed_checks[].problem_zh` | text | `compact` | What is wrong, in Chinese |
| `checked_at` | time | `compact` | When it was checked |

## Endpoints that return Page SEO audit

### Web

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get.md) | `GET /v1/web/pages/audit/get` | Page SEO audit | $0.0010 / call |

## Example

One item from `web.pages.audit.get`, as recorded 2026-12-26 13:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "url": "https://example.org/",
  "final_url": "https://example.org/",
  "score": 98.17,
  "status_code": 200,
  "title": "Example Domain Guides",
  "title_length": 21,
  "description": "How to use example domains in documents and in tests",
  "description_length": 52,
  "canonical": null,
  "headings": [
    {
      "level": 1,
      "texts": [
        "Example domains",
        "When to use one",
        // … 3 more
      ]
    },
    {
      "level": 2,
      "texts": [
        "Example domains",
        "When to use one",
        // … 7 more
      ]
    }
  ],
  "words": 516,
  "characters": 3382,
  "internal_links": 66,
  "external_links": 66,
  "images": 1,
  "size_bytes": 51970,
  "load_ms": 25,
  "failed_checks": [
    {
      "check": "title_too_short",
      "problem": "The title is too short",
      "problem_zh": "标题太短"
    },
    {
      "check": "no_image_title",
      "problem": "Images without a title attribute",
      "problem_zh": "有图片没写 title 属性"
    },
    // … 2 more
  ],
  "checked_at": "2026-12-26T13:48:30.000Z"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/web/pages/audit/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/page_audit/)
