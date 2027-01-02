# 1688 源头工厂搜索 API

按产品关键词找源头工厂，返回店名、工厂会员号、所在地、主营和推广标记，每次一页约 20 家，保留原始顺序，每次 $0.0200 起，失败不扣费。

- 地址：`GET https://api.dataxapi.com/v1/alibaba_1688/factories/search`
- 编号：`alibaba_1688.factories.search`
- 也叫：1688 源头工厂搜索 API
- 价格：$0.0200 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页最多 50 条, 一页，带翻下一页的游标
- 返回源头工厂，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=alibaba_1688.factories.search&params=%7B%22query%22%3A%22%E9%9C%B2%E8%90%A5%E6%8E%A8%E8%BD%A6%22%7D)
- 英文名：[1688 source factory search API](https://dataxapi.com/apis/alibaba_1688/factories/search/)

## 能拿到什么

2026-12-29 18:49 UTC 录下的真实返回，这里是前 7 行。

| 字段 | 值 |
| --- | --- |
| location | 邢台 |
| main_products[] | 营地推车 |
| factory_area_m2 | 1,500 |
| employee_count | 19 |
| trust_pass_years | 2 |
| is_sponsored | true |
| rank | 1 |

## 首位保留推广标记

搜“露营推车”取到 21 家，第一条带推广标记。用 `member_id` 接工厂档案和在售商品，按同一工厂号核对。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 搜索词。示例：`露营推车`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 20 向上取整翻页，最多 5 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

找一家工厂，再核对货盘

输入 query=露营推车。把 member_id 原样填进档案和货盘的 id，保存推广标记、货号和起订量。次日用同一会员号复查，按货号查价时再核规格和单位。

按商品号复查价格 · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_watch.py

1688 源头工厂搜索 (alibaba_1688.factories.search) · 每天搜索页数 × 天数 · $0.02/页 · 空页预算 $0 · 单次上限 $0.02

1688 工厂资质档案 (alibaba_1688.factories.get) · 每天核对工厂数 × 天数 · $0.003/次 · 查无价未列明，按单次上限预留，实扣看回执 · 单次上限 $0.003

1688 工厂在售商品 (alibaba_1688.factories.products.list) · 每天核对工厂数 × 每家货盘页数 × 天数 · $0.015/页 · 空页预算 $0 · 单次上限 $0.015

按默认数量，整单估算 $0.038，预算上限 $0.038。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

## 返回字段

`data.items` 是源头工厂对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `member_id` | 文本 | 工厂会员编号。 | `compact` | 有 |
| `shop_name` | 文本 | 店铺名称。 | `compact` | 有 |
| `location` | 文本 | 所在地。 | `compact` | 有 |
| `main_products` | 文本列表 | 主营产品。 | `compact` | 有 |
| `factory_area_m2` | 数字 | 厂房面积（平方米）。 | `compact` | 有 |
| `employee_count` | 整数 | 员工数。 | `compact` | 有 |
| `trust_pass_years` | 整数 | 诚信通年限。 | `compact` | 有 |
| `url` | 链接 | 店铺链接。 | `compact` | 有 |
| `is_sponsored` | 是否 | 推广标记。 | `compact` | 有 |
| `rank` | 整数 | 返回顺序，从1起。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 352 B、`standard` 352 B、`full` 352 B（按 2026-12-29 18:49 UTC 录下的那次返回量的）。

## 翻页

每页约 20 条，最多 50 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.02），最多 $0.1。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 30 分钟。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0200，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0200 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 5 页：一次请求最多 $0.1；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 未扣费 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
| 400 | `cursor_invalid` | 游标不存在 | 未扣费 | 不能 |
| 400 | `cursor_mismatch` | 游标不是用这个接口和这组参数取得的 | 未扣费 | 改了再试 |
| 401 | `unauthorized` | 没有带凭证，或凭证无效、已停用、已过期 | 未扣费 | 不能 |
| 402 | `insufficient_balance` | 余额不足 | 未扣费 | 改了再试 |
| 402 | `key_budget_exceeded` | 超出这把 Key 的金额上限 | 未扣费 | 改了再试 |
| 402 | `run_budget_exceeded` | 超出这一轮任务的金额或次数上限 | 未扣费 | 不能 |
| 403 | `account_suspended` | 账户已停用 | 未扣费 | 不能 |
| 403 | `forbidden` | 这个凭证不能带这个选项 | 未扣费 | 不能 |
| 403 | `key_scope_denied` | 这把 Key 不能调用这个接口 | 未扣费 | 不能 |
| 404 | `run_not_found` | 没有这个运行编号 | 未扣费 | 不能 |
| 409 | `call_in_progress` | 这个幂等键的调用还在执行，稍后用同一个键再取 | 未扣费 | 只能用同一个幂等键 |
| 409 | `idempotency_conflict` | 这个幂等键已用于另一个请求 | 未扣费 | 改了再试 |
| 410 | `cursor_expired` | 游标已过期，请从第一页重新开始 | 未扣费 | 不能 |
| 410 | `run_expired` | 这一轮任务已到期，不能再发起调用 | 未扣费 | 不能 |
| 429 | `rate_limited` | 请求过快或同时进行的调用过多 | 未扣费 | 能 |
| 429 | `cost_cap_exceeded` | 这个账户今天的额度已用完 | 未扣费 | 能 |
| 429 | `uncharged_cost_limit` | 这个账户今天没取到数据、也没扣费的调用太多，这类接口到明天（UTC）再调 | 未扣费 | 能 |
| 500 | `settlement_unknown` | 这次调用的结算状态未知，请用同一个幂等键或请求号查询 | 待确认：按请求号查询 | 只能用同一个幂等键 |
| 500 | `internal_error` | 服务内部出错 | 未扣费 | 能 |
| 502 | `upstream_failed` | 这次没有取到结果，没有扣费，可以稍后重试 | 未扣费 | 能 |
| 502 | `cursor_unavailable` | 这个游标现在不可用，稍后重试或从第一页重新开始 | 未扣费 | 能 |
| 503 | `upstream_busy` | 现在请求较多，请稍后重试 | 未扣费 | 能 |
| 503 | `capability_paused` | 这个接口已暂停 | 未扣费 | 能 |
| 503 | `overloaded` | 服务繁忙，请稍后重试 | 未扣费 | 能 |
| 504 | `timeout` | 没有在时限内取到数据，可以用同一个幂等键重试 | 未扣费 | 能 |

[全部错误码](https://dataxapi.com/zh/docs/errors/)

## 请求

代码里的 Key 从环境变量读，不把真 Key 写进页面。

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/search" \
  --data-urlencode "query=露营推车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.factories.search(query="露营推车")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.factories.search({ query: "露营推车" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call alibaba_1688.factories.search 'query=露营推车'
```

### MCP

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DATAXAPI_API_KEY}"
      }
    }
  }
}
```

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `alibaba_1688.factories.search`。

## 返回

### 200

取自 2026-12-29 18:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 7.7 KB（精简 7.7 KB，完整 7.7 KB）。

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

### 200 · 另一份示例

取自 2026-12-29 18:49 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 412 B（精简 412 B，完整 412 B）。

```jsonc
{
  "code": "ok",
  "request_id": "e32831e8-62d8-452a-bd9f-85d165c6278e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.search",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "ac743744-68e1-48ec-9004-24593fce9b29",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "c56b1c87-2ac3-4763-a1bc-42400d9e6c9b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.02",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.02). Top up at top_up_url: $10 at least, about 500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.02）。到 top_up_url 充值：最低 $10，按这次的价格约够 500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "e00489d4-c6d9-4da3-9a8c-aa6351b6d823",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/alibaba_1688/factories/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `alibaba_1688.factories.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/alibaba_1688/factories/search.md，然后帮我用 DataXAPI 的接口 alibaba_1688.factories.search（1688 源头工厂搜索）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Ffactories%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.factories.search%EF%BC%881688%20%E6%BA%90%E5%A4%B4%E5%B7%A5%E5%8E%82%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Ffactories%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.factories.search%EF%BC%881688%20%E6%BA%90%E5%A4%B4%E5%B7%A5%E5%8E%82%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)

1688的接口：[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search/)、[1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/)、[1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list/)

怎么做和常见问题：[怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](https://dataxapi.com/zh/answers/1688-factory-profile-catalog-match/)

相关：[1688的全部接口](https://dataxapi.com/zh/apis/alibaba_1688/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[源头工厂对象的字段](https://dataxapi.com/zh/docs/objects/factory_listing/)

## 常见问题

### 1688 源头工厂搜索 API 多少钱？

$0.0200 一次。一次调用（一页）最高扣费 $0.0200。带 limit 一次请求最多翻 5 页、$0.1。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页约 20 条，最多 50 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.02），最多 $0.1。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 30 分钟。最后一页的 page.has_more 是 false。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/alibaba_1688/factories/search/)
