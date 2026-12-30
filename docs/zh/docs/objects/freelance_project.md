# Freelance project（外包项目）对象

Freelance project（外包项目）对象有 12 个字段，由Upwork的 1 个接口返回。每次调用 $0.0030。它是预览结构，之后可能调整。

给机器读：[freelance_project schema](https://dataxapi.com/openapi.json#/components/schemas/freelance_project)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 项目编号 |
| `title` | 文本 | `compact` | 项目标题 |
| `url` | 链接 | `compact` | 项目链接 |
| `description` | 文本 | `standard` | 需求说明 |
| `contract_type` | 文本 | `compact` | 合同类型：`fixed`、`hourly` |
| `budget` | 金额 | `compact` | 固定价预算 |
| `hourly_min` | 金额 | `compact` | 时薪下限 |
| `hourly_max` | 金额 | `compact` | 时薪上限 |
| `currency` | 文本 | `compact` | 预算或时薪币种 |
| `published_at` | 时间 | `compact` | 发布时间 |
| `tags` | 文本列表 | `standard` | 技能标签 |
| `experience` | 文本 | `standard` | 经验要求：`entry`、`intermediate`、`expert` |

## 返回 Freelance project（外包项目）的接口

### Upwork

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Upwork 外包项目搜索](https://dataxapi.com/zh/apis/upwork/jobs/search.md) | `GET /v1/upwork/jobs/search` | 外包项目列表 | $0.0030 / 次 |

## 示例

`upwork.jobs.search` 返回的一条，录制于 2026-12-19 11:19 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "1388789776062380",
  "title": "I tried python for 30 days. Here is what happened",
  "url": "https://www.dataxapi.com/examples/1388789776062380",
  "description": "Everything I wish I knew about python before starting.",
  "contract_type": "hourly",
  "budget": null,
  "hourly_min": "10",
  "hourly_max": "30",
  "currency": "USD",
  "published_at": "2026-10-09T23:03:22.000Z",
  "tags": [
    "python",
    "outdoors",
    // … 另有 8 条
  ],
  "experience": "intermediate"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/upwork/jobs/search.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/freelance_project/)
