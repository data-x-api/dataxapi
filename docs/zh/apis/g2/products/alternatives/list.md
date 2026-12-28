# G2 同类替代软件 API

填 G2 产品代号或网址，取 G2 给这款软件列的替代品：名字、评分、评价数、用户说它哪点更好或更差、共同的类目，一次约 10 款。每次约 10 条，最多 20 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/g2/products/alternatives/list`
- 编号：`g2.products.alternatives.list`
- 也叫：G2 竞品软件、软件替代品
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页最多 20 条, 一次给全，不翻页
- 返回替代软件，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=g2.products.alternatives.list&params=%7B%22id%22%3A%22docusign%22%7D)
- 英文名：[G2 software alternatives API](https://dataxapi.com/apis/g2/products/alternatives/list/)

## 能拿到什么

2026-12-26 15:23 UTC 录下的真实返回，这里是前 5 行。

| 字段 | 值 |
| --- | --- |
| position | 1 |
| rating | 4.7 |
| review_count | 811 |
| reviewers_say[] | Easier to do business with |
| shared_categories[] | Google Workspace Office Tools |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `id`、`url` 里给且只给一个 | 产品代号：G2 网址 /products/ 后面那一段，如 docusign。示例：`docusign`。 |
| `url` | 文本 | `id`、`url` 里给且只给一个 | 对象的链接，可代替编号。示例：`https://www.g2.com/products/docusign/reviews`。长链接：`https://www.g2.com/products/docusign/reviews`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是替代软件对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 产品代号，可以拿去查它的评价。 | `compact` | 有 |
| `name` | 文本 | 软件名称。 | `compact` | 有 |
| `position` | 整数 | 在替代品里排第几，从 1 起。 | `compact` | 有 |
| `rating` | 数字 | 评分（满分 5）。 | `compact` | 有 |
| `review_count` | 整数 | 评价数。 | `compact` | 有 |
| `reviewers_say` | 文本列表 | 用户和所查产品比，说它哪点更好或更差，英文原文。 | `compact` | 有 |
| `shared_categories` | 文本列表 | 两款软件共同的类目，英文原文。 | `compact` | 有 |
| `vendor` | 文本 | 出品公司。 | `compact` | 有 |
| `description` | 文本 | 产品介绍。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 有 |
| `url` | 链接 | G2 页面。 | `compact` | 有 |
| `image` | 链接 | 图标。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 311 B、`standard` 744 B、`full` 744 B（按 2026-12-26 15:23 UTC 录下的那次返回量的）。

## 翻页

每页约 10 条，最多 20 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-28 06:19 UTC，按价目版本 190，2026-12-28 04:57 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

目标不存在时也可能返回空列表。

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
curl -G "https://api.dataxapi.com/v1/g2/products/alternatives/list" \
  --data-urlencode "id=docusign" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.g2.products.alternatives.list(id="docusign")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.g2.products.alternatives.list({ id: "docusign" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call g2.products.alternatives.list id=docusign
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `g2.products.alternatives.list`。

## 返回

### 200

取自 2026-12-26 15:23 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 7.7 KB（精简 3.4 KB，完整 7.7 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "bed7a756-1a59-4c7f-a614-066b5811c188",
  "data": {
    "items": [
      {
        "id": "example-forms",
        "name": "Example Forms",
        "position": 1,
        "rating": 4.7,
        "review_count": 811,
        "reviewers_say": [
          "Easier to do business with",
          "Better at support",
          // … 另有 1 条
        ],
        "shared_categories": [
          "Google Workspace Office Tools",
          "E-Signature",
          // … 另有 1 条
        ],
        "vendor": "Example Forms GmbH",
        "description": "Send documents, collect signatures and keep signed copies in one place.",
        "url": "https://www.g2.com/products/example-forms/reviews",
        "image": "https://images.example.com/example-forms.png"
      },
      // … 另有 9 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "g2.products.alternatives.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T15:23:08.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 空结果

取自 2026-12-26 15:23 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 412 B（精简 412 B，完整 412 B）。

```jsonc
{
  "code": "ok",
  "request_id": "97d1b838-4cc3-4acb-9a32-7fe0ad21d0e7",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "g2.products.alternatives.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T15:23:08.000Z",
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
  "request_id": "2ab0f0e4-5d34-48eb-bab0-1435688e1834",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "d3fb3d6a-e765-46b2-aacc-59265aba4105",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.002",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.002). Top up at top_up_url: $10 at least, about 5,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.002）。到 top_up_url 充值：最低 $10，按这次的价格约够 5,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "41912d5e-291d-441d-af6a-47a87a72f26c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/g2/products/alternatives/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `g2.products.alternatives.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/g2/products/alternatives/list.md，然后帮我用 DataXAPI 的接口 g2.products.alternatives.list（G2 同类替代软件）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fg2%2Fproducts%2Falternatives%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20g2.products.alternatives.list%EF%BC%88G2%20%E5%90%8C%E7%B1%BB%E6%9B%BF%E4%BB%A3%E8%BD%AF%E4%BB%B6%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fg2%2Fproducts%2Falternatives%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20g2.products.alternatives.list%EF%BC%88G2%20%E5%90%8C%E7%B1%BB%E6%9B%BF%E4%BB%A3%E8%BD%AF%E4%BB%B6%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 应用与点评数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、招聘与房产、AI 生图与视频。

其他平台的应用与点评数据：[App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get/)、[App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search/)、[Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get/)、[Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search/)、[App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list/)、[Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list/)、[Trustpilot 企业评价](https://dataxapi.com/zh/apis/trustpilot/companies/reviews/list/)、[Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list/)、[Tripadvisor 点评](https://dataxapi.com/zh/apis/tripadvisor/places/reviews/list/)、[Yelp 商户评价](https://dataxapi.com/zh/apis/yelp/places/reviews/list/)

G2的接口：[G2 软件评价](https://dataxapi.com/zh/apis/g2/products/reviews/list/)、[G2 同类替代软件](https://dataxapi.com/zh/apis/g2/products/alternatives/list/)

相关：[应用与点评数据](https://dataxapi.com/zh/categories/apps-reviews/)、[替代软件对象的字段](https://dataxapi.com/zh/docs/objects/software_alternative/)

## 常见问题

### G2 同类替代软件 API 多少钱？

$0.0020 一次。单次最高扣费 $0.0020。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页约 10 条，最多 20 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

### 对象不存在会怎样？

目标不存在时也可能返回空列表。

---

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/g2/products/alternatives/list/)
