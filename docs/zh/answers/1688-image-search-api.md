# 1688 以图搜货怎么用 API 做？一张图找到同款货源

把商品图的链接传给 DataXAPI 的 alibaba_1688.products.image.search，返回 1688 上最相近的 5 个货源，带批发价、店铺和货号，每次 $0.015。亚马逊、Temu 上看到的商品，拿主图就能反查。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号等 | [`alibaba_1688.products.image.search`](../apis/alibaba_1688/products/image/search.md) | $0.015 / 次 |
| 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存等 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 / 次 |
| 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片 | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 DataXAPI 实查：一张猫抓板的图，找到 5 家货源

2026 年 12 月 17 日查的。5 家全部 1 件起批，最贵的是最便宜的 2.4 倍；4 家在徐州，1 家在衡水：

| 店铺 | 批发价 | 起订 |
| --- | --- | --- |
| 徐州荣畅宠物用品 | ¥7 | 1 |
| 徐州灵喵电子商务 | ¥10.30 | 1 |
| 徐州宏泽宠物用品 | ¥13.50 | 1 |
| 徐州骄宠宠物用品 | ¥15.27 | 1 |
| 衡水宠纪元宠物用品 | ¥17 | 1 |

## 找到的是不是同一款，怎么确认？

图像相近不等于同款。拿返回的货号查详情（$0.005），对三样：规格名里的尺寸和材质、每个规格的单价、详情图。上面最便宜的 ¥7 那家，标题写的是“月亮猫窝木质可拆洗”，和原图的剑麻立式不是一种东西，只看价格就会选错。

图片选干净的主图：一件商品、白底、没有文字和边框。带促销字的图，先裁掉再搜。

## 整条选品流程要花多少？

从 20 个亚马逊商品开始，找货源、对规格、算差价：

| 步骤 | 接口 | 次数 | 花费 |
| --- | --- | --- | --- |
| 取商品主图和现价 | [`amazon.products.get`](../apis/amazon/products/get.md) | 20 | $0.06 |
| 以图搜货 | [`alibaba_1688.products.image.search`](../apis/alibaba_1688/products/image/search.md) | 20 | $0.3 |
| 每个挑 2 家查规格价 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | 40 | $0.2 |
| 合计 |  | 80 | $0.56 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 1688 以图搜货，$0.015 / 次
npx dataxapi call alibaba_1688.products.image.search 'image_url=https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg'

# 1688 商品详情，$0.005 / 次
npx dataxapi call alibaba_1688.products.get 'id=802770001495' 'view=full'

# 亚马逊商品详情，$0.003 / 次
npx dataxapi call amazon.products.get 'id=B004YAVF8I'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`alibaba_1688.products.image.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "7ba49801-60cb-4366-9470-75b8079ea430",
  "data": {
    "items": [
      {
        "id": "1668556930026769",
        "url": "https://www.dataxapi.com/examples/1668556930026769",
        "title": "速干运动 T 恤",
        "price": "12",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/9bd60e30e5f0645e.jpg"
        ],
        "shop": { "name": "轻山户外旗舰店" }
      },
      // … 另有 4 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.image.search",
    "result_status": "complete",
    "fetched_at": "2026-12-23T08:31:53.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [竞品价格监控用什么接口？按次付费，一个月多少钱](competitor-price-monitoring-api.md)
- [怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](1688-factory-profile-catalog-match.md)
- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](taobao-jd-1688-xianyu-product-data-api.md)
- 教程：[批量导出亚马逊评论：能取多少条，怎么取](../guides/export-amazon-reviews.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/1688-image-search-api/
