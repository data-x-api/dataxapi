# Factory offer（工厂在售商品）对象

Factory offer（工厂在售商品）对象有 12 个字段，由1688的 1 个接口返回。每次调用 $0.0150。它是预览结构，之后可能调整。

给机器读：[factory_offer schema](https://dataxapi.com/openapi.json#/components/schemas/factory_offer)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `compact` | 商品编号 |
| `title` | 文本 | `compact` | 商品名称 |
| `url` | 链接 | `compact` | 商品链接 |
| `price` | 金额 | `compact` | 商品单价 |
| `currency` | 文本 | `compact` | 币种 |
| `images` | 链接列表 | `compact` | 商品图片 |
| `member_id` | 文本 | `compact` | 工厂会员编号 |
| `minimum_order` | 整数 | `compact` | 起订量 |
| `unit` | 文本 | `compact` | 计量单位 |
| `sales_count` | 整数 | `compact` | 销量 |
| `price_tiers` | 对象列表 | `compact` | 阶梯单价 |
| `price_tiers[].min_quantity` | 整数 | `compact` | 起订数量 |
| `price_tiers[].price` | 金额 | `compact` | 单价 |

## 返回 Factory offer（工厂在售商品）的接口

### 1688

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list.md) | `GET /v1/alibaba_1688/factories/products/list` | 工厂在售商品列表 | $0.0150 / 次 |

## 示例

`alibaba_1688.factories.products.list` 返回的一条，录制于 2026-12-29 18:49 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "1405271093893461",
  "title": "关于周末露营，我踩过的五个坑",
  "url": "https://www.dataxapi.com/examples/1405271093893461",
  "price": "209.9",
  "currency": "CNY",
  "images": [
    "https://images.dataxapi.com/examples/984d77e80268d588.jpg",
    "https://images.dataxapi.com/examples/b7a3f4437ac99182.jpg",
    // … 另有 1 条
  ],
  "member_id": "b2b-22211672588606e7aa",
  "minimum_order": 1,
  "unit": "辆",
  "sales_count": 9,
  "price_tiers": [
    { "min_quantity": 1, "price": "209.9" },
    { "min_quantity": 10, "price": "199.4" },
    // … 另有 1 条
  ]
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/factory_offer/)
