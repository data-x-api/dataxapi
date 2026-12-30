# Ad time analysis（广告逐秒分析）对象

Ad time analysis（广告逐秒分析）对象有 8 个字段，由TikTok的 1 个接口返回。每次调用 $0.0020。它是预览结构，之后可能调整。

给机器读：[ad_time_analysis schema](https://dataxapi.com/openapi.json#/components/schemas/ad_time_analysis)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

广告逐秒分析（Ad time analysis）是 TikTok 创意中心一条热门广告按秒看的样子，即素材页上的“互动时间分析”：视频每一秒的一项指标（`seconds`），创意中心标出的高光秒数（`highlights`），以及这条素材在同行业里的百分位（`percentile`，`percentile_of` 说是哪一项的）。

`id` 是素材编号，和热门广告搜索给出、热门广告详情收的是同一个；详情把素材本身按广告对象返回。

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 广告素材的编号 |
| `metric` | 文本 | `compact` | 这份曲线是哪一项：点击率、转化率、点击数、转化数或观众留存：`ctr`、`cvr`、`clicks`、`conversions`、`retention` |
| `duration` | 数字 | `compact` | 分析的视频时长，秒 |
| `seconds` | 对象列表 | `compact` | 视频每一秒的值，从第 0 秒起 |
| `seconds[].second` | 整数 | `compact` | 视频的第几秒 |
| `seconds[].value` | 数字 | `compact` | 这一秒的值，0 到 1：点击率、转化率、点击数、转化数是和这条视频最高的那一秒相比（最高的一秒是 1）；观众留存是这一秒还在看的观众占比（第 0 秒是 1） |
| `highlights` | 整数列表 | `compact` | 创意中心标出的高光秒数；观众留存没有高光，为空 |
| `percentile` | 数字 | `compact` | 这条素材在同行业里的百分位，0 到 1：0.99 即素材页上的“行业平均的 Top 99%”；是哪一项的见 percentile_of |
| `percentile_of` | 文本 | `compact` | 百分位是哪一项的：和 metric 相同，只有观众留存给的是展示数（impressions）的百分位：`ctr`、`cvr`、`clicks`、`conversions`、`impressions` |

## 返回 Ad time analysis（广告逐秒分析）的接口

### TikTok

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics.md) | `GET /v1/tiktok/creative_center/ads/metrics` | 广告逐秒分析 | $0.0020 / 次 |

## 示例

`tiktok.creative_center.ads.metrics` 返回的一条，录制于 2026-12-03 16:57 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "7164248178645530613",
  "metric": "ctr",
  "duration": 36,
  "seconds": [
    { "second": 0, "value": 0.10526315789473685 },
    { "second": 1, "value": 0.2030075187969925 },
    // … 另有 34 条
  ],
  "highlights": [
    14,
    24,
    // … 另有 1 条
  ],
  "percentile": 0.99,
  "percentile_of": "ctr"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/ad_time_analysis/)
