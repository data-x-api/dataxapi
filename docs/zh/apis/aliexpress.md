# 速卖通 API

DataXAPI 按关键词搜速卖通（AliExpress）商品，一次最多 60 个，每次 $0.0020；用商品号查详情和买家评价，每次 $0.0030。不用速卖通卖家授权。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search.md) | 关键词 · `GET /v1/aliexpress/products/search` | 商品列表 | $0.0020/次 |
| [速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list.md) | 商品编号 · `GET /v1/aliexpress/products/reviews/list` | 评价列表 | $0.0030/次 |
| [速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get.md) | 商品编号 · `GET /v1/aliexpress/products/get` | 商品 | $0.0030/次 |

也叫：AliExpress、全球速卖通

## 速卖通的 3 个接口，各取什么

- [速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get.md)：用速卖通（AliExpress）商品号查标题、描述、价格、评价数、图片和店铺。
- [速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list.md)：用商品号翻页取速卖通（AliExpress）买家评价：正文、星级和发表时间，一页 20 条。
- [速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search.md)：按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号。

## 接口

### 商品 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search.md) | 关键词 · `GET /v1/aliexpress/products/search` | 商品列表 | $0.0020/次 |
| [速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get.md) | 商品编号 · `GET /v1/aliexpress/products/get` | 商品 | $0.0030/次 |
| [速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list.md) | 商品编号 · `GET /v1/aliexpress/products/reviews/list` | 评价列表 | $0.0030/次 |

## 用 DataXAPI 实查：60 个水杯，一半标价不到 $1.52

用 `aliexpress.products.search` 搜 `water bottle`，一次 60 个，标价 $0.33 到 $208.48，中位 $1.52。另取了一个商品的第一页评价，20 条平均 4.85 星。选品时先看价格带，再看评价。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 速卖通开放平台给谁用、给什么

速卖通开放平台的文档写明：调用任何接口之前，必须先完成卖家对应用的授权，拿到访问令牌。它管的是卖家自己的商品、订单和库存。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 搜别人的商品 | 要卖家授权，管自己的商品 | `aliexpress.products.search`，每次 $0.0020 |
| 买家评价 | 面向已授权的店铺 | `aliexpress.products.reviews.list`，一页 20 条，每次 $0.0030 |

读取于 2026-12-22，来自平台自己的文档：[速卖通开放平台：开发者文档](https://openservice.aliexpress.com/doc/doc.htm)

## 调用前要知道的

- **每页条数**：列表每页 20 到 60 条，各接口不同。2 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：3 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 取一个商品的 500 条评价要多少钱？

一页 20 条，25 页合计 $0.0750，每条带星级、正文和时间。

### 通过 API 能拿到速卖通的哪些数据？

3 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用速卖通 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/aliexpress/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 速卖通 API 怎么收费？

按次收费，没有订阅。一次 $0.0020 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/apis/aliexpress/)
