# 商品与评价：什么在卖、买家怎么评？

商品与评价能在 6 个平台上跑：示例这一轮调 4 次，最多花 $0.008。

按关键词搜一页商品，再取排在前面的几个商品各一页买家评价，排成一张表：每条评价一行，旁边是商品名、价格、销量。搜索一次、每个商品的评价各一次计费的调用。

**在小红书商城搜「保温杯」**

| 商品 | 价格 | 已售 |
| --- | --- | --- |
| 现货！简约316不锈钢保温杯一盖三饮… | ¥39.9 | 11,400 |
| 保温杯不锈钢316韩式ins风创意卡通… | ¥44.85 | 3,749 |
| …智能显温保温杯女生便携高颜值… | ¥21.9 | 2,381 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [小红书商品搜索](../apis/xiaohongshu/shop/products/search.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill product-research：https://dataxapi.com/skills/product-research.zip

[下载技能包](https://dataxapi.com/skills/product-research.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.008 (最多这么多。失败的调用不收费)
- 调用次数：4 (用示例输入时)
- 硬上限：11 次调用, 任何一轮都不会开得比 $0.17 高

## 可以这样问

- TikTok Shop 上哪些瑜伽垫在卖，买家评价里怎么说？
- 在小红书上搜这个商品词，把排在前三的商品评价读一遍。
- 这个品类的买家最常抱怨什么？

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run products platform=tiktok 'query=yoga mat' products=3 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [TikTok Shop 商品搜索](../apis/tiktok/shop/products/search.md) `GET /v1/tiktok/shop/products/search` | 1 × $0.002 | $0.002 |
| [TikTok Shop 商品评价](../apis/tiktok/shop/products/reviews/list.md) `GET /v1/tiktok/shop/products/reviews/list` | 3 × $0.002 | $0.006 |

4 次调用 · 最多 $0.008. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run products platform=tiktok 'query=yoga mat' products=3 --yes --max-spend 0.008 --out products.csv
```

3. 把结果排成一张表：9 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 商品名 | 价格 | 销量 | 评分 | 评价 | 评价时间 |
| --- | --- | --- | --- | --- | --- |
| 6 毫米防滑瑜伽垫 | 18.99 | 12840 | 5 | 手出汗也不打滑，铺开就平。 | 2026-10-09T08:12:40Z |
| 6 毫米防滑瑜伽垫 | 18.99 | 12840 | 3 | 垫子不错，头一周味道有点大。 | 2026-10-05T19:30:02Z |
| 软木旅行瑜伽垫 | 32.50 | 2210 | 5 | 折起来能放进登机箱，薄，和描述一致。 | 2026-10-10T14:55:13Z |

全部 9 列：`product_id` (商品编号)、`product` (商品名)、`price` (价格)、`currency` (币种)、`sold` (销量)、`rating` (评分)、`text` (评价)、`reviewer` (评价者)、`published_at` (评价时间)

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 电商平台 | `tiktok` |
| `query` | 文本 | 商品关键词 | `yoga mat` |
| `products` | 整数 | 取前几个商品的评价，每个商品是一次计费的调用。1 到 10。默认：3 | `3` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：TikTok
- 调用：3
- 扣费：$0.0045
- 行数：14
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [选品和商品研究](https://dataxapi.com/zh/solutions/products/?ref=gh-answers)

它用到的 4 个接口：[TikTok Shop 商品评价](../apis/tiktok/shop/products/reviews/list.md) ($0.002)、[TikTok Shop 商品搜索](../apis/tiktok/shop/products/search.md) ($0.002)、[小红书商品评价](../apis/xiaohongshu/shop/products/reviews/list.md) ($0.02)、[小红书商品搜索](../apis/xiaohongshu/shop/products/search.md) ($0.02)

能跑的平台：[1688 API](../apis/alibaba_1688.md)、[速卖通 API](../apis/aliexpress.md)、[亚马逊 API](../apis/amazon.md)、[京东 API](../apis/jd.md)、[TikTok API](../apis/tiktok.md)、[小红书 API](../apis/xiaohongshu.md)

---

按目录修订号 bcc5f20474afd972、价目版本 169生成。 [网页版](https://dataxapi.com/zh/skills/products/?ref=gh-answers)
