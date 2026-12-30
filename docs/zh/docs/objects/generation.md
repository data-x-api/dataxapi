# Generated file（生成的文件）对象

10 个生成接口共用 11 个返回字段。图片按张计费，视频按秒计费。

给机器读：[generation schema](https://dataxapi.com/openapi.json#/components/schemas/generation)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 文件编号 |
| `media_type` | 文本 | `compact` | 成品类型：`image`、`video` |
| `version` | 文本 | `compact` | 所选版本 |
| `mime_type` | 文本 | `compact` | 媒体格式 |
| `url` | 链接 | `compact` | 文件下载链接 |
| `expires_at` | 时间 | `compact` | 文件过期时间 |
| `bytes` | 整数 | `compact` | 文件字节数 |
| `sha256` | 文本 | `compact` | 文件 SHA-256 |
| `width` | 整数 | `compact` | 宽度（像素） |
| `height` | 整数 | `compact` | 高度（像素） |
| `seconds` | 数字 | `compact` | 片长（秒），图片为空 |

## 哪些平台给不了哪些字段

一个平台的所有接口都给不了某个字段时，它才列在那个字段后面。

| 字段 | 给不了的平台 |
| --- | --- |
| `seconds` | GPT Image、Nano Banana、即梦图片 |

同一个平台上，可能一个接口给不了、另一个接口能给：每个接口的页面列着它给不了的字段，每次返回也都写在 `meta.unavailable` 里。

## 返回 Generated file（生成的文件）的接口

### GPT Image

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [GPT Image 图片生成](https://dataxapi.com/zh/apis/gpt_image/images/generate.md) | `POST /v1/gpt_image/images/generate` | 生成的文件 | $0.00474 / 张 |

### Nano Banana

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Nano Banana 图片生成](https://dataxapi.com/zh/apis/nano_banana/images/generate.md) | `POST /v1/nano_banana/images/generate` | 生成的文件 | $0.0336 / 张 |

### 即梦图片

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [即梦 Seedream 图片生成](https://dataxapi.com/zh/apis/seedream/images/generate.md) | `POST /v1/seedream/images/generate` | 生成的文件 | $0.0180 / 张 |

### 即梦视频

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [即梦 Seedance 视频生成](https://dataxapi.com/zh/apis/seedance/videos/generate.md) | `POST /v1/seedance/videos/generate` | 生成的文件 | $0.03402 / 秒 |

### 万相

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [通义万相视频生成](https://dataxapi.com/zh/apis/wan/videos/generate.md) | `POST /v1/wan/videos/generate` | 生成的文件 | $0.0500 / 秒 |

### 海螺

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [海螺视频生成](https://dataxapi.com/zh/apis/hailuo/videos/generate.md) | `POST /v1/hailuo/videos/generate` | 生成的文件 | $0.0800 / 秒 |

### MAGI

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [MAGI-2 视频生成](https://dataxapi.com/zh/apis/magi/videos/generate.md) | `POST /v1/magi/videos/generate` | 生成的文件 | $0.0800 / 秒 |

### Grok

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Grok Video 1.5 Lite 视频生成](https://dataxapi.com/zh/apis/grok/videos/generate.md) | `POST /v1/grok/videos/generate` | 生成的文件 | $0.0300 / 秒 |

### PixVerse

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [PixVerse 视频生成](https://dataxapi.com/zh/apis/pixverse/videos/generate.md) | `POST /v1/pixverse/videos/generate` | 生成的文件 | $0.035556 / 秒 |

### 可灵

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [可灵视频生成](https://dataxapi.com/zh/apis/kling/videos/generate.md) | `POST /v1/kling/videos/generate` | 生成的文件 | $0.0840 / 秒 |

## 示例

`gpt_image.images.generate` 返回的一条，录制于 2026-12-19 09:16 UTC。名字、正文和编号是示例，链接也是；数字是原样。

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

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/gpt_image/images/generate.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/generation/)
