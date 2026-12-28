# 亚马逊 API

DataXAPI 查亚马逊美国站的公开商品数据：关键词搜索、ASIN 详情、卖家报价、买家评价、库存和 Best Sellers 热销榜，每次 $0.0003 起。不用亚马逊联盟账号，不用先攒推广订单。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search.md) | 关键词 · `GET /v1/amazon/products/search` | 商品列表 | $0.0003/次 |
| [亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search.md) | 关键词 · `GET /v1/amazon/enhanced/products/search` | 含推广位的商品列表 | $0.00594/次 |
| [亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get.md) | 商品编号 · `GET /v1/amazon/products/stock/get` | 库存读数 | $0.0150/次 |
| [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get.md) | 问题 · `POST /v1/amazon/assistant/get` | AI 回答与来源 | $0.01356/次 |

也叫：Amazon、亚马逊美国站

## 亚马逊的 8 个接口，各取什么

- [亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get.md)：用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片。
- [亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list.md)：用 ASIN 列出这个商品的各个卖家：卖家名、报价、币种和新旧成色，购物车卖家排在最前。
- [亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list.md)：用 ASIN 取亚马逊商品页上的买家评价：正文、星级和发表时间。
- [亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search.md)：按关键词搜亚马逊美国站，一次返回一页最多 60 个商品的 ASIN、标题、主图和链接，加 view=full 带页面标价。
- [亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get.md)：用 ASIN 查亚马逊商品现在至少能买到多少件，以及是否限购。
- [亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending.md)：按类目取亚马逊美国站 Best Sellers 热销榜：商品、价格、评价数和图片，可翻页。
- [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get.md)：把购物问题发给亚马逊的 AI 助手，取回它的完整回答和给出的来源，看它推荐哪些商品、有没有你的。可选国家。
- [亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search.md)：按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品。

## 接口

### 商品 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search.md) | 关键词 · `GET /v1/amazon/products/search` | 商品列表 | $0.0003/次 |
| [亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get.md) | 商品编号 · `GET /v1/amazon/products/get` | 商品 | $0.0030/次 |
| [亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get.md) | 商品编号 · `GET /v1/amazon/products/stock/get` | 库存读数 | $0.0150/次 |
| [亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list.md) | 商品编号 · `GET /v1/amazon/products/offers/list` | 卖家报价列表 | $0.0020/次 |
| [亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list.md) | 商品编号 · `GET /v1/amazon/products/reviews/list` | 评价列表 | $0.0030/次 |
| [亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending.md) | 关键词 · `GET /v1/amazon/products/trending` | 商品列表 | $0.0030/次 |

### 购物助手 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get.md) | 问题 · `POST /v1/amazon/assistant/get` | AI 回答与来源 | $0.01356/次 |

### 增强搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search.md) | 关键词 · `GET /v1/amazon/enhanced/products/search` | 含推广位的商品列表 | $0.00594/次 |

## 用 DataXAPI 实查：同一个 ASIN，跟卖价差 13 倍

只看商品页上的现价，看不到旁边的卖家在卖多少。用 `amazon.products.offers.list` 查一个 ASIN（$0.0020），拿回 10 个报价：

| 报价 | 报价条数 | 成色 |
| --- | --- | --- |
| $18.97（含购物车卖家） | 2 | 全新 |
| $29.99 | 1 | 全新 |
| $138.72 | 1 | 二手，近新 |
| $249.99 | 6 | 全新 |

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 一次真实查询：一个词的整个搜索结果里谁在投广告

`amazon.enhanced.products.search` 查 `summer running shoes`，一次拿回 104 个商品的名次、价格、评分和是否广告。广告位出现在第 4、50、99 和 104 位，商品中位价 $43.69，其中 13 个商品评价过万。每天跑一次，就能看到自己的商品和对手的广告位怎么变。

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## 亚马逊官方接口给谁用、给什么

亚马逊有两套官方接口，各有对象。面向联盟推广的 Creators API 接替已宣布停用的 PA-API 5，官方列的前提是先加入 Amazon Associates，经它访问商品接口的，近 30 天要有至少 10 笔合格成交。它提供商品搜索、按 ASIN 查详情、变体和类目四种操作，没有评价正文。

SP-API 给亚马逊的卖家和自营供货方用，要有卖家账号授权，主要管自己的订单、发货、付款和库存，也能按 ASIN 查一些报价信息。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 任意商品的现价 | Creators API，近 30 天要有 10 笔推广成交 | `amazon.products.get`，每次 $0.0030 |
| 评价正文和星级 | Creators API 的四种操作里没有 | `amazon.products.reviews.list`，每次 $0.0030 |
| 所有卖家的报价 | SP-API，要有卖家账号授权 | `amazon.products.offers.list`，每次 $0.0020 |
| 类目热销榜 | 四种操作里没有榜单 | `amazon.products.trending`，每次 $0.0030 |

读取于 2026-12-22，来自平台自己的文档：[亚马逊：Creators API 介绍和前提](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) · [亚马逊：Creators API 注册](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api) · [亚马逊：什么是 SP-API](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api)

## 调用前要知道的

- **每页条数**：列表每页 10 到 250 条，各接口不同。5 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：8 个接口里有 5 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 没有亚马逊联盟账号，能用接口查商品价格吗？

能。用 ASIN 调 `amazon.products.get`，每次 $0.0030，返回标题、描述、现价、币种和图片。官方的 Creators API 要先加入联盟，经它访问商品接口还要求近 30 天有 10 笔合格成交。

### 监控 100 个竞品每天要花多少钱？

每天每个 ASIN 查一次详情，一个月 3,000 次，合计 $9.00。只盯跟卖价就用报价接口，同样次数是 $6.00。

### 能看到自己的商品在某个词下排第几吗？

能。`amazon.enhanced.products.search` 返回每个商品的名次和是否广告，一次最多 250 个，每次 $0.00594。拿自己的 ASIN 在结果里找就是当前名次。

### 通过 API 能拿到亚马逊的哪些数据？

8 个接口：商品、assistant、enhanced。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用亚马逊 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/amazon/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 亚马逊 API 怎么收费？

按次收费，没有订阅。一次 $0.0003 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么监控亚马逊竞品：价格、跟卖和搜索排名一起看](https://dataxapi.com/zh/guides/track-amazon-competitor-prices.md)
- [怎么从 1688 找货，再算亚马逊上能不能卖](https://dataxapi.com/zh/guides/source-on-1688-and-check-amazon-prices.md)
- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [1688 以图搜货怎么用 API 做？一张图找到同款货源](https://dataxapi.com/zh/answers/1688-image-search-api.md)
- [亚马逊商品数据 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/amazon-product-data-apis.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/amazon/)
