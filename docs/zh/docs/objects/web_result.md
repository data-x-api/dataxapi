# Web search result（网页搜索结果）对象

4 个平台的 4 个接口都返回 Web search result（网页搜索结果）对象，4 个字段名完全一样，给一个平台写的代码不用改就能读其他平台。每次调用 $0.0009 起。它是预览结构，之后可能调整。

给机器读：[web_result schema](https://dataxapi.com/openapi.json#/components/schemas/web_result)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `url` | 链接 | `compact` | 落地页链接 |
| `title` | 文本 | `compact` | 标题 |
| `position` | 整数 | `compact` | 本页位置，从 1 起 |
| `snippet` | 文本 | `standard` | 结果摘要 |

## 返回 Web search result（网页搜索结果）的接口

### 网页

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [全网搜索](https://dataxapi.com/zh/apis/web/results/search.md) | `GET /v1/web/results/search` | 网页搜索结果列表 | $0.0015 / 次 |

### DuckDuckGo

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DuckDuckGo 搜索结果](https://dataxapi.com/zh/apis/duckduckgo/results/search.md) | `GET /v1/duckduckgo/results/search` | 网页搜索结果列表 | $0.0015 / 次 |

### Brave

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Brave 搜索结果](https://dataxapi.com/zh/apis/brave/results/search.md) | `GET /v1/brave/results/search` | 网页搜索结果列表 | $0.0009 / 次 |

### Google 搜索

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search.md) | `GET /v1/google_search/results/search` | 网页搜索结果列表 | $0.0009 / 次 |

## 示例

`web.results.search` 返回的一条，录制于 2026-12-17 23:38 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "url": "https://www.dataxapi.com/examples/1580576369392509",
  "title": "Ceramic pour over, explained start to finish",
  "position": 1,
  "snippet": "Everything I wish I knew about ceramic pour over before starting."
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/web/results/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/docs/objects/web_result/)
