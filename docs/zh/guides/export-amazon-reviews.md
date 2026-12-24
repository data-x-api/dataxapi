# 批量导出亚马逊评论：能取多少条，怎么取

能取商品页上展示的那一批，每件商品最多约 10 条，不用登录，每件 $0.003：实测 3 件商品 30 条花了 $0.009。再往后的评论，亚马逊要登录买家账号才给看，接口也取不到。所以它适合一次看几十上百个竞品各自的代表性评论，不适合把一件商品的几千条评论搬下来。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-amazon-reviews)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 一批 ASIN，一条命令

```bash
python3 export.py reviews amazon B004YAVF8I B07S395RWD B0BSHF7WHW --out amazon --yes
```

```text
亚马逊商品评价 3 次 × $0.003
大约 $0.009，最多 $0.009；预算 $1，到了就停。实际扣多少，跑完列出来。
B0BSHF7WHW 第 1 页：10 条
B004YAVF8I 第 1 页：10 条
B07S395RWD 第 1 页：10 条
amazon-评价.csv：30 条
这次扣费 $0.009
```

| ASIN | 评分 | 评价 | 日期 |
|---|---:|---|---|
| B0BSHF7WHW | 5 | I upgraded from the $3,499 i9 Intel MacBook Pro from 2019, a… | 2023-07-22 |
| B0BSHF7WHW | 5 | Definitivamente mi mejor compra del 2024. Estoy encantada co… | 2025-08-19 |

ASIN 多，存成 `asin.txt`，一行一个，写 `@asin.txt`。

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 为什么只有 10 条

亚马逊把“查看全部评价”那几页放在登录后面：2026-12-25 不登录打开 `amazon.com/product-reviews/B004YAVF8I`，直接跳到登录页。商品页上展示的，是亚马逊自己挑的代表性评论，所以好评偏多：上面 30 条里 23 条是 5 星，1 条是 3 星，没有更低的。要找差评，这一批不够。

| 要做的事 | 用什么 |
|---|---|
| 扫一批竞品，看买家反复提什么 | 本篇的命令，100 件 $0.30 |
| 自己店里商品的全部评价 | 亚马逊卖家后台 |
| 一件商品的大量差评 | 看同款在别的平台的评价：[抖音商城](douyin-product-sales-and-reviews.md)能只取差评、能翻页 |
| 价格、排名、跟卖 | [`amazon.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon/products/get.md)、[`amazon.products.offers.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon/products/offers/list.md) |

## 先搜出 ASIN

```bash
npx dataxapi call amazon.products.search 'query=camping table' --out 搜索.json
```

一页 $0.0003，每件的 `id` 就是 ASIN。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`amazon.products.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon/products/reviews/list.md) | 商品页上的评价，最多约 10 条 | $0.003 |
| [`amazon.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon/products/search.md) | 按关键词搜商品 | $0.0003 |
| [`amazon.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon/products/get.md) | 一件商品的价格、评分、评价总数和排名 | $0.003 |

## 要知道的

- 只有美国站。
- 返回评分、正文和日期，不带评论者名字、图片和款式。
- 刚删掉或下架的 ASIN 会返回空列表。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [盯亚马逊竞品的价格和排名](https://dataxapi.com/zh/guides/track-amazon-competitor-prices/?ref=gh-guide-amazon-reviews) · [亚马逊全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/amazon.md)

DataXAPI 团队
