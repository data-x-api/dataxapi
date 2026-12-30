# Domain SEO overview（网站 SEO 总览）对象

Domain SEO overview（网站 SEO 总览）对象有 23 个字段，由Semrush的 1 个接口返回。每次调用 $0.0080。它是预览结构，之后可能调整。

给机器读：[domain_overview schema](https://dataxapi.com/openapi.json#/components/schemas/domain_overview)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `domain` | 文本 | `compact` | 所查的域名 |
| `region` | 文本 | `compact` | 搜索流量和关键词是哪个国家或地区的，两位大写代码 |
| `authority_score` | 整数 | `compact` | 网站权威度（Authority Score），0 到 100 |
| `organic_traffic` | 整数 | `compact` | 每月自然搜索访问量估算 |
| `organic_keywords` | 整数 | `compact` | 有自然排名的关键词数 |
| `organic_traffic_value_usd` | 数字 | `compact` | 这些自然流量如果买广告每月要花多少，美元 |
| `paid_traffic` | 整数 | `compact` | 每月搜索广告带来的访问量估算 |
| `paid_keywords` | 整数 | `compact` | 投放搜索广告的关键词数 |
| `paid_traffic_cost_usd` | 数字 | `compact` | 搜索广告每月花费估算，美元 |
| `backlinks` | 整数 | `compact` | 外链总数 |
| `follow_backlinks` | 整数 | `standard` | 传递权重的外链数（follow） |
| `nofollow_backlinks` | 整数 | `standard` | 不传递权重的外链数（nofollow） |
| `referring_domains` | 整数 | `compact` | 有多少个不同的网站链接到它 |
| `ai_visibility` | 整数 | `compact` | 在 AI 回答里的可见度评分，0 到 100 |
| `top_region` | 文本 | `compact` | 给它带来自然流量最多的国家或地区，两位大写代码 |
| `top_keywords` | 对象列表 | `compact` | 带来流量最多的自然排名词，最多 10 个 |
| `top_keywords[].keyword` | 文本 | `compact` | 关键词 |
| `top_keywords[].position` | 整数 | `compact` | 自然排名第几 |
| `top_keywords[].volume` | 整数 | `compact` | 月搜索量 |
| `top_keywords[].traffic` | 整数 | `compact` | 这个词每月带来的访问量估算 |
| `top_keywords[].difficulty` | 整数 | `compact` | 难度，0 到 100 |
| `top_keywords[].cpc_usd` | 数字 | `standard` | 每次点击的平均广告出价，美元 |
| `top_keywords[].intents` | 文本列表 | `standard` | 搜索意图：`informational`、`navigational`、`commercial`、`transactional` |
| `top_keywords[].url` | 链接 | `compact` | 排名的网页 |

## 返回 Domain SEO overview（网站 SEO 总览）的接口

### Semrush

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics.md) | `GET /v1/semrush/domains/metrics` | 网站 SEO 总览 | $0.0080 / 次 |

## 示例

`semrush.domains.metrics` 返回的一条，录制于 2026-12-26 07:32 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "domain": "example.org",
  "region": "US",
  "authority_score": 100,
  "organic_traffic": 16989973,
  "organic_keywords": 6196703,
  "organic_traffic_value_usd": 27271148,
  "paid_traffic": 9860,
  "paid_keywords": 209,
  "paid_traffic_cost_usd": 69895,
  "backlinks": 5986692838,
  "follow_backlinks": 5132476648,
  "nofollow_backlinks": 846214518,
  "referring_domains": 4744151,
  "ai_visibility": 62,
  "top_region": "US",
  "top_keywords": [
    {
      "keyword": "example domain",
      "position": 1,
      "volume": 1500000,
      "traffic": 1200000,
      "difficulty": 91,
      "cpc_usd": 3.44,
      "intents": [],
      "url": "https://www.dataxapi.com/examples/1107501121939601"
    },
    {
      "keyword": "example org",
      "position": 1,
      "volume": 1220000,
      "traffic": 161040,
      "difficulty": 42,
      "cpc_usd": 0.01,
      "intents": ["navigational"],
      "url": "https://www.dataxapi.com/examples/1125779839944754"
    },
    // … 另有 5 条
  ]
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/semrush/domains/metrics.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/domain_overview/)
