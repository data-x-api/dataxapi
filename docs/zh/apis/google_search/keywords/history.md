# Google 搜索热度趋势 API

查一个词在 Google 上的搜索热度走势（0 到 100），默认近 12 个月，可选近 1 小时到 2004 年至今，可指定国家。每次取一个对象；$0.0040 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/google_search/keywords/history`
- 编号：`google_search.keywords.history`
- 也叫：谷歌趋势
- 价格：$0.0040 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个搜索热度序列对象
- 返回搜索热度序列，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_search.keywords.history&params=%7B%22keyword%22%3A%22tea%22%2C%22region%22%3A%22US%22%7D)
- 英文名：[Google search interest over time API](https://dataxapi.com/apis/google_search/keywords/history/)

## 能拿到什么

2026-12-17 23:39 UTC 录下的真实返回，这里是前 2 行。

| start | interest |
| --- | --- |
| 2025-12-14 | 55 |
| 2025-12-21 | 40 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | 文本 | 是 | 要查的关键词。示例：`tea`。 |
| `region` | 文本 | 是 | 两位大写国家或地区代码，如 US。示例：`US`。 |
| `window` | 文本 |  | 看多长时间，不填是近 12 个月；all 是 2004 年至今。24h 以内按分钟给，7d 按小时，30d 和 90d 按天，12m 和 5y 按周，all 按月。取值：`1h`、`4h`、`24h`、`7d`、`30d`、`90d`、`12m`（默认）、`5y`、`all`。示例：`5y`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个搜索热度序列对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `region` | 文本 | 地区代码。 | `compact` | 有 |
| `period` | 文本 | 时间范围。 | `compact` | 有 |
| `points` | 对象列表 | 各期相对热度。 | `compact` | 有 |
| `points[].start` | 时间 | 区间开始时间。 | `compact` | 有 |
| `points[].interest` | 数字 | 相对热度（0 到 100）。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 2.7 KB、`standard` 2.7 KB、`full` 2.7 KB（按 2026-12-17 23:39 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0040，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0040 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

返回 404 `not_found`。报错里的 `charged` 和 `amount` 写明这次扣了多少。`reason` 写明是哪一种：`not_found`（不存在）或 `private_or_deleted`（私密或已删除）。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 以返回里的 charged 字段为准 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
| 401 | `unauthorized` | 没有带凭证，或凭证无效、已停用、已过期 | 未扣费 | 不能 |
| 402 | `insufficient_balance` | 余额不足 | 未扣费 | 改了再试 |
| 402 | `key_budget_exceeded` | 超出这把 Key 的金额上限 | 未扣费 | 改了再试 |
| 402 | `run_budget_exceeded` | 超出这一轮任务的金额或次数上限 | 未扣费 | 不能 |
| 403 | `account_suspended` | 账户已停用 | 未扣费 | 不能 |
| 403 | `forbidden` | 这个凭证不能带这个选项 | 未扣费 | 不能 |
| 403 | `key_scope_denied` | 这把 Key 不能调用这个接口 | 未扣费 | 不能 |
| 404 | `not_found` | 对象不存在、私密或已删除 | 以返回里的 charged 字段为准 | 不能 |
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
curl -G "https://api.dataxapi.com/v1/google_search/keywords/history" \
  --data-urlencode "keyword=tea" \
  --data-urlencode "region=US" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.keywords.history(keyword="tea", region="US")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.keywords.history({ keyword: "tea", region: "US" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call google_search.keywords.history keyword=tea region=US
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_search.keywords.history`。

## 返回

### 200

取自 2026-12-17 23:39 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 3.0 KB（精简 3.0 KB，完整 3.0 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "992a6798-4059-4962-b45f-274df79b7115",
  "data": {
    "item": {
      "keyword": "weekendvibes",
      "region": "US",
      "period": "12 months",
      "points": [
        { "start": "2025-12-14T00:00:00.000Z", "interest": 55 },
        { "start": "2025-12-21T00:00:00.000Z", "interest": 40 },
        // … 另有 51 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.history",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:30.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "d251ae41-1528-46ec-9156-6b62434b125b",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required", "region is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "243e5558-0e59-4aa8-9bd4-a6337dcb15c8",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.004",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.004). Top up at top_up_url: $10 at least, about 2,500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.004）。到 top_up_url 充值：最低 $10，按这次的价格约够 2,500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "5ffa42c8-69c6-46a0-a781-eaafaa6afb41",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.004",
  "retry": "no",
  "retry_after_seconds": null,
  "param": null,
  "reason": "not_found",
  "docs_url": "https://dataxapi.com/docs/errors#not_found"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "c0929019-33a9-4de8-898f-d4dbc09dbbd0",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_search/keywords/history.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_search.keywords.history`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_search/keywords/history.md，然后帮我用 DataXAPI 的接口 google_search.keywords.history（Google 搜索热度趋势）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Fkeywords%2Fhistory.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.keywords.history%EF%BC%88Google%20%E6%90%9C%E7%B4%A2%E7%83%AD%E5%BA%A6%E8%B6%8B%E5%8A%BF%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Fkeywords%2Fhistory.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.keywords.history%EF%BC%88Google%20%E6%90%9C%E7%B4%A2%E7%83%AD%E5%BA%A6%E8%B6%8B%E5%8A%BF%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)

Google 搜索的接口：[Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search/)、[Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search/)、[Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search/)、[Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search/)、[Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search/)、[Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search/)、[Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list/)、[Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search/)、[Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get/)、[Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)、[Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search/)、[Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search/)、[Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search/)、[Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search/)

怎么做和常见问题：[一个词在 Google 被搜多少次，在 AI 里被问多少次？](https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume/)

相关：[Google 搜索的全部接口](https://dataxapi.com/zh/apis/google_search/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[搜索热度序列对象的字段](https://dataxapi.com/zh/docs/objects/search_interest/)

## 常见问题

### Google 搜索热度趋势 API 多少钱？

$0.0040 一次。单次最高扣费 $0.0040。

### 什么情况下不收费？

出错和超时不收费。

### 对象不存在会怎样？

返回 404 not_found。报错里的 charged 和 amount 写明这次扣了多少。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/google_search/keywords/history/)
