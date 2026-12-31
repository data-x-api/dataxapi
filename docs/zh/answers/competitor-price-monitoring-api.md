# 竞品价格监控用什么接口？按次付费，一个月多少钱

用 DataXAPI 的商品接口按编号定时查，把每次的价格存下来比较，亚马逊、京东、Temu、速卖通、1688 都能查。没有月费，查几次付几次：盯 100 个亚马逊商品、每天一次，一个月 $9.00；改盯卖家报价（每次最多 50 条），同样次数 $6.00。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片 | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 / 次 |
| 用 ASIN 列出这个商品的各个卖家：卖家名、报价、币种和新旧成色，购物车卖家排在最前 | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 / 次 |
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 用京东商品号查标题、现价、全部图片和店铺编号 | [`jd.products.get`](../apis/jd/products/get.md) | $0.005 / 次 |
| 用 Temu 商品号查标题、价格、评价数、图片和所属店铺 | [`temu.products.get`](../apis/temu/products/get.md) | $0.005 / 次 |
| 用速卖通（AliExpress）商品号查标题、描述、价格、评价数、图片和店铺 | [`aliexpress.products.get`](../apis/aliexpress/products/get.md) | $0.003 / 次 |
| 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存等 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 / 次 |
| 填一个 Shopify 独立站的域名，一次最多取 250 个在售商品的标题、价格和图片 | [`shopify.sellers.products.list`](../apis/shopify/sellers/products/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个平台盯 100 个商品，一个月多少钱？

都按每个商品每天查一次、一个月 30 天算，一共 3,000 次。

| 平台 | 接口 | 每次能看到 | 一个月 |
| --- | --- | --- | --- |
| 亚马逊 | [`amazon.products.get`](../apis/amazon/products/get.md) | 现价、标题、图片 | $9.00 |
| 亚马逊跟卖 | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | 最多 50 条卖家报价和成色 | $6.00 |
| 京东 | [`jd.products.get`](../apis/jd/products/get.md) | 现价、店铺 | $15.00 |
| Temu | [`temu.products.get`](../apis/temu/products/get.md) | 价格、评价数、店铺 | $15.00 |
| 速卖通 | [`aliexpress.products.get`](../apis/aliexpress/products/get.md) | 价格、评价数、店铺 | $9.00 |
| 1688 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | 批发价、已售件数；加 `view=full` 有各规格单价 | $15.00 |
| Shopify 独立站 | [`shopify.sellers.products.list`](../apis/shopify/sellers/products/list.md) | 一次最多 250 个商品的价格 | $0.06（每天一次，250 件以内的店一次取完） |

## 怎么把费用降下来？

三个办法。一，能用一次搜索看到的，不逐个查：盯一个词下的整页商品，亚马逊搜索一次最多 250 个，每次 $0.00594，还带名次和广告标记。二，分档：主力竞品每天查，其余每周查一次。三，查得少一点：价格一周没动过的，改成隔天查。提醒另设门槛，涨跌超过 3% 才发，免得天天看一样的数。

## 每次要存哪几样？

商品编号、查询时间、价格、币种，这四样够画出价格线；返回里有卖家的，把卖家也存上。价格和币种要一起存，不同站点直接比数字会错。大促前后记一笔活动名，之后看曲线才知道降价是活动还是真降。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 亚马逊商品详情，$0.003 / 次
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# 亚马逊跟卖报价，$0.002 / 次
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'

# 亚马逊搜索结果（含广告位和排名），$0.00594 / 次
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/amazon/products/get" \
  --data-urlencode "id=B004YAVF8I" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`amazon.products.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "d813e7d9-1b47-416b-bd74-faef4bad6c76",
  "data": {
    "item": {
      "id": "1971674090369824",
      "url": "https://www.dataxapi.com/examples/1971674090369824",
      "title": "Merino wool hiking socks, 3 pairs",
      "description": "Cushioned sole, reinforced heel. Machine washable.",
      "price": "12.99",
      "currency": "USD",
      "images": [
        "https://images.dataxapi.com/examples/e490f381a633d554.jpg",
        "https://images.dataxapi.com/examples/6d6b094a4079bb0c.jpg",
        // … 另有 8 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-22T09:55:43.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
      "metrics": "capability"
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

- [1688 以图搜货怎么用 API 做？一张图找到同款货源](1688-image-search-api.md)
- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](taobao-jd-1688-xianyu-product-data-api.md)
- [怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](1688-factory-profile-catalog-match.md)
- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](compare-prices-across-marketplaces-with-ai.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- 教程：[批量导出亚马逊评论：能取多少条，怎么取](../guides/export-amazon-reviews.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/competitor-price-monitoring-api/
