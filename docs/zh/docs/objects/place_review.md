# Place review（地点评价）对象

Place review（地点评价）对象有 13 个字段，由Google 地图的 1 个接口返回。每次调用 $0.0012。它是预览结构，之后可能调整。

给机器读：[place_review schema](https://dataxapi.com/openapi.json#/components/schemas/place_review)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

地点评价（Place review）是访客在 Google 地图上对一个地点写的话和给的星级（1 到 5），带发表时间、评价者在地图上公开的名字、觉得有用的人数和商家的回复。只打星没写字的评价，`text` 为 `null`。

它挂在地点下面，按地点的 `id` 取；评价本身不重复地点编号，自己记住请求时用的那个。它也不是商品评价（Review）：那是买家对商品写的；TikTok Shop 的商品评价用 `product_id` 写明是哪件商品，小红书的不带。

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 评价编号 |
| `url` | 链接 | `standard` | 在地图上打开这条评价的链接 |
| `text` | 文本 | `compact` | 评价正文；只打了星没写字的为 null |
| `rating` | 数字 | `compact` | 给这个地点的星级，1 到 5 |
| `published_at` | 时间 | `compact` | 发表时间；改过的评价是最后修改的时间 |
| `author` | 对象 | `compact` | 评价者 |
| `author.id` | 文本 | `compact` | 评价者在地图上的编号 |
| `author.name` | 文本 | `compact` | 评价者在地图上公开的名字 |
| `author.url` | 链接 | `standard` | 评价者在地图上的主页 |
| `author.avatar_url` | 链接 | `standard` | 评价者头像 |
| `author.reviews` | 整数 | `standard` | 评价者一共写过多少条评价 |
| `author.local_guide` | 是否 | `standard` | 是不是地图的本地向导（Local Guide） |
| `metrics` | 对象 | `compact` | 评价的数字 |
| `metrics.likes` | 整数 | `compact` | 觉得有用（点赞）的人数 |
| `owner_reply` | 文本 | `standard` | 商家的回复；没有回复的为 null |

## 返回 Place review（地点评价）的接口

### Google 地图

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list.md) | `GET /v1/google_maps/places/reviews/list` | 地点评价列表 | $0.0012 / 次 |

## 示例

`google_maps.places.reviews.list` 返回的一条，录制于 2026-12-02 06:45 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "Ci9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
  "url": "https://www.google.com/maps/reviews/data=!4m5!14m4!1m3!1m2!1sCi9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
  "text": "Clean, quiet and easy to find. Would come back.",
  "rating": 5,
  "published_at": "2026-11-30T14:55:25.000Z",
  "author": {
    "id": "124037944925761450716",
    "name": "Field Notes Studio",
    "url": "https://www.google.com/maps/contrib/124037944925761450716",
    "avatar_url": "https://lh3.googleusercontent.com/a-/NFq8Gwna_PjvKKXDOmHseHCr5E6vpfwcGPb9_GZ7=s120-c",
    "reviews": 111,
    "local_guide": true
  },
  "metrics": { "likes": 0 },
  "owner_reply": null
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/google_maps/places/reviews/list.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/place_review/)
