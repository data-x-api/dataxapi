# Shopee API

DataXAPI 按关键词搜 Shopee（虾皮）新加坡站商品，每次 $0.0150；用商品号和店铺编号列出全部规格和能不能买，每次 $0.0015。不用 Shopee 卖家账号。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search.md) | 关键词 · `GET /v1/shopee/products/search` | 商品列表 | $0.0150/次 |
| [Shopee 虾皮商品规格与库存状态](https://dataxapi.com/zh/apis/shopee/products/skus/list.md) | 商品编号 + 店铺编号 · `GET /v1/shopee/products/skus/list` | 商品规格列表 | $0.0015/次 |

也叫：虾皮、虾皮购物、虾皮商城

## Shopee 的 2 个接口，各取什么

- [Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search.md)：按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片。
- [Shopee 虾皮商品规格与库存状态](https://dataxapi.com/zh/apis/shopee/products/skus/list.md)：用商品号和店铺编号列出 Shopee（虾皮）商品的每个规格，标明现在能不能买。

## 接口

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search.md) | 关键词 · `GET /v1/shopee/products/search` | 商品列表 | $0.0150/次 |
| [Shopee 虾皮商品规格与库存状态](https://dataxapi.com/zh/apis/shopee/products/skus/list.md) | 商品编号 + 店铺编号 · `GET /v1/shopee/products/skus/list` | 商品规格列表 | $0.0015/次 |

## 用 DataXAPI 实查：一个手机壳有 100 个规格

用 `shopee.products.skus.list` 查一款手机壳，一次返回 100 个规格（颜色乘机型），全部可买，花了 $0.0015。铺货前先看对手把规格拆到多细，比看标题有用。

再用 `shopee.products.search` 搜 `wireless mouse`，20 个商品标价 S$4.91 到 S$199，中位 S$63.88，罗技和雷蛇的型号排在前面。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## Shopee 开放平台给谁用、给什么

Shopee 文档写明开放平台服务两类开发者：给卖家做软件的服务商，和有开发能力的卖家。接口覆盖订单、商品、营销，用来经营自己或已授权的店铺。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 搜全站商品和标价 | 面向自己或已授权的店铺 | `shopee.products.search`，每次 $0.0150 |
| 别人商品的规格和是否可买 | 要店铺授权 | `shopee.products.skus.list`，每次 $0.0015 |

读取于 2026-12-22，来自平台自己的文档：[Shopee 开放平台：介绍](https://open.shopee.com/developer-guide/4)

## 调用前要知道的

- **每页条数**：列表每页 20 到 500 条，各接口不同。每个列表只有一页，没有下一页可取。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 店铺编号和商品号从哪里来？

搜索结果每条都带：`id` 是商品号，`shop.id` 是店铺编号，两个一起传给 `shopee.products.skus.list`。

### 通过 API 能拿到 Shopee 的哪些数据？

2 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Shopee API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/shopee/products/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Shopee API 怎么收费？

按次收费，没有订阅。一次 $0.0015 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/shopee/)
