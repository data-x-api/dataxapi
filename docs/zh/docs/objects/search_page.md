# Search results page（搜索结果页）对象

4 个平台的 4 个接口都返回 Search results page（搜索结果页）对象，45 个字段名完全一样，给一个平台写的代码不用改就能读其他平台。每次调用 $0.00108 起。它是预览结构，之后可能调整。

给机器读：[search_page schema](https://dataxapi.com/openapi.json#/components/schemas/search_page)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | `compact` | 搜索词 |
| `results` | 对象列表 | `compact` | 自然结果 |
| `results[].position` | 整数 | `compact` | 位置 |
| `results[].title` | 文本 | `compact` | 标题 |
| `results[].url` | 链接 | `compact` | 链接 |
| `results[].domain` | 文本 | `compact` | 域名 |
| `results[].snippet` | 文本 | `compact` | 摘要 |
| `results[].published_at` | 文本 | `compact` | 日期 |
| `features` | 对象列表 | `compact` | 搜索引擎自带板块 |
| `features[].type` | 文本 | `compact` | 板块类型 |
| `features[].title` | 文本 | `compact` | 标题 |
| `features[].url` | 链接 | `compact` | 链接 |
| `ads` | 对象列表 | `compact` | 广告 |
| `ads[].position` | 整数 | `compact` | 位置 |
| `ads[].title` | 文本 | `compact` | 标题 |
| `ads[].url` | 链接 | `compact` | 链接 |
| `ads[].advertiser` | 文本 | `compact` | 广告主 |
| `ads[].text` | 文本 | `compact` | 正文 |
| `ads[].block` | 文本 | `compact` | 所在区域 |
| `ads[].sitelinks` | 文本列表 | `compact` | 子链接 |
| `ads[].badges` | 文本列表 | `compact` | 标记 |
| `related_searches` | 文本列表 | `compact` | 相关搜索 |
| `people_also_ask` | 文本列表 | `compact` | 相关问题 |
| `videos` | 对象列表 | `compact` | 视频 |
| `videos[].position` | 整数 | `compact` | 位置 |
| `videos[].title` | 文本 | `compact` | 标题 |
| `videos[].url` | 链接 | `compact` | 链接 |
| `videos[].platform` | 文本 | `compact` | 平台 |
| `videos[].author` | 文本 | `compact` | 作者 |
| `videos[].published_at` | 文本 | `compact` | 日期 |
| `videos[].duration_seconds` | 整数 | `compact` | 时长（秒） |
| `products` | 对象列表 | `compact` | 商品 |
| `products[].position` | 整数 | `compact` | 位置 |
| `products[].title` | 文本 | `compact` | 标题 |
| `products[].url` | 链接 | `compact` | 链接 |
| `products[].product_id` | 文本 | `compact` | 商品编号 |
| `products[].price` | 数字 | `compact` | 价格 |
| `products[].price_text` | 文本 | `compact` | 原始价格文字 |
| `products[].original_price` | 数字 | `compact` | 原价 |
| `products[].currency` | 文本 | `compact` | 币种 |
| `products[].seller` | 文本 | `compact` | 卖家 |
| `products[].brand` | 文本 | `compact` | 品牌 |
| `products[].image_url` | 链接 | `compact` | 图片 |
| `products[].review_count` | 整数 | `compact` | 评价数 |
| `products[].rating` | 数字 | `compact` | 评分 |
| `products[].sponsored` | 是否 | `compact` | 是否推广位 |
| `ai_summary` | 对象 | `compact` | AI 摘要 |
| `ai_summary.text` | 文本 | `compact` | 正文 |
| `ai_summary.citations` | 对象列表 | `compact` | 来源 |
| `ai_summary.citations[].title` | 文本 | `compact` | 标题 |
| `ai_summary.citations[].url` | 链接 | `compact` | 链接 |
| `ai_summary.citations[].usage` | 文本 | `compact` | 用途 |

## 返回 Search results page（搜索结果页）的接口

### Google 搜索

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search.md) | `GET /v1/google_search/full/results/search` | 搜索结果页 | $0.00138 / 次 |

### 必应

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应搜索结果整页（SERP）](https://dataxapi.com/zh/apis/bing/full/results/search.md) | `GET /v1/bing/full/results/search` | 搜索结果页 | $0.0045 / 次 |

### Naver

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver 搜索结果](https://dataxapi.com/zh/apis/naver/results/search.md) | `GET /v1/naver/results/search` | 搜索结果页 | $0.00108 / 次 |

### 雅虎

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [雅虎搜索结果](https://dataxapi.com/zh/apis/yahoo/results/search.md) | `GET /v1/yahoo/results/search` | 搜索结果页 | $0.0036 / 次 |

## 示例

`google_search.full.results.search` 返回的一条，录制于 2026-12-18 09:12 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "query": "coffee grinder",
  "results": [
    {
      "position": 1,
      "title": "How to choose a manual coffee grinder",
      "url": "https://dailybrew.example.org/results/coffee-grinder",
      "domain": "dailybrew.example.org",
      "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
      "published_at": null
    },
    {
      "position": 2,
      "title": "How to choose a electric coffee grinder",
      "url": "https://millworks.example.org/results/coffee-grinder",
      "domain": "millworks.example.org",
      "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
      "published_at": null
    },
    // … 另有 5 条
  ],
  "features": [],
  "related_searches": [
    "coffee grinder for espresso",
    "manual coffee grinder",
    // … 另有 6 条
  ],
  "people_also_ask": [
    "What grind size works for espresso?",
    "How do I clean a burr grinder?",
    // … 另有 6 条
  ],
  "videos": [
    {
      "position": 1,
      "title": "How to choose a manual coffee grinder",
      "url": "https://dailybrew.example.org/videos/coffee-grinder",
      "platform": "Brew Clips",
      "author": "Daily Brew",
      "published_at": "2026-09-24",
      "duration_seconds": 384
    },
    {
      "position": 2,
      "title": "How to choose a electric coffee grinder",
      "url": "https://millworks.example.org/videos/coffee-grinder",
      "platform": "Brew Clips",
      "author": "Mill Works",
      "published_at": "2026-10-12",
      "duration_seconds": 931
    },
    // … 另有 1 条
  ],
  "products": [
    {
      "position": 1,
      "title": "Manual Burr Coffee Grinder",
      "url": null,
      "product_id": null,
      "price": 43.99,
      "price_text": "$43.99",
      "original_price": null,
      "currency": "USD",
      "seller": "Daily Brew",
      "brand": null,
      "image_url": null,
      "review_count": null,
      "rating": null,
      "sponsored": null
    },
    {
      "position": 2,
      "title": "Electric Burr Coffee Grinder",
      "url": null,
      "product_id": null,
      "price": 12.58,
      "price_text": "$12.58",
      "original_price": null,
      "currency": "USD",
      "seller": "Mill Works",
      "brand": null,
      "image_url": null,
      "review_count": null,
      "rating": null,
      "sponsored": null
    },
    // … 另有 14 条
  ]
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/google_search/full/results/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/search_page/)
