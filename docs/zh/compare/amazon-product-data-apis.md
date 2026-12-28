# 亚马逊商品数据 API 多少钱：5 家按每月 1 万次对比

每月查 1 万次商品，各家实付最低 $15、最高 $99，差别主要在月费和用不用得完。DataXAPI 没有月费，用多少付多少：1 万次跟卖报价 $20.00，1 万次商品详情 $30.00；只查 500 次，就只付 $1.5。DataXAPI 这里用到的接口一次 $0.0003 起，失败不收费；别家的情况核对于 2026-12-22，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片 | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 / 次 |
| 用 ASIN 列出这个商品的各个卖家：卖家名、报价、币种和新旧成色，购物车卖家排在最前 | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 / 次 |
| 用 ASIN 取亚马逊商品页上的买家评价：正文、星级和发表时间 | [`amazon.products.reviews.list`](../apis/amazon/products/reviews/list.md) | $0.003 / 次 |
| 按关键词搜亚马逊美国站，一次返回一页最多 60 个商品的 ASIN、标题、主图和链接，加 view=full 带页面标价 | [`amazon.products.search`](../apis/amazon/products/search.md) | $0.0003 / 次 |
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 按类目取亚马逊美国站 Best Sellers 热销榜：商品、价格、评价数和图片，可翻页 | [`amazon.products.trending`](../apis/amazon/products/trending.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每月查 1 万次，实付多少？

价格读于 2026 年 12 月 22 日各家价格页。左边是每月 1 万次的实付，右边是只用 500 次时的实付：用量小的时候，月费才是大头。

| 服务 | 1 万次实付 | 500 次实付 | 怎么计费 |
| --- | --- | --- | --- |
| **DataXAPI** | 报价 $20.00，详情 $30.00 | 报价 $1.00，详情 $1.5 | 按次，没有月费 |
| Oxylabs | $15 | $15 | $15/月起，亚马逊页面 $0.5/千条 |
| OpenWeb Ninja | $25 | $2.5 | $25/月含 1 万次，或每次 $0.005 |
| Rainforest API | $83（按年付） | $23（按年付） | 按积分，$83/月含 1 万积分，$23/月含 500 积分 |
| Canopy API | $99 | $4 | 每月前 100 次免费，之后每次 $0.01；$99/月含 2 万次 |

## 一次调用里有什么，也要算进去

单价之外，看一次能带回多少。搜索一页最多 60 个商品，每次 $0.0003；带名次和广告标记的搜索一次最多 250 个，每次 $0.00594；类目热销榜一页 20 个，每次 $0.003。能用一次搜索解决的，就不必逐个查详情。

## 同一个商品，价格、报价、评价各查一次能看到什么？

2026 年 12 月 22 日，用罗技 M185 鼠标的 ASIN `B004YAVF8I` 三个接口各查一次。100 个商品各取一次价格和一页评价，合计 $0.6。

| 要什么 | 接口 | 这次查到的 | 每次 |
| --- | --- | --- | --- |
| 现价 | `amazon.products.get` | $12.99，带标题、描述和图片 | $0.003 |
| 谁在卖、卖多少 | `amazon.products.offers.list` | 11 条报价：全新 $12.99（亚马逊自营）到 $18.99，二手最低 $8.05 | $0.002 |
| 评价正文 | `amazon.products.reviews.list` | 10 条全文，带星级和日期：8 条五星、2 条四星，最近一条是 12 月 2 日 | $0.003 |
| 评价总数和搜索排名 | `amazon.enhanced.products.search` | 搜 logitech m185 wireless mouse：第 5 位，不是广告，4.64 万条评价 | $0.00594 |

## 亚马逊官方接口给谁用？

Creators API（接替停用的 PA-API 5）给联盟推广者用，官方列的前提是加入联盟，经它访问商品接口的，近 30 天要有至少 10 笔合格成交，提供的四种操作里没有评价正文。SP-API 要有卖家账号授权，主要管自己的店。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 亚马逊商品详情，$0.003 / 次
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# 亚马逊跟卖报价，$0.002 / 次
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'

# 亚马逊商品评价，$0.003 / 次
npx dataxapi call amazon.products.reviews.list 'id=B004YAVF8I'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/amazon/products/offers/list" \
  --data-urlencode "id=B004YAVF8I" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`amazon.products.offers.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "52e8f6ac-0493-4b2d-af2e-15c756fc2206",
  "data": {
    "items": [
      {
        "product_id": "1161070817334561",
        "id": null,
        "name": "Maya Chen",
        "price": "12.99",
        "currency": "USD",
        "condition": "New"
      },
      // … 另有 10 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 11
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.products.offers.list",
    "result_status": "complete",
    "fetched_at": "2026-12-22T09:55:41.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- 亚马逊：Creators API
- Oxylabs 价格页
- OpenWeb Ninja 亚马逊数据 API
- Rainforest API 价格页
- Canopy API

## 接着看

- [竞品价格监控用什么接口？按次付费，一个月多少钱](../answers/competitor-price-monitoring-api.md)
- [1688 以图搜货怎么用 API 做？一张图找到同款货源](../answers/1688-image-search-api.md)
- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](../answers/compare-prices-across-marketplaces-with-ai.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- 教程：[批量导出亚马逊评论：能取多少条，怎么取](../guides/export-amazon-reviews.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/amazon-product-data-apis/
