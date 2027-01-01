# 网页速度与 Lighthouse 体检 API

用 Lighthouse 测一个网页：性能、SEO、无障碍、最佳实践四个分，LCP、CLS、TBT 等速度指标，以及没过的检查。默认按手机测，可选电脑。先提交，再用返回的编号取结果，通常半分钟到一分钟。每次取一个对象；$0.0100 一次。出错、超时、对象不存在都不收费。

- 地址：`POST https://api.dataxapi.com/v1/web/pages/speed/get`
- 编号：`web.pages.speed.get`
- 也叫：网页速度、网站测速、网页测速、页面性能检测
- 价格：$0.0100 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个网页速度与 Lighthouse 体检对象
- 返回网页速度与 Lighthouse 体检，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=web.pages.speed.get&params=%7B%22url%22%3A%22https%3A%2F%2Fexample.org%2F%22%7D)
- 英文名：[Page speed and Lighthouse audit API](https://dataxapi.com/apis/web/pages/speed/get/)

## 能拿到什么

2026-12-26 13:48 UTC 录下的真实返回，这里是前 2 行。

| audit | category | problem | score | detail |
| --- | --- | --- | --- | --- |
| cache-insight | performance | Use efficient cache lifetimes | 0 | Est savings of 94 KiB |
| font-display-insight | performance | Font display | 50 | Est savings of 20 ms |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | 文本 | 是 | 一个公开网页的网址，要能直接打开。示例：`https://example.org/`。长链接：`https://example.org/`。 |
| `device` | 文本 |  | 按 mobile 手机测还是 desktop 电脑测，默认手机。取值：`mobile`（默认）、`desktop`。示例：`desktop`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

### GET 读取结果（查询参数）

以下参数仅用于读取结果，请勿放入 POST 请求体。

`GET /v1/calls/{request_id}/result?view=full`

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个网页速度与 Lighthouse 体检对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `url` | 链接 | 测的网址。 | `compact` | 有 |
| `final_url` | 链接 | 网站跳转后的实际地址。 | `compact` | 有 |
| `device` | 文本 | 按手机还是电脑测的。取值：`mobile`、`desktop`。 | `compact` | 有 |
| `performance_score` | 整数 | 性能分，0 到 100。 | `compact` | 有 |
| `seo_score` | 整数 | SEO 分，0 到 100。 | `compact` | 有 |
| `accessibility_score` | 整数 | 无障碍分，0 到 100。 | `compact` | 有 |
| `best_practices_score` | 整数 | 最佳实践分，0 到 100。 | `compact` | 有 |
| `lcp_ms` | 整数 | 最大内容绘制（LCP）：主要内容多久显示出来，2500 以内算好，毫秒。 | `compact` | 有 |
| `cls` | 数字 | 累积布局偏移（CLS）：页面跳动的程度，0.1 以内算好。 | `compact` | 有 |
| `tbt_ms` | 整数 | 总阻塞时间（TBT）：页面卡住不响应多久，200 以内算好，毫秒。 | `compact` | 有 |
| `fcp_ms` | 整数 | 首次内容绘制（FCP）：多久出现第一块内容，毫秒。 | `compact` | 有 |
| `speed_index_ms` | 整数 | 速度指数（Speed Index）：内容铺满屏幕的快慢，毫秒。 | `compact` | 有 |
| `interactive_ms` | 整数 | 可交互时间（TTI），毫秒。 | `compact` | 有 |
| `server_response_ms` | 整数 | 服务器响应时间，毫秒。 | `compact` | 有 |
| `page_weight_bytes` | 整数 | 整个网页要下载多少字节。 | `compact` | 有 |
| `failed_audits` | 对象列表 | 没过的检查，全过为空列表。 | `compact` | 有 |
| `failed_audits[].audit` | 文本 | 检查项的代号，和 Lighthouse 一致。 | `compact` | 有 |
| `failed_audits[].category` | 文本 | 属于哪一类。取值：`performance`、`seo`、`accessibility`、`best_practices`。 | `compact` | 有 |
| `failed_audits[].problem` | 文本 | 问题是什么，Lighthouse 的英文原话。 | `compact` | 有 |
| `failed_audits[].score` | 整数 | 这一项的得分，0 到 100。 | `compact` | 有 |
| `failed_audits[].detail` | 文本 | 具体数字，如能省多少流量；没有为 null。 | `compact` | 有 |
| `lighthouse_version` | 文本 | Lighthouse 版本。 | `standard` | 有 |
| `tested_at` | 时间 | 测试时间。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 2.8 KB、`standard` 2.9 KB、`full` 2.9 KB（按 2026-12-26 13:48 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0100，每次调用收一次 |
| 对象不存在（404） | 不收费 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0100 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-01 06:16 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

返回 404 `not_found`，不收费。`reason` 写明是哪一种：`not_found`（不存在）或 `private_or_deleted`（私密或已删除）。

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
| 404 | `not_found` | 对象不存在、私密或已删除 | 未扣费 | 不能 |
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
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"web.pages.speed.get","params":{"url":"https://example.org/"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/web/pages/speed/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.01" \
  -d "{\"quote_ref\":\"$QUOTE_REF\"}" | jq -r .data.job_id)

# 3. Read the job every 5 seconds until it is done
while :; do
  JOB=$(curl -s "https://api.dataxapi.com/v1/jobs/$JOB_ID" \
    -H "Authorization: Bearer $DATAXAPI_API_KEY")
  case $(printf '%s' "$JOB" | jq -r .data.status) in queued|running) sleep 5 ;; *) break ;; esac
done

# 4. Read the result by the item's request_id: it is in data.item
REQUEST_ID=$(printf '%s' "$JOB" | jq -r '.data.items[0].request_id')
curl "https://api.dataxapi.com/v1/calls/$REQUEST_ID/result" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "web.pages.speed.get", "params": {"url": "https://example.org/"}}],
                  options={"max_price": "0.01"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "web.pages.speed.get", params: { url: "https://example.org/" } }], { maxPrice: "0.01" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### 命令行

```bash
dataxapi call web.pages.speed.get url=https://example.org/ --max-price 0.01 --yes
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `web.pages.speed.get`。

## 返回

### 200

取自 2026-12-26 13:48 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 3.2 KB（精简 3.1 KB，完整 3.2 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "c19ffba9-1640-4ea0-8d55-a911f39e839d",
  "data": {
    "item": {
      "url": "https://example.org/",
      "final_url": "https://example.org/",
      "device": "mobile",
      "performance_score": 88,
      "seo_score": 92,
      "accessibility_score": 76,
      "best_practices_score": 100,
      "lcp_ms": 3611,
      "cls": 0.027,
      "tbt_ms": 9,
      "fcp_ms": 2132,
      "speed_index_ms": 2132,
      "interactive_ms": 3611,
      "server_response_ms": 13,
      "page_weight_bytes": 543453,
      "failed_audits": [
        {
          "audit": "cache-insight",
          "category": "performance",
          "problem": "Use efficient cache lifetimes",
          "score": 0,
          "detail": "Est savings of 94 KiB"
        },
        {
          "audit": "font-display-insight",
          "category": "performance",
          "problem": "Font display",
          "score": 50,
          "detail": "Est savings of 20 ms"
        },
        // … 另有 15 条
      ],
      "lighthouse_version": "13.4.0",
      "tested_at": "2026-12-26T13:48:32.081Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.speed.get",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.01",
      "currency": "USD",
      "balance_after": "9.99"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "be2b151d-4c87-41d3-a708-5929731d0d3c",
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
  "request_id": "54e5ee78-2d90-4555-9ff3-b4eaca3c0f4c",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.01",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.01). Top up at top_up_url: $10 at least, about 1,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.01）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "efcbd997-c53c-44e2-be36-9e1e01a7202e",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": false,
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
  "request_id": "4e67b5bd-fe91-4895-b584-2ff74e28cfb5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/web/pages/speed/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `web.pages.speed.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/web/pages/speed/get.md，然后帮我用 DataXAPI 的接口 web.pages.speed.get（网页速度与 Lighthouse 体检）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Fspeed%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.speed.get%EF%BC%88%E7%BD%91%E9%A1%B5%E9%80%9F%E5%BA%A6%E4%B8%8E%20Lighthouse%20%E4%BD%93%E6%A3%80%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Fspeed%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.speed.get%EF%BC%88%E7%BD%91%E9%A1%B5%E9%80%9F%E5%BA%A6%E4%B8%8E%20Lighthouse%20%E4%BD%93%E6%A3%80%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)

网页的接口：[网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get/)、[网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get/)、[整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list/)、[网站链接发现](https://dataxapi.com/zh/apis/web/urls/list/)、[全网搜索](https://dataxapi.com/zh/apis/web/results/search/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get/)、[批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list/)、[按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list/)

相关：[网页的全部接口](https://dataxapi.com/zh/apis/web/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[网页速度与 Lighthouse 体检对象的字段](https://dataxapi.com/zh/docs/objects/page_speed/)

## 常见问题

### 网页速度与 Lighthouse 体检 API 多少钱？

$0.0100 一次。单次最高扣费 $0.0100。

### 什么情况下不收费？

出错、超时、对象不存在都不收费。

### 对象不存在会怎样？

返回 404 not_found，不收费。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/web/pages/speed/get/)
