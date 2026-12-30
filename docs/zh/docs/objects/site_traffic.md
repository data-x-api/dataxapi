# Estimated site visits（站点访问估算）对象

Estimated site visits（站点访问估算）对象有 29 个字段，由Similarweb的 1 个接口返回。每次调用 $0.0020。它是预览结构，之后可能调整。

给机器读：[site_traffic schema](https://dataxapi.com/openapi.json#/components/schemas/site_traffic)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `domain` | 文本 | `compact` | 网站域名 |
| `snapshot` | 时间 | `compact` | 统计月份 |
| `monthly_visits` | 数字 | `compact` | 月访问量估算 |
| `direct_share` | 数字 | `standard` | 直接访问占比（0 到 1） |
| `organic_search_share` | 数字 | `standard` | 自然搜索占比（0 到 1） |
| `paid_search_share` | 数字 | `standard` | 付费搜索占比（0 到 1） |
| `referral_share` | 数字 | `standard` | 引荐访问占比（0 到 1） |
| `global_rank` | 整数 | `compact` | 全球排名 |
| `bounce_rate` | 数字 | `compact` | 跳出率（0 到 1） |
| `pages_per_visit` | 数字 | `compact` | 每次访问页数 |
| `visit_seconds` | 数字 | `compact` | 平均访问秒数 |
| `visits_history` | 对象列表 | `compact` | 近几个月的月访问量估算，从早到晚，通常是最近三个月 |
| `visits_history[].month` | 文本 | `compact` | 年月，如 2026-11 |
| `visits_history[].visits` | 数字 | `compact` | 当月访问量估算 |
| `top_countries` | 对象列表 | `compact` | 访客最多的国家或地区，从多到少，最多五个 |
| `top_countries[].country` | 文本 | `compact` | 国家或地区的英文名 |
| `top_countries[].code` | 文本 | `compact` | 两位大写国家或地区代码 |
| `top_countries[].share` | 数字 | `compact` | 占全部访问的比例（0 到 1） |
| `country_code` | 文本 | `compact` | 主要国家或地区的两位代码，country_rank 是在这里的排名 |
| `country_rank` | 整数 | `compact` | 在主要国家或地区的排名 |
| `category` | 文本 | `compact` | 网站分类，英文，大类和小类用斜杠隔开 |
| `category_rank` | 整数 | `compact` | 在所属分类里的排名 |
| `organic_social_share` | 数字 | `standard` | 自然社交媒体占比（0 到 1） |
| `paid_social_share` | 数字 | `standard` | 付费社交媒体占比（0 到 1） |
| `display_ads_share` | 数字 | `standard` | 展示广告占比（0 到 1） |
| `email_share` | 数字 | `standard` | 邮件占比（0 到 1） |
| `affiliate_share` | 数字 | `standard` | 联盟推广占比（0 到 1） |
| `gen_ai_share` | 数字 | `standard` | AI 聊天工具带来的占比（0 到 1） |
| `top_keywords` | 对象列表 | `standard` | 带来流量最多的搜索词，最多五个 |
| `top_keywords[].keyword` | 文本 | `standard` | 搜索词 |
| `top_keywords[].volume` | 整数 | `standard` | 搜索量估算 |
| `top_keywords[].cpc_usd` | 数字 | `standard` | 每次点击费用（美元） |

## 返回 Estimated site visits（站点访问估算）的接口

### Similarweb

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md) | `GET /v1/similarweb/sites/metrics` | 站点访问估算 | $0.0020 / 次 |

## 示例

`similarweb.sites.metrics` 返回的一条，录制于 2026-12-17 23:39 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "domain": "example.org",
  "snapshot": "2026-11-01T00:00:00.000Z",
  "monthly_visits": 10411768,
  "direct_share": 0.3288004864966133,
  "organic_search_share": 0.503302666580568,
  "paid_search_share": 0.00007051531352093819,
  "referral_share": 0.059661099206978235,
  "global_rank": 5762,
  "bounce_rate": 0.45444815795485766,
  "pages_per_visit": 2.7881309558618184,
  "visit_seconds": 137.6975695044914,
  "visits_history": [
    { "month": "2026-09", "visits": 10535583 },
    { "month": "2026-10", "visits": 11209673 },
    // … 另有 1 条
  ],
  "top_countries": [
    {
      "country": "United States",
      "code": "US",
      "share": 0.16783162465651272
    },
    {
      "country": "United Kingdom",
      "code": "GB",
      "share": 0.11427232019343711
    },
    // … 另有 3 条
  ],
  "country_code": "US",
  "country_rank": 7517,
  "category": "computers_electronics_and_technology/programming_and_developer_software",
  "category_rank": 173,
  "organic_social_share": 0.036365666667312585,
  "paid_social_share": 0.00011363208118959846,
  "display_ads_share": 0.0005215106524874367,
  "email_share": 0.003335523818985849,
  "affiliate_share": 0.000004606046345425813,
  "gen_ai_share": 0.06782429313599832,
  "top_keywords": [
    { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
    { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
    // … 另有 3 条
  ]
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/site_traffic/)
