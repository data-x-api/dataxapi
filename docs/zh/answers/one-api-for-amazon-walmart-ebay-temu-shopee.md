# 有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？

有。DataXAPI 用一个 Key 查亚马逊、沃尔玛、eBay、Etsy、Temu、Shopee 和速卖通，搜索都返回标题、商品链接和图片，价格的读法也基本一致。同一个词在七家各搜一次，合计 $0.03124。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 按关键词搜沃尔玛美国站商品，返回标题、现价和原价、评分和评价数、卖家、图片和商品号，一次约 40 个 | [`walmart.products.search`](../apis/walmart/products/search.md) | $0.003 / 次 |
| 按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接等 | [`ebay.products.search`](../apis/ebay/products/search.md) | $0.0003 / 次 |
| 按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号 | [`etsy.products.search`](../apis/etsy/products/search.md) | $0.002 / 次 |
| 按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号 | [`temu.products.search`](../apis/temu/products/search.md) | $0.003 / 次 |
| 按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片 | [`shopee.products.search`](../apis/shopee/products/search.md) | $0.015 / 次 |
| 按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号 | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | $0.002 / 次 |
| 按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接等 | [`ebay.sold.list`](../apis/ebay/sold/list.md) | $0.006 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 七个平台各能查什么？

都是传关键词就能搜，不用各家的开发者账号。币种照平台原样返回，跨站比较前先换汇率。

| 平台 | 搜索接口 | 站点和币种 | 一次最多 | 每次 |
| --- | --- | --- | --- | --- |
| 亚马逊 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | 美国，美元 | 250 个，带名次和广告标记 | $0.00594 |
| 沃尔玛 | [`walmart.products.search`](../apis/walmart/products/search.md) | 美国，美元 | 约 40 个，带评分、评价数和卖家 | $0.003 |
| eBay | [`ebay.products.search`](../apis/ebay/products/search.md) | 美国，美元 | 60 个在售，加 `view=full` 带成色 | $0.0003 |
| Etsy | [`etsy.products.search`](../apis/etsy/products/search.md) | 美元 | 12 个，带店铺 | $0.002 |
| Temu | [`temu.products.search`](../apis/temu/products/search.md) | 美国，美元 | 40 个，带评价数 | $0.003 |
| Shopee | [`shopee.products.search`](../apis/shopee/products/search.md) | 新加坡，新元 | 20 个，带店铺编号 | $0.015 |
| 速卖通 | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | 美元 | 60 个 | $0.002 |

## 实测：同一款罗技 M185，七家各卖多少？

2026 年 12 月 22 日，用 `logitech m185 wireless mouse` 在七家各搜一次（Shopee 用 `logitech m185`）。只留标题写明 M185、单只、全新、有标价的，去掉多只装、保护套、翻新和二手；eBay 看 `ext.condition` 里的成色，其他几家看标题里有没有写翻新、二手：

| 平台 | 返回 | 标题有 M185 | 单只全新 | 最低 | 中位 |
| --- | --- | --- | --- | --- | --- |
| Temu | 20 | 12 | 7 | $5.72 | $11.37 |
| eBay 在售 | 60 | 45 | 17 | $8.92 | $13.88 |
| 亚马逊 | 158 | 30 | 10 | $12.99 | $14.93 |
| 沃尔玛 | 20 | 10 | 9 | $12.99 | $16.99 |
| Shopee 新加坡 | 20 | 16 | 14 | S$17.65 | S$23.00 |
| 速卖通 | 60 | 5 | 0，都是配件和保护套 | — | — |
| Etsy | 11 | 1 | 0，是定制款 | — | — |

## 为什么不能直接取搜索结果里的最低价？

因为搜索会把相关的都给你。eBay 标题里有 M185 的最低价是 $3.97，那只没有接收器；亚马逊最低的 $9.99 是一个保护套。先按型号留，再按“单只、全新”留，剩下的价格才能比。这一步交给 AI 很合适，把规则写进提示词就行。

找到要盯的商品后，亚马逊、Temu、速卖通和 Etsy 还能按商品号查详情；eBay 能另查已成交的价格，每次 $0.006。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 亚马逊搜索结果（含广告位和排名），$0.00594 / 次
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# 沃尔玛商品搜索，$0.003 / 次
npx dataxapi call walmart.products.search 'query=wireless mouse'

# eBay 在售商品搜索，$0.0003 / 次
npx dataxapi call ebay.products.search 'query=water bottle'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/temu/products/search" \
  --data-urlencode "query=wireless mouse" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`temu.products.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "5020b3a5-4984-4ba8-a6b7-61e582442413",
  "data": {
    "items": [
      {
        "id": "1346246349172671",
        "url": "https://www.dataxapi.com/examples/1346246349172671",
        "title": "Wireless mouse, everyday edition",
        "price": "6.41",
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/a400f9e92b7b0724.jpg"
        ],
        "metrics": { "reviews": 125 }
      },
      // … 另有 9 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "temu.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:35:48.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "metrics.sold": "capability",
      "shop": "capability"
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

- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](compare-prices-across-marketplaces-with-ai.md)
- [eBay 有查已成交价格的 API 吗？2026 年还能用的办法](ebay-sold-listings-api.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](competitor-price-monitoring-api.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/
