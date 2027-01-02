# 1688 API

DataXAPI 用关键词搜 1688 货源，或用货号、链接查一件商品的价格区间、起订量、每个规格的批发价和库存、发货地和运费，每次 $0.0020 起。不用 1688 开放平台的应用，也不用商家授权。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search.md) | 图片链接 · `POST /v1/alibaba_1688/products/image/search` | 商品列表 | $0.0150/次 |
| [1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search.md) | 关键词 · `GET /v1/alibaba_1688/factories/search` | 源头工厂列表 | $0.0200/次 |
| [1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get.md) | 编号 · `GET /v1/alibaba_1688/factories/get` | 工厂资质 | $0.0030/次 |
| [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list.md) | 商品编号 或 链接 · `GET /v1/alibaba_1688/products/reviews/list` | 评价列表 | $0.0150/次 |

也叫：阿里巴巴1688、阿里巴巴中国站、阿里巴巴批发

## 1688 的 7 个接口，各取什么

- [1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get.md)：用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存、发货地和运费。
- [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search.md)：用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号，有起订量时加 view=full 查看。
- [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list.md)：用 1688 货号或链接取买家评价：正文、星级、购买的规格和发表时间。
- [1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search.md)：按关键词搜 1688 货源，一页最多 60 个，含人民币价格、店铺和货号，同一货号只出现一次，加 view=full 带起订量。
- [1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search.md)：按产品关键词找源头工厂，返回店名、工厂会员号、所在地、主营和推广标记，每次一页约 20 家，保留原始顺序。
- [1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get.md)：用会员编号核对一家店的工厂标记、成立日、诚信通年限、员工、面积、产线设备、加工方式、年交易额档位和起订量。
- [1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list.md)：按工厂会员号取一页在售商品，约 20 件，带起订量、单位、阶梯价和图片，用 id 直接查 1688 商品详情。

## 接口

### 商品 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search.md) | 图片链接 · `POST /v1/alibaba_1688/products/image/search` | 商品列表 | $0.0150/次 |
| [1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search.md) | 关键词 · `GET /v1/alibaba_1688/products/search` | 商品列表 | $0.0020/次 |
| [1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get.md) | 商品编号 或 链接 · `GET /v1/alibaba_1688/products/get` | 商品 | $0.0050/次 |
| [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list.md) | 商品编号 或 链接 · `GET /v1/alibaba_1688/products/reviews/list` | 评价列表 | $0.0150/次 |

### Factories (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search.md) | 关键词 · `GET /v1/alibaba_1688/factories/search` | 源头工厂列表 | $0.0200/次 |
| [1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get.md) | 编号 · `GET /v1/alibaba_1688/factories/get` | 工厂资质 | $0.0030/次 |
| [1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list.md) | 商品编号 · `GET /v1/alibaba_1688/factories/products/list` | 工厂在售商品列表 | $0.0150/次 |

## 用 DataXAPI 实查：标价 ¥0.55 的数据线，2 米纯铜的要 ¥2.05

搜索结果上只写最低价。用 DataXAPI 的 `alibaba_1688.products.get` 查一次（$0.0050），起订量在 `ext.minimum_order`，每个规格的批发价在 `ext.variants`。这次返回 1 条起批、运费 ¥1、广东深圳发货、已售 72,971 件，以及 12 种规格各自的单价和库存（加 `view=full` 返回，另有一条是包装说明）：

| 规格 | 起订量 | 批发单价 | 买 100 条 | 库存 |
| --- | --- | --- | --- | --- |
| 1.0 米，电镀铜 | 1 条 | ¥0.55 | ¥55 | 669,697 |
| 1.0 米，纯铜 | 1 条 | ¥1.35 | ¥135 | 927,269 |
| 2.0 米，纯铜 | 1 条 | ¥2.05 | ¥205 | 977,277 |
| 盒装，1.5 米，复合铜 | 1 条 | ¥1.65 | ¥165 | 895,326 |

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 一次真实查询：同一类货，42 家店的报价

用 `alibaba_1688.products.search` 搜“猫抓板”，一页 60 件，来自 42 家店，报价 ¥0.70 到 ¥56.80，中位 ¥11.15，58 件标 1 件起订。先搜一页摸清价格带，再挑几个货号查规格价，比逐个打开网页快得多。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 一次真实查询：用英文搜 1688，结果和中文一样

12 月 22 日分别搜 wireless mouse 和“无线鼠标”，返回的是同样 60 件货，只有先后略有不同，标题都是英文，价格都是人民币，中位 ¥14.80。所以不懂中文也能找货：用英文搜，拿到 `id`，再用 `alibaba_1688.products.get` 查规格价，那一步的标题和规格名是中文原文。

| 搜的词 | 第 1 件 | 价格 | 起订量 | 已售 |
| --- | --- | --- | --- | --- |
| wireless mouse | Inphic F1S Wireless Bluetooth Three-Mode Mouse… | ¥22 | 3 | 12.1 万+ |
| 无线鼠标 | 同一件 | ¥22 | 3 | 12.1 万+ |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 1688 开放平台给谁用、给什么

1688 开放平台按“授权”工作：除公开数据外，调用接口前必须拿到阿里巴巴会员的授权，访问令牌 10 小时过期，要用长时令牌刷新。它适合打通自己或客户的店铺：铺货、下单、管订单。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 看任意货源的规格批发价 | 要应用、签名和会员授权 | `alibaba_1688.products.get`，传货号或链接，每次 $0.0050 |
| 按关键词搜货源 | 要应用和对应接口权限 | `alibaba_1688.products.search`，一页 60 件，每次 $0.0020 |
| 买家评价 | 面向已授权店铺的订单 | `alibaba_1688.products.reviews.list`，每次 $0.0150 |

读取于 2026-12-22，来自平台自己的文档：[1688 开放平台：API 授权说明](https://open.1688.com/doc/apiAuth.htm)

## 调用前要知道的

- **每页条数**：列表每页 5 到 60 条，各接口不同。5 个列表里有 3 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：7 个接口里有 4 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么批量拿 1688 商品的起订量和规格价？

先用搜索接口按关键词翻页拿货号，再逐个查详情。1 次搜索加 60 次详情，合计 $0.302，就有 60 件货的价格区间、起订量、每个规格的单价和库存。

### 只有商品链接，没有货号，能查吗？

能。`alibaba_1688.products.get` 和评价接口都直接收 detail.1688.com 的商品链接。

### 通过 API 能拿到 1688 的哪些数据？

7 个接口：商品、factories。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 1688 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/alibaba_1688/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 1688 API 怎么收费？

按次收费，没有订阅。一次 $0.0020 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么从 1688 找货，再算亚马逊上能不能卖](https://dataxapi.com/zh/guides/source-on-1688-and-check-amazon-prices.md)
- [怎么把商品链接做成上架图和 9:16 展示短片](https://dataxapi.com/zh/guides/product-link-to-vertical-video.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api.md)
- [1688 以图搜货怎么用 API 做？一张图找到同款货源](https://dataxapi.com/zh/answers/1688-image-search-api.md)
- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/alibaba_1688/)
