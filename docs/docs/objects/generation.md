# Generated file object

10 generation endpoints share 11 response fields. Images are billed per image and videos per second.

For machines: [generation schema](https://dataxapi.com/openapi.json#/components/schemas/generation), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | File ID |
| `media_type` | text | `compact` | Media type: `image`, `video` |
| `version` | text | `compact` | Selected version |
| `mime_type` | text | `compact` | MIME type |
| `url` | link | `compact` | Download URL |
| `expires_at` | time | `compact` | File expiry |
| `bytes` | integer | `compact` | File size in bytes |
| `sha256` | text | `compact` | File SHA-256 |
| `width` | integer | `compact` | Width in pixels |
| `height` | integer | `compact` | Height in pixels |
| `seconds` | number | `compact` | Duration in seconds, null for images |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `seconds` | GPT Image, Nano Banana, Seedream |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Generated file

### GPT Image

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [GPT Image API](https://dataxapi.com/apis/gpt_image/images/generate.md) | `POST /v1/gpt_image/images/generate` | Generated file | $0.00474 / image |

### Nano Banana

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Nano Banana API](https://dataxapi.com/apis/nano_banana/images/generate.md) | `POST /v1/nano_banana/images/generate` | Generated file | $0.0336 / image |

### Seedream

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Seedream API](https://dataxapi.com/apis/seedream/images/generate.md) | `POST /v1/seedream/images/generate` | Generated file | $0.0180 / image |

### Seedance

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Seedance API](https://dataxapi.com/apis/seedance/videos/generate.md) | `POST /v1/seedance/videos/generate` | Generated file | $0.03402 / second |

### Wan

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Wan video API](https://dataxapi.com/apis/wan/videos/generate.md) | `POST /v1/wan/videos/generate` | Generated file | $0.0500 / second |

### Hailuo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Hailuo video API](https://dataxapi.com/apis/hailuo/videos/generate.md) | `POST /v1/hailuo/videos/generate` | Generated file | $0.0800 / second |

### MAGI

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [MAGI-2 video API](https://dataxapi.com/apis/magi/videos/generate.md) | `POST /v1/magi/videos/generate` | Generated file | $0.0800 / second |

### Grok

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate.md) | `POST /v1/grok/videos/generate` | Generated file | $0.0300 / second |

### PixVerse

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [PixVerse API](https://dataxapi.com/apis/pixverse/videos/generate.md) | `POST /v1/pixverse/videos/generate` | Generated file | $0.035556 / second |

### Kling

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Kling API](https://dataxapi.com/apis/kling/videos/generate.md) | `POST /v1/kling/videos/generate` | Generated file | $0.0840 / second |

## Example

One item from `gpt_image.images.generate`, as recorded 2026-12-19 09:16 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1127696907758386",
  "media_type": "image",
  "version": "2_6",
  "mime_type": "image/png",
  "url": "https://www.dataxapi.com/examples/1127696907758386",
  "expires_at": "2026-12-26T09:16:47.636Z",
  "bytes": 1183981,
  "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
  "width": 1024,
  "height": 1024
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/gpt_image/images/generate.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/generation/)
