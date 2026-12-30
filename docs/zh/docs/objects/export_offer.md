# Alibaba.com offer（国际站货品报价）对象

Alibaba.com offer（国际站货品报价）对象有 21 个字段，由阿里巴巴国际站的 1 个接口返回。每次调用 $0.0020。它是预览结构，之后可能调整。

给机器读：[export_offer schema](https://dataxapi.com/openapi.json#/components/schemas/export_offer)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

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
| `price_type` | 文本 | `compact` | tiered 按数量或 by_sku 按规格：`tiered`、`by_sku` |
| `price_min` | 金额 | `compact` | 最低单价 |
| `price_max` | 金额 | `compact` | 最高单价 |
| `price_tiers` | 对象列表 | `compact` | 阶梯价 |
| `price_tiers[].min_quantity` | 整数 | `compact` | 数量下限 |
| `price_tiers[].max_quantity` | 整数 | `compact` | 数量上限 |
| `price_tiers[].price` | 金额 | `compact` | 单价 |
| `skus` | 对象列表 | `compact` | 规格与选项 |
| `skus[].sku_id` | 文本 | `compact` | 规格编号 |
| `skus[].options` | 文本列表 | `compact` | 选项与取值 |
| `minimum_order` | 整数 | `compact` | 起订量 |
| `unit` | 文本 | `compact` | 计量单位 |
| `ship_from` | 文本 | `compact` | 发货国家代码 |
| `lead_times` | 对象列表 | `compact` | 不同数量对应的备货时间 |
| `lead_times[].min_quantity` | 整数 | `compact` | 数量下限 |
| `lead_times[].max_quantity` | 整数 | `compact` | 数量上限 |
| `lead_times[].days` | 整数 | `compact` | 备货天数 |
| `video` | 链接 | `compact` | 视频链接 |

## 返回 Alibaba.com offer（国际站货品报价）的接口

### 阿里巴巴国际站

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [阿里巴巴国际站商品详情](https://dataxapi.com/zh/apis/alibaba/products/get.md) | `GET /v1/alibaba/products/get` | 国际站货品报价 | $0.0020 / 次 |

## 示例

`alibaba.products.get` 返回的一条，录制于 2026-12-29 18:49 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "id": "1942685320829262",
  "title": "Weekend hiking: a beginner's guide in 8 minutes",
  "url": "https://www.dataxapi.com/examples/1942685320829262",
  "price": "0.35",
  "currency": "USD",
  "images": [
    "https://images.dataxapi.com/examples/7a660389b0e75435.jpg",
    "https://images.dataxapi.com/examples/f7045fa110b5e027.jpg",
    // … 另有 3 条
  ],
  "price_type": "tiered",
  "price_min": "0.35",
  "price_max": "0.85",
  "price_tiers": [
    { "min_quantity": 11, "max_quantity": 49, "price": "0.85" },
    { "min_quantity": 50, "max_quantity": 99, "price": "0.75" },
    // … 另有 2 条
  ],
  "skus": [
    {
      "sku_id": "110776510408",
      "options": ["Color: Brown"]
    }
  ],
  "minimum_order": 11,
  "unit": "piece",
  "ship_from": "CN",
  "lead_times": [
    { "min_quantity": 1, "max_quantity": 1000, "days": 7 }
  ],
  "video": null
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/alibaba/products/get.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/export_offer/)
