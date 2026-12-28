# 淘宝 API

DataXAPI 按关键词搜淘宝天猫商品，返回标题、价格、图片和店铺名，每次 $0.0300；用店铺编号列出一家店在卖的商品，每次 $0.0150，两个都是一次最多 20 个。不是商家也能用，不用淘宝开放平台的应用。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search.md) | 关键词 · `GET /v1/taobao/products/search` | 商品列表 | $0.0300/次 |
| [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list.md) | 店铺编号 · `GET /v1/taobao/sellers/products/list` | 商品列表 | $0.0150/次 |

也叫：Taobao、天猫、淘宝网

## 淘宝的 2 个接口，各取什么

- [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search.md)：按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号。
- [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list.md)：用店铺编号列出一家淘宝店在卖的商品，一次最多 20 个：标题、标价、图片和商品号。

## 接口

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search.md) | 关键词 · `GET /v1/taobao/products/search` | 商品列表 | $0.0300/次 |

### 店铺 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list.md) | 店铺编号 · `GET /v1/taobao/sellers/products/list` | 商品列表 | $0.0150/次 |

## 用 DataXAPI 实查：“保温杯”第一页卖什么价

用 `taobao.products.search` 搜“保温杯”，返回 20 个商品，来自 12 家店，标价 ¥25.80 到 ¥183.05，中位 ¥94。20 个标题里，“高颜值”出现在 13 个，“大容量”在 9 个，“圣诞礼物”在 3 个。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 一次真实查询：一家数码店挂了什么、标价多少

用 `taobao.sellers.products.list` 传一家数码配件旗舰店的店铺编号，返回 20 个在卖的商品，标价 ¥19.87 到 ¥900，中位 ¥56.20，从充电线、扩展坞到相机电池都有。`original_price` 是商品的标价，不含优惠；想看搜索页上的现价，用 `taobao.products.search`。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 淘宝开放平台给谁用、给什么

淘宝的商品接口里没有面向全站的商品搜索。`taobao.products.search` 名字像，但官方文档写得很直白：“只有天猫商家发布商品时才需要用到，并非商品搜索 api，当前暂不提供商品搜索 api”。做推广的淘宝客另有一套物料搜索，给推广者用。

淘宝客的商品详情接口 `taobao.tbk.item.details.upgrade.get` 免费，也不需要用户授权，但要先申请应用和接口权限，而且只覆盖参加推广的商品，返回哪些字段看权限等级。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按关键词搜全站商品 | 商品接口写明暂不提供 | `taobao.products.search`，一次最多 20 个，每次 $0.0300 |
| 开始用之前 | 建应用、申请接口权限、签名调用 | 注册后拿 Key 就能调 |
| 一家店在卖什么 | 要这家店授权 | `taobao.sellers.products.list`，一次最多 20 个，每次 $0.0150 |

读取于 2026-12-22，来自平台自己的文档：[淘宝开放平台：taobao.products.search](https://developer.alibaba.com/docs/api.htm?apiId=5) · [淘宝客：商品详情接口](https://open.taobao.com/api.htm?docId=64757&docType=2)

## 调用前要知道的

- **每页条数**：列表每页 20 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 不是商家，能调用淘宝商品搜索接口吗？

能。淘宝自己的商品接口不提供全站搜索，用 DataXAPI 注册后就能调：搜一次 $0.0300，最多 20 个商品；看一家店在卖什么，每次 $0.0150。不看你是不是商家。

### 可以用英文搜淘宝吗？

能搜，但结果和中文词不一样。12 月 22 日搜 wireless mouse 返回 20 件，搜“无线鼠标”返回 17 件，没有一件相同，英文词搜到的都是标题里带英文的商品。想看淘宝买家平时看到的货，用中文词搜。价格是人民币。

### 怎么用接口盯淘宝上一类商品的价格？

固定关键词，每天搜一次，把商品号、价格和日期存下来，隔天用商品号对：同一个商品号价格变了就是调价，新出现的是新排进来的。一个词 30 天合计 $0.90，10 个词 $9.00。一次最多 20 个，想看得更全，就把词写具体，例如加上型号、容量，分几个词搜。

### 通过 API 能拿到淘宝的哪些数据？

2 个接口：商品、店铺。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用淘宝 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/taobao/products/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 淘宝 API 怎么收费？

按次收费，没有订阅。一次 $0.0150 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/taobao/)
