# Tripadvisor 点评 API

用酒店、餐厅或景点的 Tripadvisor 链接翻页取点评：标题、正文、评分和时间。每次最多 20 条；$0.0009 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/tripadvisor/places/reviews/list`
- 编号：`tripadvisor.places.reviews.list`
- 也叫：猫途鹰点评
- 价格：$0.0009 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一页，带翻下一页的游标
- 返回应用或商家评价，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=tripadvisor.places.reviews.list&params=%7B%22url%22%3A%22https%3A%2F%2Fwww.tripadvisor.com%2FHotel_Review-g60763-d93450-Reviews-Hotel.html%22%7D)
- 英文名：[Tripadvisor reviews API](https://dataxapi.com/apis/tripadvisor/places/reviews/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-17 23:39 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 评价标题 | Easy to follow |
| 评价正文 | The instructions were clear and easy to follow. |
| 评分 | 3 |
| 评价时间 | 2026-12-17 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | 文本 | 是 | 对象的链接，可代替编号。示例：`https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html`。长链接：`https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 20 向上取整翻页，最多 5 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是应用或商家评价对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 评价编号。 | `compact` | 有 |
| `parent_id` | 文本 | 评价对象编号。 | `compact` | 有 |
| `text` | 文本 | 评价正文。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `rating` | 数字 | 评分（满分 5）。 | `compact` | 有 |
| `title` | 文本 | 评价标题。 | `compact` | 有 |
| `published_at` | 时间 | 评价时间。 | `compact` | 有 |
| `version` | 文本 | 应用版本。 | `compact` | 这个接口不提供 |
| `reply` | 文本 | 商家回复。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 这个接口不提供 |
| `url` | 链接 | 评价链接。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 670 B、`standard` 953 B、`full` 953 B（按 2026-12-17 23:39 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.0009），最多 $0.0045。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0009，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0009 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 5 页：一次请求最多 $0.0045；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

目标不存在时也可能返回空列表。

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
curl -G "https://api.dataxapi.com/v1/tripadvisor/places/reviews/list" \
  --data-urlencode "url=https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tripadvisor.places.reviews.list(url="https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tripadvisor.places.reviews.list({ url: "https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call tripadvisor.places.reviews.list url=https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `tripadvisor.places.reviews.list`。

## 返回

### 200

取自 2026-12-17 23:39 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 19.1 KB（精简 14.1 KB，完整 19.1 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "af160ad7-0ac0-4beb-8153-1e0834ac2c3c",
  "data": {
    "items": [
      {
        "id": "1715624173471559",
        "parent_id": "1269580666673073",
        "text": "The instructions were clear and easy to follow.",
        "rating": 3,
        "title": "Easy to follow",
        "published_at": "2026-12-17T00:00:00.000Z",
        "url": "https://reviews.example.org/1715624173471559"
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": "c1.zXmOrlisNlVJwvU5uOuSO6iU0wbv3iLVa-h390r7",
    "cursor_expires_at": "2026-12-18T00:39:47.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "tripadvisor.places.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "version": "capability", "reply": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### 空结果

取自 2026-12-17 23:53 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 457 B（精简 457 B，完整 457 B）。

```jsonc
{
  "code": "ok",
  "request_id": "6fdd81d5-349d-482c-9eba-d9142a197bd6",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tripadvisor.places.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:53:41.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "version": "capability", "reply": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "325044a2-af6e-41a7-aa33-9f26ed3b3603",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "18cc9b5c-db89-4642-9f22-bc94a8ae7c3b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0009",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0009). Top up at top_up_url: $10 at least, about 11,111 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0009）。到 top_up_url 充值：最低 $10，按这次的价格约够 11,111 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "2f786b36-a38a-4e6c-af38-624dbddf8476",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/tripadvisor/places/reviews/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `tripadvisor.places.reviews.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/tripadvisor/places/reviews/list.md，然后帮我用 DataXAPI 的接口 tripadvisor.places.reviews.list（Tripadvisor 点评）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftripadvisor%2Fplaces%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tripadvisor.places.reviews.list%EF%BC%88Tripadvisor%20%E7%82%B9%E8%AF%84%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftripadvisor%2Fplaces%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tripadvisor.places.reviews.list%EF%BC%88Tripadvisor%20%E7%82%B9%E8%AF%84%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 应用与点评数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、招聘与房产、AI 生图与视频。

其他平台的应用与点评数据：[App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list/)、[Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list/)、[Trustpilot 企业评价](https://dataxapi.com/zh/apis/trustpilot/companies/reviews/list/)、[Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list/)、[Yelp 商户评价](https://dataxapi.com/zh/apis/yelp/places/reviews/list/)、[App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get/)、[App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search/)、[Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get/)、[Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search/)、[G2 软件评价](https://dataxapi.com/zh/apis/g2/products/reviews/list/)、[G2 同类替代软件](https://dataxapi.com/zh/apis/g2/products/alternatives/list/)

怎么做和常见问题：[Trustpilot、Yelp、Tripadvisor、Airbnb 的评价怎么用接口拿？](https://dataxapi.com/zh/answers/trustpilot-yelp-tripadvisor-reviews-api/)

相关：[应用与点评数据](https://dataxapi.com/zh/categories/apps-reviews/)、[应用或商家评价对象的字段](https://dataxapi.com/zh/docs/objects/business_review/)

## 常见问题

### Tripadvisor 点评 API 多少钱？

$0.0009 一次。一次调用（一页）最高扣费 $0.0009。带 limit 一次请求最多翻 5 页、$0.0045。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.0009），最多 $0.0045。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

目标不存在时也可能返回空列表。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/tripadvisor/places/reviews/list/)
