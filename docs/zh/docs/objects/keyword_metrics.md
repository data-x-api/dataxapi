# Keyword metrics（关键词数据）对象

3 个平台的 4 个接口都返回 Keyword metrics（关键词数据）对象，21 个字段名完全一样，给一个平台写的代码不用改就能读其他平台。每次调用 $0.0080 起。它是预览结构，之后可能调整。

给机器读：[keyword_metrics schema](https://dataxapi.com/openapi.json#/components/schemas/keyword_metrics)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `keyword` | 文本 | `compact` | 关键词 |
| `region` | 文本 | `compact` | 数据是哪个国家或地区的，两位大写代码 |
| `volume` | 整数 | `compact` | 月搜索量 |
| `difficulty` | 整数 | `compact` | 排进自然结果前 10 的难度，0 到 100，越大越难 |
| `cpc_usd` | 数字 | `compact` | 搜索广告每次点击的平均出价，美元 |
| `referring_domains_needed` | 整数 | `compact` | 要排进前 10，大约需要多少个不同网站的外链 |
| `referring_domains_median` | 整数 | `compact` | 现在排在前面的网页，外链来源网站数的中位数 |
| `competition` | 数字 | `compact` | 投这个词的广告竞争程度，0 到 1 |
| `competition_level` | 文本 | `compact` | 投这个词的广告竞争程度：low 低、medium 中、high 高：`low`、`medium`、`high` |
| `bid_low_usd` | 数字 | `standard` | 排在搜索结果上方的广告，出价的低位，美元 |
| `bid_high_usd` | 数字 | `standard` | 排在搜索结果上方的广告，出价的高位，美元 |
| `monthly` | 对象列表 | `standard` | 最近 12 个月每月的搜索量，早的在前 |
| `monthly[].month` | 文本 | `standard` | 年月，如 2026-11 |
| `monthly[].volume` | 整数 | `standard` | 这个月的搜索量 |
| `intents` | 文本列表 | `compact` | 搜索意图：informational 查资料、navigational 找网站、commercial 比较选购、transactional 要下单：`informational`、`navigational`、`commercial`、`transactional` |
| `related_keywords` | 对象列表 | `compact` | 相关词，最多 30 个，搜索量高的在前 |
| `related_keywords[].keyword` | 文本 | `compact` | 关键词 |
| `related_keywords[].volume` | 整数 | `compact` | 月搜索量 |
| `related_keywords[].difficulty` | 整数 | `compact` | 难度，0 到 100；没有数据时为 null |
| `questions` | 对象列表 | `compact` | 大家用问句怎么搜，最多 30 个，搜索量高的在前 |
| `questions[].keyword` | 文本 | `compact` | 关键词 |
| `questions[].volume` | 整数 | `compact` | 月搜索量 |
| `questions[].difficulty` | 整数 | `compact` | 难度，0 到 100；没有数据时为 null |
| `updated_at` | 时间 | `compact` | 数据更新时间 |

## 哪些平台给不了哪些字段

一个平台的所有接口都给不了某个字段时，它才列在那个字段后面。

| 字段 | 给不了的平台 |
| --- | --- |
| `referring_domains_needed` | SEO 数据、Semrush |
| `referring_domains_median` | SEO 数据、Ahrefs |
| `competition` | SEO 数据、Ahrefs |
| `competition_level` | Ahrefs、Semrush |
| `bid_low_usd` | Ahrefs、Semrush |
| `bid_high_usd` | Ahrefs、Semrush |
| `monthly[].month` | Ahrefs、Semrush |
| `monthly[].volume` | Ahrefs、Semrush |
| `intents` | Ahrefs |
| `related_keywords[].keyword` | SEO 数据、Ahrefs |
| `related_keywords[].volume` | SEO 数据、Ahrefs |
| `related_keywords[].difficulty` | SEO 数据、Ahrefs |
| `questions[].keyword` | SEO 数据、Ahrefs |
| `questions[].volume` | SEO 数据、Ahrefs |
| `questions[].difficulty` | SEO 数据、Ahrefs |
| `updated_at` | Semrush |

同一个平台上，可能一个接口给不了、另一个接口能给：每个接口的页面列着它给不了的字段，每次返回也都写在 `meta.unavailable` 里。

## 返回 Keyword metrics（关键词数据）的接口

### SEO 数据

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md) | `POST /v1/seo/keywords/metrics/list` | 关键词数据列表 | $0.0450 / 次 |
| [长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list.md) | `GET /v1/seo/keywords/suggestions/list` | 关键词数据列表 | $0.0450 / 次 |

### Ahrefs

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md) | `GET /v1/ahrefs/keywords/metrics` | 关键词数据 | $0.0080 / 次 |

### Semrush

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics.md) | `GET /v1/semrush/keywords/metrics` | 关键词数据 | $0.0080 / 次 |

## 示例

`seo.keywords.metrics.list` 返回的一条，录制于 2026-12-26 09:22 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "keyword": "weekend hiking",
  "region": "US",
  "volume": 12100,
  "difficulty": 6,
  "cpc_usd": 1.27,
  "competition_level": "high",
  "bid_low_usd": 0.15,
  "bid_high_usd": 1.48,
  "monthly": [
    { "month": "2025-12", "volume": 6600 },
    { "month": "2026-01", "volume": 6600 },
    // … 另有 10 条
  ],
  "intents": ["commercial"],
  "updated_at": "2026-12-15T09:02:07.000Z"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/keyword_metrics/)
