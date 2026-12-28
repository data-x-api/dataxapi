# 怎么监控亚马逊竞品：价格、跟卖和搜索排名一起看

用 DataXAPI 每天查一遍竞品的现价、最低跟卖价和关键词排名，一张表看清谁在降价、谁在加广告。用 3 个接口：亚马逊搜索结果（含广告位和排名） → 亚马逊商品详情 → 亚马逊跟卖报价。下面的示例一共 41 次调用，合计 $0.10594；失败的调用不收费。

最后得到一张表：每个竞品今天的价格、最低跟卖价、在核心关键词下排第几、是不是广告位。每天跑一次，就能看出是谁在降价、谁在加广告。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品 | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 / 次 |
| 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片 | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 / 次 |
| 用 ASIN 列出这个商品的各个卖家：卖家名、报价、币种和新旧成色，购物车卖家排在最前 | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：亚马逊搜索结果（含广告位和排名）

先搜你的核心关键词，一次最多 250 个商品。`position` 是名次，`sponsored` 是不是广告，`product_id` 就是 ASIN。同一个商品可能既有广告位又有自然位，按 `product_id` 去重，两个名次都留。挑出要盯的，存下 ASIN。（[亚马逊搜索结果（含广告位和排名）](../apis/amazon/enhanced/products/search.md)，$0.00594 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.enhanced.products.search(query="coffee grinder")
print(result["data"]["items"])
```

### 第 2 步：亚马逊商品详情

用 ASIN 查现价。`price` 和 `currency` 一起存，再记下查询时间。（[亚马逊商品详情](../apis/amazon/products/get.md)，$0.003 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.products.get(id="B004YAVF8I")
print(result["data"]["item"])
```

### 第 3 步：亚马逊跟卖报价

还是用这个 ASIN，看最多 50 条卖家报价。取 `condition` 为 New 的最低价，和上一步的现价比，差多少一眼看清。（[亚马逊跟卖报价](../apis/amazon/products/offers/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.products.offers.list(id="B004YAVF8I")
print(result["data"]["items"])
```

## 示例花多少钱

搜一次关键词，再查 20 个竞品的现价和跟卖报价，也就是一天的量

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [亚马逊搜索结果（含广告位和排名）](../apis/amazon/enhanced/products/search.md) | 1 | $0.00594 | $0.00594 |
| [亚马逊商品详情](../apis/amazon/products/get.md) | 20 | $0.003 | $0.06 |
| [亚马逊跟卖报价](../apis/amazon/products/offers/list.md) | 20 | $0.002 | $0.04 |
| 合计 | 41 |  | $0.10594 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 我们 12 月 22 日照这三步跑过罗技 M185（ASIN `B004YAVF8I`）：搜 logitech m185 wireless mouse 排第 5、不是广告、4.64 万条评价，现价 $12.99；11 条报价里全新最低 $12.99、最高 $18.99，二手最低 $8.05。
- 名次和报价每次都在变，至少连看一周再下结论。
- 新品没有跟卖时，报价接口可能只有一个卖家，这时用商品详情的价格就够了。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 亚马逊搜索结果（含广告位和排名），$0.00594 / 次
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# 亚马逊商品详情，$0.003 / 次
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# 亚马逊跟卖报价，$0.002 / 次
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 在亚马逊美国站搜“summer running shoes”，列出前 20 名的名次、是不是广告、价格和评价数，再查每个商品的最低全新报价，做成一张表，标出跟卖价低于现价的。总花费不超过 $0.15。

## 接着看

- [竞品价格监控用什么接口？按次付费，一个月多少钱](../answers/competitor-price-monitoring-api.md)
- [1688 以图搜货怎么用 API 做？一张图找到同款货源](../answers/1688-image-search-api.md)
- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](../answers/compare-prices-across-marketplaces-with-ai.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- 教程：[批量导出亚马逊评论：能取多少条，怎么取](../guides/export-amazon-reviews.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/track-amazon-competitor-prices/
