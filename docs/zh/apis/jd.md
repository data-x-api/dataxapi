# 京东 API

DataXAPI 按关键词搜京东商品，用商品号查现价、每个规格的价格和有没有货、买家评价，每次 $0.0050 起。自营和第三方店铺的商品都能查，不用开店，也不用京东联盟账号。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search.md) | 关键词 · `GET /v1/jd/products/search` | 商品列表 | $0.0200/次 |
| [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list.md) | 商品编号 · `GET /v1/jd/products/reviews/list` | 评价列表 | $0.0200/次 |
| [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list.md) | 商品编号 · `GET /v1/jd/products/skus/list` | 商品规格列表 | $0.0250/次 |
| [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get.md) | 商品编号 · `GET /v1/jd/products/get` | 商品 | $0.0050/次 |

也叫：JD.com、京东商城

## 京东的 4 个接口，各取什么

- [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get.md)：用京东商品号查标题、现价、全部图片和店铺编号。
- [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list.md)：用京东商品号翻页取买家评价：正文、星级和发表时间，一页最多 10 条。
- [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search.md)：按关键词搜京东商品，一页 20 个，含价格、评价数、店铺和商品号，可翻页。
- [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list.md)：用京东商品号列出各个规格的名称、单价和有没有货。

## 接口

### 商品 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search.md) | 关键词 · `GET /v1/jd/products/search` | 商品列表 | $0.0200/次 |
| [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get.md) | 商品编号 · `GET /v1/jd/products/get` | 商品 | $0.0050/次 |
| [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list.md) | 商品编号 · `GET /v1/jd/products/reviews/list` | 评价列表 | $0.0200/次 |
| [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list.md) | 商品编号 · `GET /v1/jd/products/skus/list` | 商品规格列表 | $0.0250/次 |

## 用 DataXAPI 实查：飞天茅台五个规格的价格和库存

一个商品号下面常挂着不同年份、不同件数的规格，价格能差几倍。用 `jd.products.skus.list` 查一次（$0.0250）：

| 规格 | 京东价 | 有没有货 |
| --- | --- | --- |
| 飞天 53 度 500ml，单瓶，需预约 | ¥1,699 | 有 |
| 2026 年单瓶 | ¥1,832 | 有 |
| 2023 年单瓶 | ¥2,172 | 无 |
| 2025 年 6 瓶原箱 | ¥11,668 | 有 |
| 2024 年 6 瓶整箱 | ¥13,505 | 有 |

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 一次真实查询：搜“华为手机”，最便宜的是二手

用 `jd.products.search` 搜“华为手机”，一页 20 个，价格 ¥669 到 ¥9,499，中位 ¥5,874，其中 8 个来自自营店。最低的 ¥669 是二手店铺的旧款，所以比价时要连店铺名一起看，接口每条都带。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 京东官方接口给谁用、给什么

京东有两套官方接口。宙斯开发者中心面向商家和服务商，打通自己店铺的商品、订单和物流。京东联盟面向推广：能查商品详情、热销榜和佣金，按关键词查商品的 `jd.union.open.goods.query` 标着“申请”，要另外申请高级权限。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按关键词搜商品 | 京东联盟，要申请高级权限 | `jd.products.search`，一页 20 个，每次 $0.0200 |
| 各规格价格和有没有货 | 宙斯，面向自己的店铺 | `jd.products.skus.list`，每次 $0.0250 |
| 买家评价正文 | 京东联盟的接口列表里没有 | `jd.products.reviews.list`，每次 $0.0200 |

读取于 2026-12-22，来自平台自己的文档：[京东联盟开放平台：接口列表](https://union.jd.com/openplatform/api) · [京东宙斯开发者中心](https://jos.jd.com/api/index.htm)

## 调用前要知道的

- **每页条数**：列表每页 5 到 20 条，各接口不同。3 个列表里有 2 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：4 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 没有京东店铺，怎么用接口查价格和库存？

商品链接 item.jd.com 后面那串数字就是商品号。`jd.products.get` 查现价，每次 $0.0050；`jd.products.skus.list` 查每个规格的价格和有没有货，每次 $0.0250。

### 每天盯 200 个商品的价格要多少钱？

每个商品每天查一次，一个月 6,000 次，合计 $30.00。改成只在大促前后加密，平时隔天查，费用按次数减半。

### 通过 API 能拿到京东的哪些数据？

4 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用京东 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/jd/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 京东 API 怎么收费？

按次收费，没有订阅。一次 $0.0050 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api.md)
- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/jd/)
