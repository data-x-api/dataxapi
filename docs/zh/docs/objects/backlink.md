# Backlink（外链）对象

2 个平台的 2 个接口都返回 Backlink（外链）对象，16 个字段名完全一样，给一个平台写的代码不用改就能读其他平台。每次调用 $0.0150 起。它是预览结构，之后可能调整。

给机器读：[backlink schema](https://dataxapi.com/openapi.json#/components/schemas/backlink)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `source_url` | 链接 | `compact` | 来源页面 |
| `target_url` | 链接 | `compact` | 目标页面 |
| `title` | 文本 | `compact` | 来源标题 |
| `anchor` | 文本 | `compact` | 锚文本 |
| `domain_rating` | 数字 | `compact` | 来源域名权重 |
| `source_domain` | 文本 | `compact` | 来源网站的域名 |
| `links_from_domain` | 整数 | `compact` | 这个来源网站一共给了多少条外链 |
| `source_rank` | 整数 | `compact` | 来源网站的权重，0 到 1000，越高越强 |
| `page_rank` | 整数 | `standard` | 来源页面的权重，0 到 1000，越高越强 |
| `dofollow` | 是否 | `compact` | 是不是 dofollow（会传权重）；false 是 nofollow |
| `link_type` | 文本 | `compact` | 链接形式：anchor 文字链接、image 图片链接、redirect 跳转、canonical 规范网址、other 其他：`anchor`、`image`、`redirect`、`canonical`、`other` |
| `spam_score` | 整数 | `compact` | 来源页面像不像垃圾站，0 到 100，越高越可疑 |
| `first_seen_at` | 时间 | `compact` | 第一次发现这条外链的时间 |
| `last_seen_at` | 时间 | `compact` | 最近一次看到这条外链的时间 |
| `source_lang` | 文本 | `standard` | 来源页面的语言，两位代码 |
| `source_region` | 文本 | `standard` | 来源网站所在国家或地区，两位大写代码 |

## 哪些平台给不了哪些字段

一个平台的所有接口都给不了某个字段时，它才列在那个字段后面。

| 字段 | 给不了的平台 |
| --- | --- |
| `domain_rating` | SEO 数据 |
| `source_domain` | Ahrefs |
| `links_from_domain` | Ahrefs |
| `source_rank` | Ahrefs |
| `page_rank` | Ahrefs |
| `dofollow` | Ahrefs |
| `link_type` | Ahrefs |
| `spam_score` | Ahrefs |
| `first_seen_at` | Ahrefs |
| `last_seen_at` | Ahrefs |
| `source_lang` | Ahrefs |
| `source_region` | Ahrefs |

同一个平台上，可能一个接口给不了、另一个接口能给：每个接口的页面列着它给不了的字段，每次返回也都写在 `meta.unavailable` 里。

## 返回 Backlink（外链）的接口

### Ahrefs

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md) | `GET /v1/ahrefs/domains/backlinks/list` | 外链列表 | $0.0150 / 次 |

### SEO 数据

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list.md) | `GET /v1/seo/backlinks/list` | 外链列表 | $0.0500 / 次 |

## 示例

`ahrefs.domains.backlinks.list` 返回的一条，录制于 2026-12-17 23:39 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "source_url": "https://guides.example.org/websites",
  "target_url": "https://example.org/",
  "title": "How to document a website",
  "anchor": "example domain",
  "domain_rating": 94
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/backlink/)
