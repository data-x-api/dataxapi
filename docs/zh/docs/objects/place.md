# Place（地点）对象

Place（地点）对象有 17 个字段，由Google 地图的 3 个接口返回。每次调用 $0.0020。它是预览结构，之后可能调整。

给机器读：[place schema](https://dataxapi.com/openapi.json#/components/schemas/place)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

地点（Place）是 Google 地图上列出的一个商家、店铺或地标：名称和类别（`category`），完整地址（`address`）和经纬度（`latitude`、`longitude`），它公开的电话（`phone`）和网站（`website`），满分 5 的评分（`rating`）和评价数，以及每天一条的营业时间（`hours`）。

`id` 是 Google 的地点编号（place ID），原样传给取地点评价的接口，评价按地点评价对象返回。它不是账号：地点是按关键词和位置找到的，不是按账号名。

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 地点编号（Google 的 place ID），可原样传给取地点评价的接口 |
| `url` | 链接 | `compact` | 在地图上打开这个地点的链接 |
| `name` | 文本 | `compact` | 地点名称 |
| `category` | 文本 | `compact` | 主类别，照地图的原话（如 Coffee shop） |
| `categories` | 文本列表 | `standard` | 地图给它列的所有类别，主类别在内 |
| `description` | 文本 | `standard` | 地图给的一句话介绍；没有的为 null |
| `address` | 文本 | `compact` | 完整地址，照地图的写法 |
| `latitude` | 数字 | `compact` | 纬度，十进制度数 |
| `longitude` | 数字 | `compact` | 经度，十进制度数 |
| `phone` | 文本 | `compact` | 地点公开的电话，照地图的写法（有的带国家区号，有的不带）；没有的为 null |
| `website` | 链接 | `compact` | 地点公开的网站；没有的为 null |
| `rating` | 数字 | `compact` | 访客评分，满分 5；还没有评价的为 null |
| `metrics` | 对象 | `compact` | 地点的数字 |
| `metrics.reviews` | 整数 | `compact` | 评价数 |
| `hours` | 对象列表 | `standard` | 营业时间，周一到周日每天一条；地图上没写的为 null |
| `hours[].day` | 文本 | `standard` | 星期几：monday 到 sunday：`monday`、`tuesday`、`wednesday`、`thursday`、`friday`、`saturday`、`sunday` |
| `hours[].hours` | 文本 | `standard` | 这一天的营业时间，照地图的原话（英文）：几点到几点，或休息、全天营业 |
| `permanently_closed` | 是否 | `standard` | 地图是否标着“永久停业” |
| `image_url` | 链接 | `standard` | 地图上这个地点的主图 |

## 返回 Place（地点）的接口

### Google 地图

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search.md) | `GET /v1/google_maps/places/search` | 地点列表 | $0.0020 / 次 |
| [Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get.md) | `GET /v1/google_maps/places/get` | 地点 | $0.0020 / 次 |
| [Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search.md) | `GET /v1/google_maps/places/nearby/search` | 地点列表 | $0.0020 / 次 |

## 示例

`google_maps.places.search` 返回的一条，录制于 2026-12-02 06:44 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "ChIJYsa-yh6RUpkbYS287LRWHXw",
  "url": "https://www.google.com/maps/place/?q=place_id:ChIJYsa-yh6RUpkbYS287LRWHXw",
  "name": "Corner Lot Bakery",
  "category": "Bakery",
  "categories": [
    "Bakery",
    "Point of interest",
    // … 另有 6 条
  ],
  "address": "903 Columbia Rd, London EC1R 4QL",
  "latitude": 51.5294378,
  "longitude": -0.1296096,
  "phone": "+44 20 7946 0637",
  "website": "https://www.cornerlotbakery.com/",
  "rating": 4.8,
  "metrics": { "reviews": 913 },
  "hours": [
    { "day": "monday", "hours": "8 AM–6 PM" },
    { "day": "tuesday", "hours": "8 AM–6 PM" },
    // … 另有 5 条
  ],
  "image_url": "https://lh3.googleusercontent.com/p/IT7z8Jmt4RCONJ-47a7cDquGFiEw6QWRJFH2LLK_=w408-h306"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/google_maps/places/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/place/)
