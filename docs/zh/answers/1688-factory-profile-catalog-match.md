# 怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？

用 DataXAPI 搜一页工厂，把同一个会员编号传给工厂档案和在售商品接口。查档每次 $0.003，搜一页、查一家档案和一页货盘合计 $0.038。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按产品关键词找源头工厂，返回店名、工厂会员号、所在地、主营和推广标记，每次一页约 20 家，保留原始顺序 | [`alibaba_1688.factories.search`](../apis/alibaba_1688/factories/search.md) | $0.02 / 次 |
| 用会员编号核对一家店的工厂标记、成立日、诚信通年限、员工、面积、产线设备、加工方式、年交易额档位和起订量 | [`alibaba_1688.factories.get`](../apis/alibaba_1688/factories/get.md) | $0.003 / 次 |
| 按工厂会员号取一页在售商品，约 20 件，带起订量、单位、阶梯价和图片，用 id 直接查 1688 商品详情 | [`alibaba_1688.factories.products.list`](../apis/alibaba_1688/factories/products/list.md) | $0.015 / 次 |
| 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存等 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 第一步，搜“露营推车”，保留推广位

在 `alibaba_1688.factories.search` 里填 `query=露营推车`，每页 $0.02。12 月 30 日实测第一页有 21 家，首条来自邢台，主营营地推车和野营折叠桌椅。它的 `rank` 是 1，`is_sponsored` 为 true。保留原顺序和推广标记，别把首位当成质量评分。

把 `member_id` 连同前缀按文本保存。接下来两次请求都用它填 `id`，回包再核对会员编号。店名相近时，这一步能防止把甲厂的设备和乙厂的报价拼在一起。

## 第二步，拿工厂档案列出打样前要问的事

调用 `alibaba_1688.factories.get`，每厂 $0.003。这家店的 `is_factory` 为 true，档案列有 19 名员工、1,500 平方米厂房和 1 条产线。以下是这次返回的节选。平台标记和档案可以筛选候选厂，不能替代线下验厂。

| 档案字段 | 实录 | 向工厂核实 |
| --- | --- | --- |
| production_line_count | 1 条 | 这条线什么时候能排进本单？ |
| equipment | 铆钉机 50 台 | 哪些能做图纸要求的车架接头？ |
| processing_modes | 含来样加工 | 打样按图纸还是实物验收？ |

## 第三步，按订购量核对同一款车的阶梯价

用 `alibaba_1688.factories.products.list` 取在售货盘，每页 $0.015。该厂首页有 20 条商品，首条按辆计价，`price_tiers` 里 1 辆起每辆 209.90 元，10 辆起每辆 199.40 元。按后一档估算，10 辆货款为 1,994 元，运费和定制费另向卖家确认。

报价表按会员编号和商品号 `id` 配对，另存单位、起订量、数量档和采集日。需要下一页时保持厂号不变，把 `next_cursor` 原样传给 `cursor`。需要核对颜色、规格或库存时再用商品号查商品详情并传 `view=full`，另计 $0.005。

## 同一页选三家，搜索费只算一次

从同一页挑三家，每家读一次档案和一页货盘，一共 7 次请求，合计 $0.074。如果已有三个会员编号，可以直接从第二步开始，合计 $0.054。这两笔预算都不含翻页和商品详情。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 1688 源头工厂搜索，$0.02 / 次
npx dataxapi call alibaba_1688.factories.search 'query=露营推车'

# 1688 工厂资质档案，$0.003 / 次
npx dataxapi call alibaba_1688.factories.get 'id=b2b-22211672588606e7aa'

# 1688 工厂在售商品，$0.015 / 次
npx dataxapi call alibaba_1688.factories.products.list 'id=b2b-22211672588606e7aa'

# 1688 源头工厂搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call alibaba_1688.factories.search 'query=露营推车' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/search" \
  --data-urlencode "query=露营推车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`alibaba_1688.factories.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "a724f097-d40c-4a05-8cca-1890b3fe3cf8",
  "data": {
    "items": [
      {
        "member_id": "b2b-e5eef42ad28a1220da",
        "shop_name": "一日三餐厨房旗舰店",
        "location": "邢台",
        "main_products": [
          "营地推车",
          "野营折叠桌椅",
          // … 另有 1 条
        ],
        "factory_area_m2": 1500,
        "employee_count": 19,
        "trust_pass_years": 2,
        "url": "https://www.dataxapi.com/examples/1803928521782311",
        "is_sponsored": true,
        "rank": 1
      },
      // … 另有 20 条
    ]
  },
  "page": {
    "next_cursor": "c1.KrSVs-1uz9Mn0T1Nj0n08QbrR6JdoO01Is6NW-6G",
    "cursor_expires_at": "2026-12-29T19:19:39.000Z",
    "has_more": true,
    "returned": 21
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.search",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [1688 以图搜货怎么用 API 做？一张图找到同款货源](1688-image-search-api.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](competitor-price-monitoring-api.md)
- [淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](taobao-jd-1688-xianyu-product-data-api.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/1688-factory-profile-catalog-match/
