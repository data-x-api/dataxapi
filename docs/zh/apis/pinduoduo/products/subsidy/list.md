# 拼多多百亿补贴批量查询 API

每批查 1 至 50 个商品号是否在当前百亿补贴池，按首次出现顺序去重，每个不同编号返回一项，整批计费，不存在的商品号也标为 false，每次 $0.0120 起，失败不扣费。

- 地址：`POST https://api.dataxapi.com/v1/pinduoduo/products/subsidy/list`
- 编号：`pinduoduo.products.subsidy.list`
- 也叫：拼多多百亿补贴批量查询 API
- 价格：$0.0120 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每个不同商品号一条, 按首次出现顺序一次给全
- 返回百亿补贴标记，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=pinduoduo.products.subsidy.list&params=%7B%22product_ids%22%3A%5B%221028784850618%22%2C%221014177893808%22%2C%22758668302780%22%2C%22474421028039%22%2C%22999999999999999%22%5D%7D)
- 英文名：[Pinduoduo subsidy batch check API](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/)

## 五个商品号一次检查

实查同一批 5 个商品号，1 个命中，其余为 false。批内按编号对齐，全部为 false 也完成了整批检查。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `product_ids` | 文本列表 | 是 | 1至50个数字字符串，重复编号只查一次。示例：`["1028784850618","1014177893808","758668302780","474421028039","999999999999999"]`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

搜拼单价，再按批核补贴

输入 query=露营推车。商品号按文本去重，每 50 个一批填 product_ids，末批向上取整。次日重查原名单，全为 false 也按一批计费。分开记拼单价和券后价，规格和币种未对齐时不可比。

其他平台的搜索比价 · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_compare.py

拼多多商品搜索 (pinduoduo.products.search) · 每天搜索页数 × 天数 · $0.012/页 · 空页预算 $0 · 单次上限 $0.012

拼多多百亿补贴批量查询 (pinduoduo.products.subsidy.list) · 向上取整(每天不同商品号 ÷ 50) × 天数 · $0.012/批 · 单次上限 $0.012

按默认数量，整单估算 $0.024，预算上限 $0.024。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

这个接口只用 POST，参数放在 JSON 请求体里。

## 返回字段

`data.items` 是百亿补贴标记对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 商品编号。 | `compact` | 有 |
| `is_subsidy` | 是否 | 是否在当前百亿补贴池。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 42 B、`standard` 42 B、`full` 42 B（按 2026-12-29 18:50 UTC 录下的那次返回量的）。

## 翻页

一次提交 1 至 50 个商品 ID。按首次出现的顺序去重，每个不同的编号返回一项。整批只收一次，不分页，没有游标，不接受 limit。false 表示不在当前补贴池，不能证明商品存在。

每批 $0.0120，提交 1 个和 50 个编号价格相同。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0120，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0120 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

按每批 50 个不同商品号计算，查 1,000 个需 20 批，合计 $0.2400。

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 未扣费 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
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
| 410 | `run_expired` | 这一轮任务已到期，不能再发起调用 | 未扣费 | 不能 |
| 429 | `rate_limited` | 请求过快或同时进行的调用过多 | 未扣费 | 能 |
| 429 | `cost_cap_exceeded` | 这个账户今天的额度已用完 | 未扣费 | 能 |
| 429 | `uncharged_cost_limit` | 这个账户今天没取到数据、也没扣费的调用太多，这类接口到明天（UTC）再调 | 未扣费 | 能 |
| 500 | `settlement_unknown` | 这次调用的结算状态未知，请用同一个幂等键或请求号查询 | 待确认：按请求号查询 | 只能用同一个幂等键 |
| 500 | `internal_error` | 服务内部出错 | 未扣费 | 能 |
| 502 | `upstream_failed` | 这次没有取到结果，没有扣费，可以稍后重试 | 未扣费 | 能 |
| 503 | `upstream_busy` | 现在请求较多，请稍后重试 | 未扣费 | 能 |
| 503 | `capability_paused` | 这个接口已暂停 | 未扣费 | 能 |
| 503 | `overloaded` | 服务繁忙，请稍后重试 | 未扣费 | 能 |
| 504 | `timeout` | 没有在时限内取到数据，可以用同一个幂等键重试 | 未扣费 | 能 |

[全部错误码](https://dataxapi.com/zh/docs/errors/)

## 请求

代码里的 Key 从环境变量读，不把真 Key 写进页面。

### cURL

```bash
curl "https://api.dataxapi.com/v1/pinduoduo/products/subsidy/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_ids":["1028784850618","1014177893808","758668302780","474421028039","999999999999999"]}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.pinduoduo.products.subsidy.list(product_ids=["1028784850618", "1014177893808", "758668302780", "474421028039", "999999999999999"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.pinduoduo.products.subsidy.list({ product_ids: ["1028784850618", "1014177893808", "758668302780", "474421028039", "999999999999999"] });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call pinduoduo.products.subsidy.list product_ids=1028784850618,1014177893808,758668302780,474421028039,999999999999999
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `pinduoduo.products.subsidy.list`。

## 返回

### 200

取自 2026-12-29 18:50 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 625 B（精简 625 B，完整 625 B）。

```jsonc
{
  "code": "ok",
  "request_id": "fafe07e6-21c4-4666-a2ea-a27059ef9d65",
  "data": {
    "items": [
      { "id": "1028784850618", "is_subsidy": true },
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
    "capability": "pinduoduo.products.subsidy.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:50:03.000Z",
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

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "60fd6044-6e11-4553-affd-23313e866e2c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["product_ids is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "af909040-fee7-4187-bbca-419f87c05b48",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.012). Top up at top_up_url: $10 at least, about 833 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.012）。到 top_up_url 充值：最低 $10，按这次的价格约够 833 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "605e63a6-0293-4f6e-9e16-57aa1e936be3",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/pinduoduo/products/subsidy/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `pinduoduo.products.subsidy.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list.md，然后帮我用 DataXAPI 的接口 pinduoduo.products.subsidy.list（拼多多百亿补贴批量查询）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fpinduoduo%2Fproducts%2Fsubsidy%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20pinduoduo.products.subsidy.list%EF%BC%88%E6%8B%BC%E5%A4%9A%E5%A4%9A%E7%99%BE%E4%BA%BF%E8%A1%A5%E8%B4%B4%E6%89%B9%E9%87%8F%E6%9F%A5%E8%AF%A2%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fpinduoduo%2Fproducts%2Fsubsidy%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20pinduoduo.products.subsidy.list%EF%BC%88%E6%8B%BC%E5%A4%9A%E5%A4%9A%E7%99%BE%E4%BA%BF%E8%A1%A5%E8%B4%B4%E6%89%B9%E9%87%8F%E6%9F%A5%E8%AF%A2%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)

拼多多的接口：[拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search/)、[拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list/)

怎么做和常见问题：[怎么批量核对拼多多百亿补贴，区分拼单价和券后价？](https://dataxapi.com/zh/answers/pinduoduo-group-price-subsidy-batch/)

相关：[拼多多的全部接口](https://dataxapi.com/zh/apis/pinduoduo/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[百亿补贴标记对象的字段](https://dataxapi.com/zh/docs/objects/subsidy_status/)

## 常见问题

### 拼多多百亿补贴批量查询 API 多少钱？

$0.0120 一次。单次最高扣费 $0.0120。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

一次提交 1 至 50 个商品 ID。按首次出现的顺序去重，每个不同的编号返回一项。整批只收一次，不分页，没有游标，不接受 limit。false 表示不在当前补贴池，不能证明商品存在。每批 $0.0120，提交 1 个和 50 个编号价格相同。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list/)
