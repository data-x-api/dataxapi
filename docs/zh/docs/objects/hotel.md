# Hotel（酒店）对象

Hotel（酒店）对象有 22 个字段，由Google 搜索的 2 个接口返回。每次调用 $0.0030。它是预览结构，之后可能调整。

给机器读：[hotel schema](https://dataxapi.com/openapi.json#/components/schemas/hotel)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 酒店编号，查详情和各渠道报价用 |
| `name` | 文本 | `compact` | 酒店名 |
| `price_per_night` | 数字 | `compact` | 每晚的最低价；这几天没有报价为 null |
| `total_price` | 数字 | `compact` | 所选几晚的总价 |
| `currency` | 文本 | `compact` | 价格的币种 |
| `rating` | 数字 | `compact` | Google 评分，满分 5 |
| `review_count` | 整数 | `compact` | 评价数 |
| `stars` | 整数 | `compact` | 几星级；没有星级为 null |
| `description` | 文本 | `compact` | 一句话介绍 |
| `address` | 文本 | `compact` | 地址 |
| `phone` | 文本 | `compact` | 电话 |
| `website` | 链接 | `compact` | 官网 |
| `check_in_time` | 文本 | `compact` | 几点后可入住 |
| `check_out_time` | 文本 | `compact` | 几点前退房 |
| `latitude` | 数字 | `standard` | 纬度 |
| `longitude` | 数字 | `standard` | 经度 |
| `amenities` | 文本列表 | `compact` | 设施 |
| `images` | 链接列表 | `standard` | 图片 |
| `offers` | 对象列表 | `compact` | 各个渠道的报价 |
| `offers[].site` | 文本 | `compact` | 渠道 |
| `offers[].price_per_night` | 数字 | `compact` | 每晚价格 |
| `offers[].total_price` | 数字 | `compact` | 总价 |
| `offers[].url` | 链接 | `standard` | 预订链接 |

## 返回 Hotel（酒店）的接口

### Google 搜索

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search.md) | `GET /v1/google_search/hotels/search` | 酒店列表 | $0.0030 / 次 |
| [Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get.md) | `GET /v1/google_search/hotels/get` | 酒店 | $0.0030 / 次 |

## 示例

`google_search.hotels.search` 返回的一条，录制于 2026-12-26 13:48 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "ChgIexampleexampleexampleexampleexample",
  "name": "Harbour View Hotel",
  "price_per_night": 71,
  "total_price": 142,
  "currency": "USD",
  "rating": 4.5,
  "review_count": 609,
  "stars": null,
  "description": "Quiet rooms by the river, with breakfast and a roof terrace.",
  "latitude": 38.7130722,
  "longitude": -9.140006600000001,
  "amenities": [
    "Free breakfast",
    "Free Wi-Fi",
    // … 另有 7 条
  ],
  "images": [
    "https://harbour-view.example.com/room.jpg",
    "https://harbour-view.example.com/room.jpg",
    // … 另有 7 条
  ]
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/google_search/hotels/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/hotel/)
