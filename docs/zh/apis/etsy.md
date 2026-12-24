# Etsy API

DataXAPI 按关键词搜 Etsy 商品，每次 $0.0020，返回标题、价格、图片和店铺；用商品号查标价和全部图片，每次 $0.0003。没有 Etsy 店铺也能用。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search.md) | 关键词 · `GET /v1/etsy/products/search` | 商品列表 | $0.0020/次 |
| [Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get.md) | 商品编号 · `GET /v1/etsy/products/get` | 商品 | $0.0003/次 |

## Etsy 的 2 个接口，各取什么

- [Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get.md)：用 Etsy 商品号查标题、基础标价、币种和全部图片。
- [Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search.md)：按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号。

## 接口

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search.md) | 关键词 · `GET /v1/etsy/products/search` | 商品列表 | $0.0020/次 |
| [Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get.md) | 商品编号 · `GET /v1/etsy/products/get` | 商品 | $0.0003/次 |

## 用 DataXAPI 实查：在 Etsy 搜水杯，出来的全是定制款

用 `etsy.products.search` 搜 `water bottle`，11 个商品标价 $8.50 到 $47.40，中位 $23.61，标题里全都写着刻字、印照片或印标志。最贵的 $47.40 是在品牌水杯上印名字和生日花。同一天在速卖通搜同一个词，60 个商品的中位标价是 $1.52：Etsy 上卖的是定制，不是杯子。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## Etsy 官方接口给谁用、给什么

Etsy Open API v3 现在主要给卖家自己用。Seller App 要有一个状态正常的 Etsy 店铺，只能授权自己的店；面向多个卖家的 Commercial Access 只有已经有获批 Personal App 的开发者才能申请，而 Personal App 已经停止新建。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 没有 Etsy 店铺 | 新开发者没有对应的应用类型 | 注册后就能调 |
| 按关键词搜商品 | 要有获批的应用 | `etsy.products.search`，每次 $0.0020 |
| 查一个商品的标价和图片 | 要有获批的应用 | `etsy.products.get`，每次 $0.0003 |

读取于 2026-12-22，来自平台自己的文档：[Etsy：Open API v3 文档](https://developers.etsy.com/documentation/)

## 调用前要知道的

- **每页条数**：列表每页 12 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 没有 Etsy 店铺，还能申请 Etsy API 吗？

按 Etsy 文档，新开发者能直接建的是 Seller App，前提是有一个状态正常的店铺；Personal App 已停止新建。只是想看商品和标价，用 `etsy.products.search` 就行，每次 $0.0020。

### 通过 API 能拿到 Etsy 的哪些数据？

2 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Etsy API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/etsy/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Etsy API 怎么收费？

按次收费，没有订阅。一次 $0.0003 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/apis/etsy/)
