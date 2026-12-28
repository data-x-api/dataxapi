# 如何搜索 TikTok Shop 商品并获取评价

用 2 个接口：TikTok Shop 商品搜索 → TikTok Shop 商品评价。下面的示例一共 6 次调用，合计 $0.012；失败的调用不收费。

按搜索词拿到 TikTok Shop 美国站的商品，带价格、评分和已售件数；再取你挑中的商品排在最前的买家评价：正文、评分、买的规格、晒图。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺 | [`tiktok.shop.products.search`](../apis/tiktok/shop/products/search.md) | $0.002 / 次 |
| 按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图 | [`tiktok.shop.products.reviews.list`](../apis/tiktok/shop/products/reviews/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：TikTok Shop 商品搜索

按搜索词搜商品。每条有现价 `price`、原价 `original_price`、评分 `rating`、已售件数 `metrics.sold` 和店铺 `shop`，下一步用它的 `id`。（[TikTok Shop 商品搜索](../apis/tiktok/shop/products/search.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.shop.products.search(query="yoga mat")
print(result["data"]["items"])
```

### 第 2 步：TikTok Shop 商品评价

按商品 `id`（也就是商品链接的最后一段）取评价。每条有正文 `text`、评分 `rating`、规格 `variant`、晒图 `images` 和时间 `published_at`。（[TikTok Shop 商品评价](../apis/tiktok/shop/products/reviews/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.shop.products.reviews.list(id="1732488007561286228")
print(result["data"]["items"])
```

## 示例花多少钱

搜一次商品，再取其中 5 件商品的评价

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [TikTok Shop 商品搜索](../apis/tiktok/shop/products/search.md) | 1 | $0.002 | $0.002 |
| [TikTok Shop 商品评价](../apis/tiktok/shop/products/reviews/list.md) | 5 | $0.002 | $0.01 |
| 合计 | 6 |  | $0.012 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 两个接口读的都是美国站。
- 商品搜索只给第一页结果，这一页有多少就返回多少（最多 60 件），不能往下翻。想看别的商品就换个搜索词。
- 评价只给平台排在最前的 10 条，没有下一页。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok Shop 商品搜索，$0.002 / 次
npx dataxapi call tiktok.shop.products.search 'query=yoga mat'

# TikTok Shop 商品评价，$0.002 / 次
npx dataxapi call tiktok.shop.products.reviews.list 'id=1732488007561286228'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 在 TikTok Shop 搜“yoga mat”，挑出卖得最多的 5 件，总结买家评价里的优点和槽点。

## 接着看

- [不要卖家授权，怎么用 API 取 TikTok Shop 的商品数据？](../answers/tiktok-shop-product-data-api.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/tiktok-shop-product-reviews/
