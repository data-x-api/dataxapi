# 两个网站的关键词对比 API

填你的网站和一个对手的网站，查对手在 Google 有排名、你没有的关键词，或两边都有排名的关键词：最多 100 个，给对手带来流量最多的排在最前，带搜索量、难度、点击出价、搜索意图、两边的排名和网页。每次最多 100 条；$0.0350 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/seo/domains/keyword_gap/list`
- 编号：`seo.domains.keyword_gap.list`
- 也叫：关键词差距、竞争对手关键词、对手有我没有的关键词、两个网站关键词对比、竞品关键词
- 价格：$0.0350 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 100 条, 一次给全，不翻页
- 返回两站对比的关键词，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=seo.domains.keyword_gap.list&params=%7B%22domain%22%3A%22example.org%22%2C%22competitor%22%3A%22example.net%22%7D)
- 英文名：[Keyword gap between two sites API](https://dataxapi.com/apis/seo/domains/keyword_gap/list/)

## 能拿到什么

2026-12-26 14:40 UTC 录下的真实返回，这里是前 6 行。

| 字段 | 值 |
| --- | --- |
| volume | 2,900 |
| difficulty | 0 |
| competition_level | low |
| intent | informational |
| competitor_position | 2 |
| competitor_traffic | 377.2 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | 文本 | 是 | 你自己的网站，填主域名，如 example.com。示例：`example.org`。 |
| `competitor` | 文本 | 是 | 对手的网站，填主域名，不能和 domain 相同。示例：`example.net`。 |
| `filter` | 文本 |  | competitor_only 是对手有排名、你没有的词；shared 是两边都有排名的词。取值：`competitor_only`（默认）、`shared`。示例：`shared`。 |
| `region` | 文本 |  | 两位大写国家代码，默认 US；支持 94 个国家和地区。Google 没有中国大陆的数据，不能填 CN。示例：`GB`。 |
| `lang` | 文本 |  | 两位小写语言代码，要是这个国家有的语言；不填按该国的主要语言，美国是 en。示例：`en`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是两站对比的关键词对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `region` | 文本 | 数据是哪个国家或地区的，两位大写代码。 | `compact` | 有 |
| `volume` | 整数 | 月搜索量。 | `compact` | 有 |
| `difficulty` | 整数 | 排进自然结果前 10 的难度，0 到 100，越大越难。 | `compact` | 有 |
| `cpc_usd` | 数字 | 搜索广告每次点击的平均出价，美元。 | `compact` | 有 |
| `competition_level` | 文本 | 投这个词的广告竞争程度：low 低、medium 中、high 高。取值：`low`、`medium`、`high`。 | `compact` | 有 |
| `intent` | 文本 | 搜索意图：informational 查资料、navigational 找网站、commercial 比较选购、transactional 要下单。取值：`informational`、`navigational`、`commercial`、`transactional`。 | `compact` | 有 |
| `competitor_position` | 整数 | 对手（competitor）的自然排名。 | `compact` | 有 |
| `competitor_url` | 链接 | 对手排名的是哪个网页。 | `compact` | 有 |
| `competitor_traffic` | 数字 | 估算这个词每月给对手带来多少访问。 | `compact` | 有 |
| `domain_position` | 整数 | 你的网站（domain）的自然排名；对手有你没有的词为 null。 | `compact` | 有 |
| `domain_url` | 链接 | 你的网站排名的是哪个网页；没有排名为 null。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 312 B、`standard` 312 B、`full` 312 B（按 2026-12-26 14:40 UTC 录下的那次返回量的）。

## 翻页

每页 100 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0350，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0350 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/seo/domains/keyword_gap/list" \
  --data-urlencode "domain=example.org" \
  --data-urlencode "competitor=example.net" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.domains.keyword_gap.list(domain="example.org", competitor="example.net")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.domains.keyword_gap.list({ domain: "example.org", competitor: "example.net" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call seo.domains.keyword_gap.list domain=example.org competitor=example.net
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `seo.domains.keyword_gap.list`。

## 返回

### 200

取自 2026-12-26 14:40 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 30.9 KB（精简 30.9 KB，完整 30.9 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "52c3998d-4698-4356-9d16-50d79dc1d27b",
  "data": {
    "items": [
      {
        "keyword": "website templates",
        "region": "US",
        "volume": 2900,
        "difficulty": 0,
        "cpc_usd": null,
        "competition_level": "low",
        "intent": "informational",
        "competitor_position": 2,
        "competitor_url": "https://example.net/guides",
        "competitor_traffic": 377.19775390625,
        "domain_position": null,
        "domain_url": null
      },
      // … 另有 99 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.keyword_gap.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T14:40:45.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
    }
  }
}
```

### 空结果

取自 2026-12-26 14:40 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 411 B（精简 411 B，完整 411 B）。

```jsonc
{
  "code": "ok",
  "request_id": "96c06562-9700-46e0-bd35-cc2f545e5a9f",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.keyword_gap.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T14:40:45.000Z",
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
  "request_id": "a6c9857d-cfc9-49cb-a5dc-ce41a6e8d44c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["domain is required", "competitor is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "b1bd7ff3-cbce-4e9f-922b-167ea72d81b2",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.035",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.035). Top up at top_up_url: $10 at least, about 285 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.035）。到 top_up_url 充值：最低 $10，按这次的价格约够 285 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "b28c7afe-7d8e-4059-bcda-76a374dbce02",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/seo/domains/keyword_gap/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `seo.domains.keyword_gap.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list.md，然后帮我用 DataXAPI 的接口 seo.domains.keyword_gap.list（两个网站的关键词对比）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fdomains%2Fkeyword_gap%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.domains.keyword_gap.list%EF%BC%88%E4%B8%A4%E4%B8%AA%E7%BD%91%E7%AB%99%E7%9A%84%E5%85%B3%E9%94%AE%E8%AF%8D%E5%AF%B9%E6%AF%94%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fdomains%2Fkeyword_gap%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.domains.keyword_gap.list%EF%BC%88%E4%B8%A4%E4%B8%AA%E7%BD%91%E7%AB%99%E7%9A%84%E5%85%B3%E9%94%AE%E8%AF%8D%E5%AF%B9%E6%AF%94%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/)、[Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/)、[Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)、[Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/)、[Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)

SEO 数据的接口：[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)

相关：[SEO 数据的全部接口](https://dataxapi.com/zh/apis/seo/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[两站对比的关键词对象的字段](https://dataxapi.com/zh/docs/objects/gap_keyword/)

## 常见问题

### 两个网站的关键词对比 API 多少钱？

$0.0350 一次。单次最高扣费 $0.0350。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 100 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

### 对象不存在会怎样？

目标不存在时也可能返回空列表。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)
