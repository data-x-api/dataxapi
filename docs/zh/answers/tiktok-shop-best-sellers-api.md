# TikTok Shop 热销榜怎么用接口拿？官方接口和第三方有什么区别

有 TikTok Shop 店铺并授权的，可以用官方 2026 年 4 月上线的热销接口，给前 100 名，GMV 是区间。没有店铺，用 DataXAPI 按站点直接取热销商品，带销量、价格和店铺，每次 $0.002，支持马来西亚、泰国、菲律宾、新加坡、越南。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按站点取 TikTok Shop 热销商品：销量、价格、店铺和图片，支持马来西亚、泰国、菲律宾、新加坡、越南 | [`tiktok.shop.products.trending`](../apis/tiktok/shop/products/trending.md) | $0.002 / 次 |
| 按站点和类目编号列出 TikTok Shop 商品：销量、价格、店铺和图片 | [`tiktok.shop.categories.products.list`](../apis/tiktok/shop/categories/products/list.md) | $0.002 / 次 |
| 一次取某个站点的整棵 TikTok Shop 类目树：类目编号、名称和上级类目 | [`tiktok.shop.categories.list`](../apis/tiktok/shop/categories/list.md) | $0.002 / 次 |
| 用账号名查一个 TikTok 达人的橱窗：粉丝数、带货商品数和累计售出件数 | [`tiktok.shop.creators.get`](../apis/tiktok/shop/creators/get.md) | $0.0015 / 次 |
| 用账号名列出一个 TikTok 达人橱窗里的商品：标题、价格、图片和店铺编号 | [`tiktok.shop.creators.products.list`](../apis/tiktok/shop/creators/products/list.md) | $0.0025 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 官方热销接口给什么？

TikTok Shop 2026 年 4 月 14 日上线了四个热销接口，在此之前这些榜单只能在卖家后台网页上看。它按已授权卖家所在的市场返回商品、达人、视频、直播各自的前 100 名。

|  | 官方热销接口 | DataXAPI |
| --- | --- | --- |
| 谁能用 | 申请了热销权限的服务商和卖家 | 注册后就能调 |
| 看哪个市场 | 授权卖家所在的市场 | 马来西亚、泰国、菲律宾、新加坡、越南，自己选 |
| 销售数据 | GMV 区间，不给准确数 | 售出件数 |
| 时间 | 1 天、7 天、30 天 | 调用当时的榜单 |

## 一次真实查询：马来西亚站在卖什么

12 月 17 日取马来西亚站热销榜，20 个商品累计已售 153 万件，标价中位 12.55 令吉。卖得最多的不是电子产品，是大码内衣、书和手机卡：

| 商品 | 已售 | 标价 |
| --- | --- | --- |
| 大码无钢圈内衣，34 到 52 码 | 463,866 | RM9.10 |
| 书：《Surat Cinta Dari Tuhan》 | 217,279 | RM47.10 |
| TuneTalk 5G 手机卡 | 155,767 | RM6.00 |
| 女士舒适凉鞋（直播专享） | 95,801 | RM44.00 |
| 泰国大象裤 | 94,541 | RM6.77 |

## 只想看一个类目怎么办？

先用 `tiktok.shop.categories.list` 取这个站点的类目树，马来西亚站一次返回 240 个类目；挑好类目编号，再用 `tiktok.shop.categories.products.list` 取这个类目的商品。盯 30 个类目，每天一次，一个月合计 $1.8。

已经知道是哪位达人在卖，用账号名查 `tiktok.shop.creators.products.list` 看他的橱窗，查 `tiktok.shop.creators.get` 看他累计卖出多少件。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok Shop 热销榜，$0.002 / 次
npx dataxapi call tiktok.shop.products.trending 'region=MY'

# TikTok Shop 类目商品，$0.002 / 次
npx dataxapi call tiktok.shop.categories.products.list 'region=MY' 'category_id=601450'

# TikTok Shop 类目列表，$0.002 / 次
npx dataxapi call tiktok.shop.categories.list 'region=MY'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/shop/products/trending" \
  --data-urlencode "region=MY" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`tiktok.shop.products.trending` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "9ae3f0fb-d327-4181-840b-e048b1216a79",
  "data": {
    "items": [
      {
        "id": "1758932331206991303",
        "url": "https://shop.tiktok.com/view/product/1758932331206991303",
        "title": "Insulated water bottle, 750 ml",
        "price": "20.94",
        "currency": "USD",
        "images": [
          "https://p16-sign-va.tiktokcdn.com/tos-maliva-p-0068/9c13c03f64f96e3718b7~c5_720x720.jpeg",
          "https://p16-sign-va.tiktokcdn.com/tos-maliva-p-0068/8797c9505e6419e91e61~c5_720x720.jpeg"
        ],
        "metrics": { "sold": 12263 },
        "shop": {
          "id": "1752341384498018757",
          "name": "Lumen Outdoor Store"
        }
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
    "capability": "tiktok.shop.products.trending",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "metrics.reviews": "capability"
    },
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

- [TikTok Shop 合作伙伴中心：热销接口上线公告](https://partner.tiktokshop.com/docv2/page/3dk9557y)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-shop-best-sellers-api/
