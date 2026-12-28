# 闲鱼 API

DataXAPI 按关键词搜闲鱼在卖的二手商品，用卖家编号列出他挂着的全部东西，取此刻的热搜词，每次 $0.0020 起。不用闲鱼店铺，也不用服务商资质。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search.md) | 关键词 · `GET /v1/xianyu/products/search` | 商品列表 | $0.0200/次 |
| [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending.md) | 无需参数 · `GET /v1/xianyu/keywords/trending` | 购物搜索词列表 | $0.0020/次 |
| [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get.md) | 商品编号 · `GET /v1/xianyu/products/get` | 商品 | $0.0150/次 |
| [闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list.md) | 卖家编号 · `GET /v1/xianyu/sellers/products/list` | 商品列表 | $0.0040/次 |

也叫：Xianyu

## 闲鱼的 4 个接口，各取什么

- [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get.md)：用闲鱼商品号查标价、卖家写的描述和图片，加 view=full 带是否包邮。
- [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending.md)：取闲鱼此刻的热搜词和名次，看二手市场上大家在找什么。
- [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search.md)：按关键词搜闲鱼在卖的二手商品，一次 20 个，含标价、图片、商品号和链接。
- [闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list.md)：用卖家编号翻页列出一个闲鱼卖家挂着的商品：标题、标价和图片。

## 接口

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending.md) | 无需参数 · `GET /v1/xianyu/keywords/trending` | 购物搜索词列表 | $0.0020/次 |

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search.md) | 关键词 · `GET /v1/xianyu/products/search` | 商品列表 | $0.0200/次 |
| [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get.md) | 商品编号 · `GET /v1/xianyu/products/get` | 商品 | $0.0150/次 |

### 店铺 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list.md) | 卖家编号 · `GET /v1/xianyu/sellers/products/list` | 商品列表 | $0.0040/次 |

## 用 DataXAPI 实查：“蓝牙耳机”在闲鱼挂多少钱

用 `xianyu.products.search` 搜“蓝牙耳机”，拿回 20 个在卖商品，标价 ¥9.90 到 ¥68，中位 ¥26，其中 16 个在 ¥30 以下。同一天的闲鱼热搜前三是热水袋、电动车、儿童羽绒服（`xianyu.keywords.trending`）。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 闲鱼开放平台给谁用、给什么

闲鱼开放平台只开放给有闲鱼店铺的服务商和商家，能力是批量发布商品、管理订单和物流发货，没有面向全站的商品搜索。流程是先提交服务商资料等审核，再申请 Appkey 开通权限。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按关键词看全站标价 | 开放能力里没有 | `xianyu.products.search`，每次 $0.0200 |
| 某个卖家挂了什么 | 只管自己的店铺 | `xianyu.sellers.products.list`，每次 $0.0040 |
| 开始用之前 | 服务商入驻、行业审核、申请 Appkey | 注册后拿 Key 就能调 |

读取于 2026-12-22，来自平台自己的文档：[闲鱼开放平台](https://open.goofish.com/)

## 调用前要知道的

- **每页条数**：列表每页 10 到 20 条，各接口不同。3 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：4 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么用接口监控闲鱼上某个型号的价格？

固定一个关键词，每天查一次，把商品号、标价和日期存下来：同一个商品号降价就是卖家改价，新出现的商品号就是新货。一个词一个月 30 次，合计 $0.60。闲鱼标的是挂牌价，看行情用中位数，别用最低价。

### 通过 API 能拿到闲鱼的哪些数据？

4 个接口：关键词、商品、店铺。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用闲鱼 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/xianyu/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 闲鱼 API 怎么收费？

按次收费，没有订阅。一次 $0.0020 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/xianyu/)
