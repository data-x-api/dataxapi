# 怎么让 AI 自动跨平台比价？一句话查六个电商平台

给 AI 接一个能同时查多个平台的接口，再说清查什么、怎么比。把 DataXAPI 的 MCP 接进 Claude、ChatGPT 或 Cursor，一句话就能同时搜亚马逊、沃尔玛、Temu、速卖通、Etsy 和 Shopee，六次搜索合计 $0.03094。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 按关键词搜沃尔玛美国站商品，返回标题、现价和原价、评分和评价数、卖家、图片和商品号，一次约 40 个 | [`walmart.products.search`](../apis/walmart/products/search.md) | $0.003 / 次 |
| 按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号 | [`temu.products.search`](../apis/temu/products/search.md) | $0.003 / 次 |
| 按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号 | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | $0.002 / 次 |
| 按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号 | [`etsy.products.search`](../apis/etsy/products/search.md) | $0.002 / 次 |
| 按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片 | [`shopee.products.search`](../apis/shopee/products/search.md) | $0.015 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先看清：同一个词，各平台卖的是不是同一类东西

我们在同一天用同一个词查了几家。下表是各平台返回结果的价格带，不是同款比价：无线鼠标在 Temu 的中位标价约是沃尔玛的三分之一，可两边的货不一样，沃尔玛 20 个里 8 个是罗技，Temu 10 个里 4 个是 Acer；水杯在 Etsy 全是定制款，和速卖通没法直接比。先看清这一点，再挑同一个型号去比。

| 搜的词 | 平台 | 返回 | 中位标价 | 最低到最高 |
| --- | --- | --- | --- | --- |
| wireless mouse | Temu | 10 | $5.75 | $1.99 到 $25.96 |
| wireless mouse | 沃尔玛 | 20 | $17.41 | $8.27 到 $78.94 |
| wireless mouse | Shopee 新加坡 | 20 | S$63.88 | S$4.91 到 S$199 |
| water bottle | 速卖通 | 60 | $1.52 | $0.33 到 $208.48 |
| water bottle | Etsy | 11 | $23.61 | $8.5 到 $47.4 |

## 直接粘给 AI 的话

“用 DataXAPI 在亚马逊、沃尔玛、Temu、速卖通上各搜一次 Logitech M185。只留标题里有这个型号的单品，去掉套装、配件和二手，把价格按今天的汇率换成美元，列成一张表，每行带商品链接。找不到同款的平台写‘没有’，不要拿相似款凑数。总花费不超过 $0.05。”

这句话有三处是关键：写明完整型号，并要求没有就写没有，AI 才不会拿相似款凑；统一币种；写明花费上限，AI 会带着上限去调。

## AI 收到这句话后，实际做了什么？

连上 MCP 后，AI 多了几个工具，它自己按顺序用。下面以沃尔玛为例，数字是 2026 年 12 月 22 日真实查到的：

| 步骤 | 用的工具和内容 | 拿回什么 |
| --- | --- | --- |
| 1. 找接口 | `find`：search products by keyword on Walmart | `walmart.products.search`、它的参数和单价；这一步不收费 |
| 2. 查一家 | `call`：`walmart.products.search`，`query` 是 logitech m185 wireless mouse，`max_price` 是 0.01 | 20 个商品，带标题、价格、币种、链接；$0.003 |
| 3. 换平台 | 还是 `call`，只换接口编号 | 字段名一样，直接拼到同一张表 |
| 4. 对型号 | AI 按你写的规则筛标题 | 20 个里 10 个写着 M185，单只、全新、有标价的 9 个，最低 $12.99 |

## 返回的字段一样吗？要不要每家写一套代码？

主要的都一样。标题在 `title`，价格在 `price`，币种在 `currency`，商品链接在 `url`，写一套就能读所有平台；店铺、评价数这类字段，平台有才返回。币种照平台原样返回，跨国比价要自己换汇率。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 亚马逊搜索结果（含广告位和排名），$0.00594 / 次
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# 沃尔玛商品搜索，$0.003 / 次
npx dataxapi call walmart.products.search 'query=wireless mouse'

# Temu 商品搜索，$0.003 / 次
npx dataxapi call temu.products.search 'query=wireless mouse'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/walmart/products/search" \
  --data-urlencode "query=wireless mouse" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`walmart.products.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "3a1029ee-4d72-4a77-99d1-bc17a48b4c07",
  "data": {
    "items": [
      {
        "id": "1434656856297470",
        "url": "https://www.dataxapi.com/examples/1434656856297470",
        "title": "Wireless mouse with carrying case",
        "price": "12.99",
        "original_price": null,
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/f3fd26f47fdd75cf.jpg"
        ],
        "rating": 4.6,
        "metrics": { "reviews": 2082 },
        "shop": { "name": "Summit Gear Shop" }
      },
      // … 另有 46 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 47
  },
  "warnings": [],
  "meta": {
    "capability": "walmart.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T00:34:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "shop.id": "capability",
      "metrics.sold": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](competitor-price-monitoring-api.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai/
