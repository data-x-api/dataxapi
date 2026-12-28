# eBay 有查已成交价格的 API 吗？2026 年还能用的办法

eBay 官方没有对外开放的，但用 DataXAPI 能按关键词查全站成交，一次最多 60 条，带成交价和成交时间，每次 $0.006。官方的 Marketplace Insights 目前不对新用户开放，老的 Finding API 已在 2025 年 2 月下线，Browse API 只查在售。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接等 | [`ebay.sold.list`](../apis/ebay/sold/list.md) | $0.006 / 次 |
| 按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接等 | [`ebay.products.search`](../apis/ebay/products/search.md) | $0.0003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## eBay 的三个接口，哪个有成交价？

名字很像，能用的情况差得很远。下面按 eBay 自己的开发者文档核对，日期是 2026 年 12 月 22 日。

| 接口 | 查什么 | 现在能不能用 |
| --- | --- | --- |
| Finding API（findCompletedItems） | 以前能查已结束的商品 | 2025 年 2 月 4 日下线，由 Browse API 接替 |
| Browse API | 在售商品 | 沙盒随便试，正式环境要申请成为合作伙伴 |
| Marketplace Insights API | 成交记录 | 受限，目前不对新用户开放 |

## 用成交价定价，为什么不能直接取平均？

因为同一个词会搜出不同的东西。我们 12 月 17 日查了 `canon eos m50`，一次拿到 60 条，都是 12 日到 17 日之间卖出的。全部的中位价是 $352.5，但标题写机身的 12 台中位是 $289，带 15-45mm 镜头的 28 台是 $375，还有一台标着 Broken 的卖了 $95。按标题分开再取中位数，才是能用来定价的数。

| 标题里写着 | 成交数 | 中位价 | 最低到最高 |
| --- | --- | --- | --- |
| 只有机身 | 12 | $289 | $207 到 $355 |
| 带 15-45mm 镜头 | 28 | $375 | $120 到 $545 |
| 全部 | 60 | $352.5 | $50 到 $650 |

## 怎么查，返回什么？

传一个关键词就行，越完整越准：写 `canon eos m50 body only` 比写 `m50` 干净。每条有标题、成交价、币种、图片、商品链接，请求里加上 `view=full`，还有成交时间 `ext.sold_at`、成色 `ext.condition`，以及是不是议价成交 `ext.best_offer_accepted`。

议价成交的要分开看：买家还过价，页面上的价格可能高于实付。上面 60 条里有 13 条是议价成交，中位 $365；去掉它们，其余 47 条的中位是 $348.82。定价时先看不议价的那批，再拿议价的当上限。

先查一个型号看看：[eBay 成交价查询](https://dataxapi.com/zh/tools/ebay-sold-prices/?ref=gh-answers)，每天免费 3 个词，自动算中位价，能按成色分开看。

## 想看几个月的走势怎么办？

一次最多带回最近的 60 条，所以每天查一次，按商品号去重存下来，一个月就能看出价格走势。一个型号一个月 30 次，合计 $0.18；100 个型号 $18.00。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# eBay 已售商品记录，$0.006 / 次
npx dataxapi call ebay.sold.list 'query=canon eos m50' 'view=full'

# eBay 在售商品搜索，$0.0003 / 次
npx dataxapi call ebay.products.search 'query=water bottle'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/ebay/sold/list" \
  --data-urlencode "query=canon eos m50" \
  --data-urlencode "view=full" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`ebay.sold.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "0dadf5cc-ce21-4931-94a8-fdb5ab0e3e5a",
  "data": {
    "items": [
      {
        "id": "1292777582385595",
        "url": "https://www.dataxapi.com/examples/1292777582385595",
        "title": "Canon eos m50 with carrying case",
        "price": "269.65",
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/9dee2a4b0ed8167f.jpg"
        ],
        "ext": {
          "sold_at": "2026-12-17T21:22:00.000Z",
          "best_offer_accepted": false,
          "condition": "Used - Good"
        }
      },
      // … 另有 59 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 60
  },
  "warnings": [],
  "meta": {
    "capability": "ebay.sold.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:12.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.006",
      "currency": "USD",
      "balance_after": "9.994"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [eBay：接口下线状态](https://developer.ebay.com/develop/api-deprecation-status)
- [eBay：Buy API 使用要求](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html)
- [eBay：Buy API 字段筛选](https://developer.ebay.com/api-docs/buy/static/ref-buy-browse-filters.html)

## 接着看

- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/ebay-sold-listings-api/
