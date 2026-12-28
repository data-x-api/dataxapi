# 电商商品数据 API 怎么选：9 家的平台和价格对比

先看要查几个平台。亚马逊和沃尔玛，这 9 家都有现成的关键词搜索；再要 Etsy、速卖通、Temu 和 Shopee，9 家里只有 DataXAPI 七个平台都有，用一个 Key，标题、价格、币种和链接的字段都一样。亚马逊、沃尔玛、eBay 各搜 1,000 次，DataXAPI 合计 $9.24，没有月费。DataXAPI 这里用到的接口一次 $0.0003 起，失败不收费；别家的情况核对于 2026-12-24，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 按关键词搜沃尔玛美国站商品，返回标题、现价和原价、评分和评价数、卖家、图片和商品号，一次约 40 个 | [`walmart.products.search`](../apis/walmart/products/search.md) | $0.003 / 次 |
| 按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接等 | [`ebay.products.search`](../apis/ebay/products/search.md) | $0.0003 / 次 |
| 按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号 | [`etsy.products.search`](../apis/etsy/products/search.md) | $0.002 / 次 |
| 按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号 | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | $0.002 / 次 |
| 按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号 | [`temu.products.search`](../apis/temu/products/search.md) | $0.003 / 次 |
| 按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片 | [`shopee.products.search`](../apis/shopee/products/search.md) | $0.015 / 次 |
| 按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接等 | [`ebay.sold.list`](../apis/ebay/sold/list.md) | $0.006 / 次 |
| 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片 | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 / 次 |
| 按类目取亚马逊美国站 Best Sellers 热销榜：商品、价格、评价数和图片，可翻页 | [`amazon.products.trending`](../apis/amazon/products/trending.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 9 家各能搜哪些平台，每月搜 3,000 次要付多少？

平台只看七个：亚马逊、沃尔玛、eBay、Etsy、速卖通、Temu、Shopee。文档或产品页写明能按关键词搜、直接返回商品字段的，才算有。3,000 次按亚马逊、沃尔玛、eBay 美国站各 1,000 次、每次取第一页算，选装得下的最便宜一档。2026 年 12 月 24 日读自各家官网，按平台数从多到少排。

| 服务 | 能按关键词搜的平台 | 每月 3,000 次 | 怎么计费 |
| --- | --- | --- | --- |
| **DataXAPI** | 七个都有：Shopee 为新加坡站，亚马逊、沃尔玛、eBay、Temu 为美国站 | $9.24 | 按次，没有月费；注册送 $0.1，最低充 $10 |
| Oxylabs | 亚马逊、沃尔玛、eBay、Etsy、速卖通 | $15 | $15/月档：亚马逊 $0.5/千条，其他平台 $1.00/千条起；档位越高越便宜 |
| OpenWeb Ninja | 亚马逊、沃尔玛、eBay、速卖通 | $25 | $25/月含 1 万次，每月前 100 次免费 |
| Bright Data | 亚马逊、沃尔玛、eBay、Etsy | 约 $83（按每次 20 个商品算，已减免费的） | 按返回的商品数，$1.5/千个，每月 5,000 个免费；Temu、Shopee 要先用它的 AI 工具生成采集器 |
| SerpApi | 亚马逊、沃尔玛、eBay | $75 | $75/月含 5,000 次，$25/月含 1,000 次；每月 250 次免费 |
| ScraperAPI | 亚马逊、沃尔玛、eBay | $49 | $49/月含 10 万积分，这三个平台每次 5 积分；7 天试用送 5,000 积分 |
| Rainforest、BlueCart、Countdown | 亚马逊、沃尔玛、eBay，一个平台订一份 | $149（按年付） | 每份 $18 到 $23/月含 500 次，超出每次 $0.06 |
| Decodo | 亚马逊、沃尔玛；Shopee 有单独的批量接口 | $0，在免费档内；eBay 要自己解析网页 | 搜索模板每千次 $1.00 到 $1.5，免费档约够 3,300 到 5,000 次；付费 $19/月起 |
| Unwrangle | 亚马逊、沃尔玛 | $99，没有 eBay | $99/月含 10 万积分，亚马逊美国站每次 1 积分，沃尔玛 2.5 |

## 同样是一次搜索，为什么账单差这么多？

差在按什么计数。**按次**的，一次搜索返回 20 个还是 60 个商品，价钱一样。**按商品数**的，一次返回 60 个就算 60 条，搜得越宽越贵。**包月**的，这个月少用也付整月。所以别只比每千次的单价，拿自己一个月要搜几次、每次要看几个商品去算。

Oxylabs、Bright Data、ScraperAPI 和 Decodo 本身是网页抓取服务，现成支持的不止这七个平台，比如 Oxylabs 还有 Target、Best Buy 和 Lazada。它们清单以外的网站也能抓，那时多半拿到的是网页，商品字段要自己解析。第三方程序市场没有列进来：那里每个平台的程序由不同的人写，价格和字段各不相同，要一个个挑。

## 按你要做的事，该看哪一项？

先定要做的事，再看一家有没有这一项。右边是用 DataXAPI 做一遍的费用。

| 要做的事 | 必须有的 | DataXAPI 接口 | 费用 |
| --- | --- | --- | --- |
| 同一款商品跨平台比价 | 每个平台都能搜，标题、价格、币种字段一致 | 七个平台各自的商品搜索 | 七个平台各搜一次 $0.03124 |
| 每天盯 100 个亚马逊竞品 | 能按商品号直接查现价 | `amazon.products.get` | 一个月 $9.00 |
| 看二手货实际卖了多少钱 | 已售出的成交价，不是挂牌价 | `ebay.sold.list` | 每次 $0.006，最多 60 条 |
| 选品，看一个类目里什么卖得好 | 带名次的热销榜 | `amazon.products.trending` | 每次 $0.003，一页 20 个 |

## 平台自己的官方接口能不能代替？

拿来比价，门槛都不低。亚马逊 Creators API 的商品接口要求联盟账号近 30 天有至少 10 笔合格成交。Etsy 的 Seller App 只能用在自己注册的店。eBay 的 Buy API 正式使用要经它审批、签合同。三家得分开申请，分开写代码。

## 想让 AI 自动跨平台比价，怎么接？

把 DataXAPI 的 MCP 地址 `https://api.dataxapi.com/mcp` 加到 Claude、ChatGPT 或 Cursor，告诉它型号、要查的平台和花费上限，它会自己选接口、各搜一次、排成一张表。[让 AI 跨平台比价](../answers/compare-prices-across-marketplaces-with-ai.md)里有能直接粘贴的提示词。

一款罗技 M185 鼠标，我们在七个平台都搜过，其中五个有同款，最低价和中位价见[一个 API 查七个平台](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)。要查国内货源，看[淘宝、京东、1688、闲鱼商品数据](../answers/taobao-jd-1688-xianyu-product-data-api.md)。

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-24。

- Oxylabs 价格页
- Oxylabs：电商接口清单
- OpenWeb Ninja：电商数据 API
- Bright Data 价格页
- SerpApi 价格页
- ScraperAPI 价格页
- ScraperAPI：积分怎么算
- Rainforest API 价格页
- BlueCart API 价格页
- Countdown API 价格页
- Decodo：计费
- Decodo：模板清单
- Decodo：Shopee 数据接口
- Unwrangle 价格和平台清单
- [亚马逊：Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction)
- [eBay：Buy API 使用要求](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html)
- [Etsy：Open API v3 文档](https://developers.etsy.com/documentation/)

## 接着看

- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](../answers/compare-prices-across-marketplaces-with-ai.md)
- [eBay 有查已成交价格的 API 吗？2026 年还能用的办法](../answers/ebay-sold-listings-api.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](../answers/competitor-price-monitoring-api.md)
- [1688 以图搜货怎么用 API 做？一张图找到同款货源](../answers/1688-image-search-api.md)
- 教程：[批量导出亚马逊评论：能取多少条，怎么取](../guides/export-amazon-reviews.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/ecommerce-product-data-apis/
