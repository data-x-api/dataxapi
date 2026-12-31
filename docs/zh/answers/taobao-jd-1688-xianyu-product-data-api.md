# 淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？

能用。DataXAPI 注册后就能按关键词搜淘宝天猫、京东、1688 和闲鱼，不用开店，也不用申请各家开放平台的应用。同一个词四家各搜一次，合计 $0.072；京东和 1688 按商品号查一件，每次 $0.005。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号 | [`taobao.products.search`](../apis/taobao/products/search.md) | $0.03 / 次 |
| 按关键词搜京东商品，一页 20 个，含价格、评价数、店铺和商品号，可翻页 | [`jd.products.search`](../apis/jd/products/search.md) | $0.02 / 次 |
| 按关键词搜 1688 货源，一页最多 60 个，含人民币价格、店铺和货号，同一货号只出现一次等 | [`alibaba_1688.products.search`](../apis/alibaba_1688/products/search.md) | $0.002 / 次 |
| 按关键词搜闲鱼在卖的二手商品，一次 20 个，含标价、图片、商品号和链接 | [`xianyu.products.search`](../apis/xianyu/products/search.md) | $0.02 / 次 |
| 用店铺编号列出一家淘宝店在卖的商品，一次最多 20 个：标题、标价、图片和商品号 | [`taobao.sellers.products.list`](../apis/taobao/sellers/products/list.md) | $0.015 / 次 |
| 用京东商品号查标题、现价、全部图片和店铺编号 | [`jd.products.get`](../apis/jd/products/get.md) | $0.005 / 次 |
| 用京东商品号列出各个规格的名称、单价和有没有货 | [`jd.products.skus.list`](../apis/jd/products/skus/list.md) | $0.025 / 次 |
| 用京东商品号翻页取买家评价：正文、星级和发表时间，一页最多 10 条 | [`jd.products.reviews.list`](../apis/jd/products/reviews/list.md) | $0.02 / 次 |
| 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存等 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 / 次 |
| 用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号等 | [`alibaba_1688.products.image.search`](../apis/alibaba_1688/products/image/search.md) | $0.015 / 次 |
| 用闲鱼商品号查标价、卖家写的描述和图片，加 view=full 带是否包邮 | [`xianyu.products.get`](../apis/xianyu/products/get.md) | $0.015 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四个平台各能查什么，多少钱一次？

价格都是人民币。四个平台的搜索结果每条都带商品号和链接，方便第二天对上同一件货。表里的件数是一次最多返回多少。

| 想查什么 | 接口 | 一次返回 | 每次 |
| --- | --- | --- | --- |
| 搜淘宝天猫商品 | [`taobao.products.search`](../apis/taobao/products/search.md) | 最多 20 件：标题、价格、图片、店铺名 | $0.03 |
| 一家淘宝店在卖什么 | [`taobao.sellers.products.list`](../apis/taobao/sellers/products/list.md) | 最多 20 件：标题、标价、图片 | $0.015 |
| 搜京东商品 | [`jd.products.search`](../apis/jd/products/search.md) | 一页最多 20 件，可翻页，带评价数和店铺 | $0.02 |
| 京东一件商品的现价 | [`jd.products.get`](../apis/jd/products/get.md) | 标题、现价、全部图片 | $0.005 |
| 京东各规格的价格和库存 | [`jd.products.skus.list`](../apis/jd/products/skus/list.md) | 最多 5 个规格：名称、单价、有没有货 | $0.025 |
| 京东买家评价 | [`jd.products.reviews.list`](../apis/jd/products/reviews/list.md) | 一页最多 10 条，可翻页：正文、星级、时间 | $0.02 |
| 搜 1688 货源 | [`alibaba_1688.products.search`](../apis/alibaba_1688/products/search.md) | 一页最多 60 件，可翻页；加 `view=full` 带起订量（商品标了的） | $0.002 |
| 1688 一件货的批发价 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | 价格、图片、店铺、已售件数；加 `view=full` 带起订量、各规格单价和库存、发货地、运费（商品标了的） | $0.005 |
| 搜闲鱼在售商品 | [`xianyu.products.search`](../apis/xianyu/products/search.md) | 最多 20 件：标题、标价、图片 | $0.02 |
| 闲鱼一件商品 | [`xianyu.products.get`](../apis/xianyu/products/get.md) | 标价、卖家写的描述、图片 | $0.015 |

## 各家自己的开放平台，给谁用？

管自己店里的商品、库存和订单，用官方接口。要看别家的商品和价格，先看这张表：

| 平台 | 官方接口面向谁 | 按关键词搜全站商品 |
| --- | --- | --- |
| 淘宝天猫 | 商家和服务商；推广者另有淘宝客接口 | 商品接口的文档写明“当前暂不提供商品搜索 api”；淘宝客接口只覆盖推广商品 |
| 京东 | 宙斯给商家和服务商，京东联盟给推广者 | 京东联盟有，要另外申请高级权限 |
| 1688 | 要打通店铺的服务商；除公开数据外要会员授权，访问令牌 10 小时过期 | 要应用和对应的接口权限 |
| 闲鱼 | 有闲鱼店铺的服务商和商家 | 开放能力里没有 |

## 实测：搜罗技 M185，四家返回的价格差多少？

2026 年 12 月 23 日，用“罗技M185 无线鼠标”在四家各搜一页，花了 $0.072，只留标题里有 M185 的。里面仍有配件、其他型号和不同成色，所以这是搜索结果的价格分布，不是同一只鼠标的比价：

| 平台 | 返回 | 标题有 M185 | 最低 | 中位 |
| --- | --- | --- | --- | --- |
| 京东 | 20 | 13 | ¥61.20 | ¥94 |
| 1688 | 60 | 20 | ¥9 | ¥38.85 |
| 淘宝天猫 | 20 | 19 | ¥19 | ¥34 |
| 闲鱼（挂牌价，新旧都有） | 20 | 20 | ¥12 | ¥18.88 |

## 怎么从搜索结果里挑出真正的同款？

先别信最低价，最低的往往不是同一件东西。上面 1688 的 ¥9 是标题带 M185 的另一款鼠标，淘宝 ¥19 那一档混着单卖的接收器，闲鱼 ¥12 的三件里有两件不带接收器。先按型号筛标题，再看中位价摸清大致价位，最后打开链接核对规格，挑出真正的同款，记下商品号。之后京东、1688、闲鱼按商品号查这几件；淘宝每天搜同一个词，用商品号对上两次都出现的商品。

## 1688 的起订量和规格批发价怎么批量拿？

搜索先给货号，详情再给每个规格的价。搜 2 页最多拿到 120 个货号，去掉重复的再逐个查，合计最多 $0.604。查详情时加 `view=full`，起订量在 `ext.minimum_order`，各规格的单价和库存在 `ext.variants`；有的商品没标起订量或运费，那一项就是空的，算成本时别当成 0。手里只有商品图，用 `alibaba_1688.products.image.search` 找最相近的 5 个货源，每次 $0.015。

## 可以用英文搜吗？

1688 可以：12 月 22 日搜 wireless mouse 和“无线鼠标”，返回的是同样 60 件货。淘宝也能搜，但结果不同：同一天两个词各返回 20 件和 17 件，没有一件相同，英文词找到的是标题里写了英文的商品，想看国内买家看到的货要用中文词。

## 每天盯价，一个月多少钱？

一个词在四家每天各搜一次，30 天合计 $2.16。固定盯 100 件京东商品，每天查一次，30 天合计 $15.00；换成 100 件 1688 货源，是 $15.00。新账户赠 $0.1，够四家各搜一次，不用绑卡。出错不收费。接上 MCP 后，也可以直接让 Claude、Cursor 这类 AI 助手去搜、去比，说清型号和“只看全新单只”就行。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 淘宝商品搜索，$0.03 / 次
npx dataxapi call taobao.products.search 'query=保温杯'

# 京东商品搜索，$0.02 / 次
npx dataxapi call jd.products.search 'query=华为手机'

# 1688 货源搜索，$0.002 / 次
npx dataxapi call alibaba_1688.products.search 'query=数据线'

# 京东商品搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call jd.products.search 'query=华为手机' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/taobao/products/search" \
  --data-urlencode "query=保温杯" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`taobao.products.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "4cdfc67d-e012-4a8b-a5e4-d35444818baa",
  "data": {
    "items": [
      {
        "id": "1390414548271301",
        "url": "https://www.dataxapi.com/examples/1390414548271301",
        "title": "保温杯 经典款",
        "price": "169",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/154575643d2597f6.jpg",
          "https://images.dataxapi.com/examples/c576d1ec1d3f3b95.jpg",
          // … 另有 2 条
        ],
        "shop": { "name": "小满生活馆" }
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "taobao.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:37:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.03",
      "currency": "USD",
      "balance_after": "9.97"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- 淘宝开放平台：taobao.products.search
- 淘宝客：商品详情接口
- 京东联盟开放平台：接口列表
- 1688 开放平台：API 授权说明
- 闲鱼开放平台

## 接着看

- [1688 以图搜货怎么用 API 做？一张图找到同款货源](1688-image-search-api.md)
- [怎么批量核对拼多多百亿补贴，区分拼单价和券后价？](pinduoduo-group-price-subsidy-batch.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](competitor-price-monitoring-api.md)
- [怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](1688-factory-profile-catalog-match.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api/
