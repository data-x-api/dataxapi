# 小红书怎么从一个商品查到同店货盘，比较规格和券后价？

从小红书商品搜索取 shop.id，再查店铺和第一页在售商品，每次 $0.02 起。这三次合计 $0.11，失败不扣费。继续翻页按实际页数另计。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书商城的商品：标题、现价和原价（人民币）、已售件数、图片、店铺 | [`xiaohongshu.shop.products.search`](../apis/xiaohongshu/shop/products/search.md) | $0.02 / 次 |
| 按商品编号取小红书商城的一件商品：标题、现价和原价（人民币）、图片、评分、评价数、店铺 | [`xiaohongshu.shop.products.get`](../apis/xiaohongshu/shop/products/get.md) | $0.02 / 次 |
| 用商城商品搜索或详情里的 shop.id 查店名、累计售出件数、粉丝和评分，按店计费 | [`xiaohongshu.shop.sellers.get`](../apis/xiaohongshu/shop/sellers/get.md) | $0.045 / 次 |
| 按店铺编号取一页商品，分开给商品组和规格号、原展示价、券后展示价及销量，按综合排序，续页沿用同一店号和游标 | [`xiaohongshu.shop.sellers.products.list`](../apis/xiaohongshu/shop/sellers/products/list.md) | $0.045 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先看店的规模，再看商品

把搜索结果里 `shop.id` 的值填进两个接口的 `id`。如果手里已有商品详情，直接用详情里的同一个字段，可省一次搜索。遇到同名店铺，用编号分开。

12 月 30 日实查一家户外店，累计售出 114376 件、粉丝 2909 人、评分 4.5。累计件数没有时间窗口，不能写成月销，也不能乘今天的标价推成交额。

## 同一件商品降价了吗

实测第一页有 18 条，一条便携折叠桌记录的原展示价和券后展示价都是 13.57 元，销量显示已售 1489。此时价差是 0。若某天没有券后价，价差留白，不能算成便宜了 13.57 元。

按 `spu_id` 聚合同款，用 `sku_id` 核对具体规格。做日报时用店号、规格号和币种匹配两天记录。最低价变化先检查是否新增了便宜的配件规格，再判断同规格是否降价。

## 翻到哪里才算采完

保存返回的 `next_cursor`，下次原样放进 `cursor`，店号和排序保持不变。第二页实测又取到 18 条。按规格编号去重，游标结束后再比较新增和减少的规格。中途停止时给报告写明已读页数。

已知店号查一次店铺加两页商品，费用为 $0.135。如果只复查第一页的标价变化，单次 $0.045。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书商品搜索，$0.02 / 次
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜'

# 小红书商品详情，$0.02 / 次
npx dataxapi call xiaohongshu.shop.products.get 'id=67bc0378a2e72600153d3ed1'

# 小红书店铺详情，$0.045 / 次
npx dataxapi call xiaohongshu.shop.sellers.get 'id=65f8192356541c000144734a'

# 小红书商品搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/shop/sellers/get" \
  --data-urlencode "id=65f8192356541c000144734a" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`xiaohongshu.shop.sellers.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "23d7bbbe-1c83-4b23-93d2-5a6713eaa650",
  "data": {
    "item": {
      "shop_id": "65f8192356541c000144734a",
      "name": "一日三餐厨房旗舰店",
      "url": "https://www.xiaohongshu.com/explore/699d85a000000000e5ea0a78",
      "sold_count": 114376,
      "followers": 2909,
      "rating": 4.5
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.shop.sellers.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书选品怎么查：哪些单品卖得好、买家怎么说](xiaohongshu-product-research.md)
- [用户口碑怎么批量取？小红书、抖音评论和电商评价](product-reviews-chinese-social-media.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-shop-inventory-sku-prices/
