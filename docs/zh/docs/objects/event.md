# Event（活动）对象

Event（活动）对象有 18 个字段，由Facebook的 2 个接口返回。每次调用 $0.0007 起。它是预览结构，之后可能调整。

给机器读：[event schema](https://dataxapi.com/openapi.json#/components/schemas/event)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

活动（Event）是 Facebook 上公开的一场活动：名称、开始时间（`start_time`，UTC）和页面上按当地时间写的时间原文（`time_text`）、举办地点（`place`，或者线上），以及点了“去”和“感兴趣”的人数。

`id` 是活动链接里的数字，原样传给活动详情接口，详情多给介绍、结束时间、带经纬度的地址和是否取消。活动不是内容对象：没有作者的正文和点赞数，也不给主办方。

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 活动编号，活动链接里那串数字，可原样传给取活动详情的接口 |
| `url` | 链接 | `compact` | 活动页面的链接 |
| `name` | 文本 | `compact` | 活动名称，按主办方写的原文 |
| `description` | 文本 | `standard` | 活动介绍，按主办方写的原文；没写为 null |
| `start_time` | 时间 | `compact` | 开始时间 |
| `end_time` | 时间 | `standard` | 结束时间；没写结束时间为 null |
| `time_text` | 文本 | `standard` | 平台显示的活动时间，原文，按活动当地的时间和时区写 |
| `is_online` | 是否 | `standard` | 是否线上活动 |
| `is_canceled` | 是否 | `standard` | 是否已取消 |
| `place` | 对象 | `compact` | 举办地点；线上活动或没写地点为 null |
| `place.id` | 文本 | `standard` | 地点在平台上的编号 |
| `place.name` | 文本 | `compact` | 地点名称，按平台显示的原文（有的就是一个地址） |
| `place.address` | 文本 | `standard` | 完整地址，按平台显示的原文 |
| `place.city` | 文本 | `standard` | 所在城市，按平台显示的原文 |
| `place.latitude` | 数字 | `standard` | 纬度，十进制度数 |
| `place.longitude` | 数字 | `standard` | 经度，十进制度数 |
| `metrics` | 对象 | `compact` | 活动的数字 |
| `metrics.going` | 整数 | `compact` | 点了“去”的人数 |
| `metrics.interested` | 整数 | `compact` | 点了“感兴趣”的人数 |
| `cover_url` | 链接 | `standard` | 活动的封面图 |

## 返回 Event（活动）的接口

### Facebook

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 活动搜索](https://dataxapi.com/zh/apis/facebook/events/search.md) | `GET /v1/facebook/events/search` | 活动列表 | $0.0020 / 次 |
| [Facebook 活动详情](https://dataxapi.com/zh/apis/facebook/events/get.md) | `GET /v1/facebook/events/get` | 活动 | $0.0007 / 次 |

## 示例

`facebook.events.search` 返回的一条，录制于 2026-12-02 08:23 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "1083805192834143",
  "url": "https://www.facebook.com/events/1083805192834143/",
  "name": "Jazz Festival Meetup",
  "start_time": "2026-08-21T21:00:00.000Z",
  "time_text": "Fri, Aug 21, 2026 at 9:00 PM UTC",
  "is_online": false,
  "place": { "id": "1905947784379506", "name": "The Warehouse on 5th" },
  "metrics": { "going": 54, "interested": 510 },
  "cover_url": "https://scontent.xx.fbcdn.net/v/t39.35426-6/473967939_191568712937062_n.jpg"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/facebook/events/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/event/)
