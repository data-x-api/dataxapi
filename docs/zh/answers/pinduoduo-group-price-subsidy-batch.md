# 怎么批量核对拼多多百亿补贴，区分拼单价和券后价？

按商品号查当前百亿补贴，一批 1 至 50 个，整批只收一次，每次 $0.012 起，失败不扣费。还没有商品号时，先按关键词搜一页，再把选中的编号一次查完。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜一页约 20 件商品，分开返回拼单价、券后展示价、销量原文、展示销量与估算标记，可用商品号批查百亿补贴 | [`pinduoduo.products.search`](../apis/pinduoduo/products/search.md) | $0.012 / 次 |
| 每批查 1 至 50 个商品号是否在当前百亿补贴池，按首次出现顺序去重，每个不同编号返回一项，整批计费等 | [`pinduoduo.products.subsidy.list`](../apis/pinduoduo/products/subsidy/list.md) | $0.012 / 次 |
| 用京东商品号列出各个规格的名称、单价和有没有货 | [`jd.products.skus.list`](../apis/jd/products/skus/list.md) | $0.025 / 次 |
| 按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号 | [`taobao.products.search`](../apis/taobao/products/search.md) | $0.03 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 分清拼单价、券后价和销量标签

12 月 30 日搜“露营推车”，一页有 20 件。商品 `758668302780` 的拼单价和券后展示价同为 45.68 元。对照京东或淘宝时，先核对车斗容量、轮宽和是否含桌板。只对齐标题，会把一片桌板当整辆车比。

用 `price` 记拼单价，`display_price` 记券后展示价。销量标签为“34.5万+”，估算数是 345000。原文和估算标记同时留存，别由这个数计算精确的每日销量。

## 把数字字符串放进同一个数组

将商品号按首次出现顺序去重，分成每组最多 50 个，放进 `product_ids`。下面是实测同一批 5 个编号中的 3 行。收到结果后按编号关联，单独记录检查时间。

| 商品号 | is_subsidy | 如何记账 |
| --- | --- | --- |
| 1028784850618 | true | 命中当前补贴池 |
| 1014177893808 | false | 本次未命中 |
| 999999999999999 | false | 未命中，不能据此判断商品存在 |

## 每天核价要花多少

已知 120 个不同商品号，按 50、50、20 分三批，合计 $0.036。一批全部是 false 也完成了检查。搜索一页再查一批，合计 $0.024。

只在同一商品号、同一规格、同一价格口径下比较变化。状态从 true 变到 false 时，先打开原链接核对是否换了商品号，再决定是否调整自己的价格。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 拼多多商品搜索，$0.012 / 次
npx dataxapi call pinduoduo.products.search 'query=露营推车'

# 拼多多百亿补贴批量查询，$0.012 / 次
npx dataxapi call pinduoduo.products.subsidy.list 'product_ids=1028784850618,1014177893808,758668302780,474421028039,999999999999999'

# 京东商品规格价格与库存，$0.025 / 次
npx dataxapi call jd.products.skus.list 'id=100012043978'

# 拼多多商品搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call pinduoduo.products.search 'query=露营推车' --pages 5 --max-spend 0.06 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/pinduoduo/products/search" \
  --data-urlencode "query=露营推车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`pinduoduo.products.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "c52618c1-076c-4692-b970-a3b19ed36621",
  "data": {
    "items": [
      {
        "id": "148612982652",
        "title": "实测一个月露营推车，结论有点意外",
        "url": "https://www.dataxapi.com/examples/148612982652",
        "price": "45.68",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/2975f7263762818d.jpg"
        ],
        "display_price": "45.68",
        "has_coupon": false,
        "sales_count_label": "34.5万+",
        "display_sales_count": 345000,
        "display_sales_count_estimated": true,
        "shop_id": "106093137566",
        "shop_name": "木与光家居旗舰店"
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": "c1.aDK2T-2_rf6f0kVAlrjBQTc4GpYUuD7OzRcjrqZs",
    "cursor_expires_at": "2026-12-29T19:20:01.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "pinduoduo.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:50:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](taobao-jd-1688-xianyu-product-data-api.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/pinduoduo-group-price-subsidy-batch/
