# 不要卖家授权，怎么用 API 取 TikTok Shop 的商品数据？

4 个接口，不用卖家授权：TikTok Shop 的官方开放接口是给卖家和服务商管理自己店铺用的，要店铺授权；要看任意商品，DataXAPI 按搜索词、商品编号、店铺编号取美国站的商品、价格、评分、销量和评价，每次 $0.002。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺 | [`tiktok.shop.products.search`](../apis/tiktok/shop/products/search.md) | $0.002 / 次 |
| 按商品编号取 TikTok Shop 美国站的一件商品：标题、文字说明、图片、评分、评价数、已售件数，店铺和它的评分等 | [`tiktok.shop.products.get`](../apis/tiktok/shop/products/get.md) | $0.002 / 次 |
| 按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图 | [`tiktok.shop.products.reviews.list`](../apis/tiktok/shop/products/reviews/list.md) | $0.002 / 次 |
| 按店铺编号取一页这家 TikTok Shop 美国站店铺在售的商品：标题、现价和原价、评分、评价数、已售件数 | [`tiktok.shop.sellers.products.list`](../apis/tiktok/shop/sellers/products/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 哪个接口取什么？

商品详情页上的价格比列表和搜索里的价格高约一个运费，列表价用搜索取。目前只有美国站。

| 接口 | 传什么 | 返回什么 |
| --- | --- | --- |
| `tiktok.shop.products.search` | 搜索词 | 商品标题、现价和原价、评分、已售件数、店铺 |
| `tiktok.shop.products.get` | 商品编号（链接最后一段） | 说明、图片、评分、评价数、已售件数，页面价和运费，店铺评分、粉丝数、在售商品数 |
| `tiktok.shop.products.reviews.list` | 商品编号 | 排在最前的 10 条评价：正文、评分、时间、规格、晒图 |
| `tiktok.shop.sellers.products.list` | 店铺编号 | 这家店在售的商品，一页 20 个 |

## 做选品一次要多少调用？

搜 5 个词各一页约 240 个商品，是 5 次调用；挑 30 个看详情和评价，再加 60 次。每次 $0.002，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在 TikTok Shop 美国站搜 yoga mat，按已售件数取前 20 个商品，每个取详情和前 10 条评价，总结差评集中在哪”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok Shop 商品搜索，$0.002 / 次
npx dataxapi call tiktok.shop.products.search 'query=yoga mat'

# TikTok Shop 商品详情，$0.002 / 次
npx dataxapi call tiktok.shop.products.get 'id=1732488007561286228'

# TikTok Shop 商品评价，$0.002 / 次
npx dataxapi call tiktok.shop.products.reviews.list 'id=1732488007561286228'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-shop-product-data-api/
