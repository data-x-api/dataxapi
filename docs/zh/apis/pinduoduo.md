# 拼多多 API

2 个接口读取拼多多商品、拼单价、券后展示价和销量标签，也能一次核对 1 至 50 个商品的百亿补贴状态，每次 $0.0120 起，失败不扣费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search.md) | 关键词 · `GET /v1/pinduoduo/products/search` | 拼单商品列表 | $0.0120/次 |
| [拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list.md) | 商品编号列表 · `POST /v1/pinduoduo/products/subsidy/list` | 百亿补贴标记列表 | $0.0120/次 |

也叫：Pinduoduo、拼多多商城

## 拼多多的 2 个接口，各取什么

- [拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search.md)：按关键词搜一页约 20 件商品，分开返回拼单价、券后展示价、销量原文、展示销量与估算标记，可用商品号批查百亿补贴。
- [拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list.md)：每批查 1 至 50 个商品号是否在当前百亿补贴池，按首次出现顺序去重，每个不同编号返回一项，整批计费，不存在的商品号也标为 false。

## 接口

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search.md) | 关键词 · `GET /v1/pinduoduo/products/search` | 拼单商品列表 | $0.0120/次 |
| [拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list.md) | 商品编号列表 · `POST /v1/pinduoduo/products/subsidy/list` | 百亿补贴标记列表 | $0.0120/次 |

## 查一页露营推车，再核对两件商品

用 `pinduoduo.products.search` 搜“露营推车”，这一页有 20 件，花 $0.0120。其中两件拼单价只差 0.22 元。对照商品号再看规格，才能判断价差来自车身、配件还是优惠。

销量“34.5万+”保留在 `sales_count_label`，`display_sales_count` 是 345000，`display_sales_count_estimated` 为 true。做月报时保留原文，两个估算值相减不能当月销量。

另一次用 `pinduoduo.products.subsidy.list` 同批查 5 个商品号，花 $0.0120，其中 1 个命中。搜一页后把选中的商品号一次查完，两次合计 $0.0240。

| 商品号 | 拼单价（元） | 券后展示价（元） | 销量标签 |
| --- | --- | --- | --- |
| 1014177893808 | 45.90 | 45.90 | 3.1万+ |
| 758668302780 | 45.68 | 45.68 | 34.5万+ |

录于 2026-12-30。价格和结果随时在变，再调一次就是当天的。

## 做零售比价时该留哪些信息

拼多多官网有商家入驻和 App 下载入口。做公开商品比价时，用 DataXAPI 的 API Key 查商品号和链接即可。下单前打开链接核对同一规格和收货地的结算价，券后展示价不代表每位买家都能按该价成交。

读取于 2026-12-30，来自平台自己的文档：[拼多多官网](https://www.pinduoduo.com/)

## 调用前要知道的

- **每页条数**：搜索每页约 20 件，续查时把 page.next_cursor 作为 cursor 传回。百亿补贴每批提交 1 至 50 个商品号，一次返回，不分页。
- **给不了的字段**：2 个接口都能填满它返回的对象的每个字段。

## 常见问题

### 查 50 个商品收几次钱？

每次 $0.0120 起。每批提交 1 至 50 个商品号，整批只扣一次。重复编号也占输入名额，按首次出现的顺序各返回一项。

### 补贴标记为 false 就表示下架吗？

false 表示未命中当前百亿补贴池，不存在的商品号也返回 false。判断是否仍在售，请同时核对商品链接。

### 怎么判断券后价变了？

每天保留商品号、采集时间、拼单价和券后展示价。先对齐同一规格，再比较两天价差，补贴状态单独留一列。

### 通过 API 能拿到拼多多的哪些数据？

2 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用拼多多 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/pinduoduo/products/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 拼多多 API 怎么收费？

每次 $0.0120 起，失败不扣费。搜索按页，百亿补贴按批，一批查 1 至 50 个商品号，按首次出现顺序去重。

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/pinduoduo/)
