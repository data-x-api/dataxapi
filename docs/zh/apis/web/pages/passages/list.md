# 批量读网页并只取相关段落 API

一次给最多 20 个网址和一个问题，只返回每个网页里和问题相关的段落（Markdown），省掉整页正文，适合给 AI 找资料。按读到的网页数收费。每次约 5 条，最多 20 条；每返回一条 $0.0015，每次最少 $0.0015、最多 $0.0300。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/web/pages/passages/list`
- 编号：`web.pages.passages.list`
- 也叫：批量读网页、一次读多个网页、只要网页相关段落
- 价格：$0.0015 / 条
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页最多 20 条, 一次给全，不翻页
- 返回网页里的相关段落，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=web.pages.passages.list&params=%7B%22urls%22%3A%5B%22https%3A%2F%2Fexample.org%2F%22%2C%22https%3A%2F%2Fwww.iana.org%2Fdomains%2Freserved%22%5D%2C%22query%22%3A%22What+may+this+domain+be+used+for%3F%22%7D)
- 英文名：[Relevant passages from many pages API](https://dataxapi.com/apis/web/pages/passages/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-26 07:35 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 网页标题 | Example Domain |
| 和问题相关的段落 | This domain is for use in documentation examples without needing permission. |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `urls` | 文本列表 | 是 | 要读的公开网址，最多 20 个。读不到的不在结果里，也不收费。示例：`["https://example.org/","https://www.iana.org/domains/reserved"]`。 |
| `query` | 文本 | 是 | 想从这些网页里知道什么，写成问题或关键词。示例：`What may this domain be used for?`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

## 返回字段

`data.items` 是网页里的相关段落对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `url` | 链接 | 读的是哪个网址。 | `compact` | 有 |
| `title` | 文本 | 网页标题。 | `compact` | 有 |
| `passages` | 文本列表 | 和问题相关的段落，保留 Markdown 格式；一个网页合计最长约 3,000 字。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `published_at` | 时间 | 网页的发布日期；没写时为 null。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 3.0 KB、`standard` 3.0 KB、`full` 3.0 KB（按 2026-12-26 07:35 UTC 录下的那次返回量的）。

## 翻页

每页约 5 条，最多 20 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | 每条有效数据 $0.0015，每次最少 $0.0015 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0300 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
curl "https://api.dataxapi.com/v1/web/pages/passages/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://example.org/","https://www.iana.org/domains/reserved"],"query":"What may this domain be used for?"}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.passages.list(urls=["https://example.org/", "https://www.iana.org/domains/reserved"], query="What may this domain be used for?")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.passages.list({ urls: ["https://example.org/", "https://www.iana.org/domains/reserved"], query: "What may this domain be used for?" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call web.pages.passages.list urls=https://example.org/,https://www.iana.org/domains/reserved 'query=What may this domain be used for?'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `web.pages.passages.list`。

## 返回

### 200

取自 2026-12-26 07:35 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 6.4 KB（精简 6.4 KB，完整 6.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "3b3e4d07-e12a-46fd-83cf-6b25d07bc81d",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1530486814980942",
        "title": "Example Domain",
        "passages": [
          "This domain is for use in documentation examples without needing permission."
        ],
        "published_at": null
      },
      // … 另有 1 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 2
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.passages.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:35:03.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 空结果

取自 2026-12-26 07:33 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 406 B（精简 406 B，完整 406 B）。

```jsonc
{
  "code": "ok",
  "request_id": "112636ee-7f8a-428f-81df-57194a311a13",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.passages.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T07:33:32.000Z",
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
  "request_id": "d22af91e-f38a-4335-bedc-1ca931c32a6a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["urls is required", "query is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "9fe6e2f4-7c14-4043-afac-5014d918c18b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.03",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.03). Top up at top_up_url: $10 at least, about 333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.03）。到 top_up_url 充值：最低 $10，按这次的价格约够 333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "c1d4d636-7586-4fdb-a6cf-045be35c0585",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/web/pages/passages/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `web.pages.passages.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/web/pages/passages/list.md，然后帮我用 DataXAPI 的接口 web.pages.passages.list（批量读网页并只取相关段落）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Fpassages%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.passages.list%EF%BC%88%E6%89%B9%E9%87%8F%E8%AF%BB%E7%BD%91%E9%A1%B5%E5%B9%B6%E5%8F%AA%E5%8F%96%E7%9B%B8%E5%85%B3%E6%AE%B5%E8%90%BD%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Fpassages%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.passages.list%EF%BC%88%E6%89%B9%E9%87%8F%E8%AF%BB%E7%BD%91%E9%A1%B5%E5%B9%B6%E5%8F%AA%E5%8F%96%E7%9B%B8%E5%85%B3%E6%AE%B5%E8%90%BD%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 网页搜索与抓取数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的网页搜索与抓取数据：[DuckDuckGo 搜索结果](https://dataxapi.com/zh/apis/duckduckgo/results/search/)、[Brave 搜索结果](https://dataxapi.com/zh/apis/brave/results/search/)、[Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search/)、[Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/)、[Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search/)、[Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search/)、[Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search/)、[百度搜索结果](https://dataxapi.com/zh/apis/baidu/results/search/)、[Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search/)、[Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search/)、[Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search/)、[Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list/)、[Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search/)、[Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get/)、[Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search/)、[必应搜索结果整页（SERP）](https://dataxapi.com/zh/apis/bing/full/results/search/)、[Naver 搜索结果](https://dataxapi.com/zh/apis/naver/results/search/)、[雅虎搜索结果](https://dataxapi.com/zh/apis/yahoo/results/search/)、[Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list/)、[必应网页搜索结果](https://dataxapi.com/zh/apis/bing/results/search/)、[Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search/)

网页的接口：[网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get/)、[网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get/)、[整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list/)、[网站链接发现](https://dataxapi.com/zh/apis/web/urls/list/)、[全网搜索](https://dataxapi.com/zh/apis/web/results/search/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get/)、[批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list/)、[按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list/)

相关：[网页的全部接口](https://dataxapi.com/zh/apis/web/)、[网页搜索与抓取数据](https://dataxapi.com/zh/categories/web-search/)、[网页里的相关段落对象的字段](https://dataxapi.com/zh/docs/objects/web_passage/)

## 常见问题

### 批量读网页并只取相关段落 API 多少钱？

每返回一条 $0.0015，每次最少 $0.0015、最多 $0.0300。单次最高扣费 $0.0300。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页约 5 条，最多 20 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/web/pages/passages/list/)
