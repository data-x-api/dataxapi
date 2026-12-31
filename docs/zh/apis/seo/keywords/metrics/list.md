# 批量关键词搜索量与难度 API

一次查最多 100 个词在 Google 的准确数字：月搜索量、难度（0 到 100）、每次点击出价、搜索意图和最近 12 个月的走势，可选 94 个国家和地区。1 个词和 100 个词同价，攒够一批再查；只查一个词用 semrush.keywords.metrics。每次最多 100 条；$0.0450 一次。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/seo/keywords/metrics/list`
- 编号：`seo.keywords.metrics.list`
- 也叫：批量查关键词难度、批量查搜索量、关键词搜索量和难度
- 价格：$0.0450 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 100 条, 一次给全，不翻页
- 返回关键词数据，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=seo.keywords.metrics.list&params=%7B%22keywords%22%3A%5B%22coffee+grinder%22%2C%22espresso+machine%22%5D%7D)
- 英文名：[Bulk keyword volume and difficulty API](https://dataxapi.com/apis/seo/keywords/metrics/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-26 09:22 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 关键词 | weekend hiking |
| 数据是哪个国家或地区的 | US |
| 月搜索量 | 12,100 |
| 排进自然结果前 10 的难度 | 6 |
| 搜索广告每次点击的平均出价 | 1.27 |
| 投这个词的广告竞争程度 | high |
| 排在搜索结果上方的广告 | 0.15 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keywords` | 文本列表 | 是 | 最多 100 个词，每个最多 80 个字符、10 个单词。示例：`["coffee grinder","espresso machine"]`。 |
| `region` | 文本 |  | 两位大写国家代码，默认 US；支持 94 个国家和地区。Google 没有中国大陆的数据，不能填 CN。示例：`GB`。 |
| `lang` | 文本 |  | 两位小写语言代码，要是这个国家有的语言；不填按该国的主要语言，美国是 en。示例：`en`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

## 返回字段

`data.items` 是关键词数据对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `region` | 文本 | 数据是哪个国家或地区的，两位大写代码。 | `compact` | 有 |
| `volume` | 整数 | 月搜索量。 | `compact` | 有 |
| `difficulty` | 整数 | 排进自然结果前 10 的难度，0 到 100，越大越难。 | `compact` | 有 |
| `cpc_usd` | 数字 | 搜索广告每次点击的平均出价，美元。 | `compact` | 有 |
| `referring_domains_needed` | 整数 | 要排进前 10，大约需要多少个不同网站的外链。 | `compact` | 这个接口不提供 |
| `referring_domains_median` | 整数 | 现在排在前面的网页，外链来源网站数的中位数。 | `compact` | 这个接口不提供 |
| `competition` | 数字 | 投这个词的广告竞争程度，0 到 1。 | `compact` | 这个接口不提供 |
| `competition_level` | 文本 | 投这个词的广告竞争程度：low 低、medium 中、high 高。取值：`low`、`medium`、`high`。 | `compact` | 有 |
| `bid_low_usd` | 数字 | 排在搜索结果上方的广告，出价的低位，美元。 | `standard` | 有 |
| `bid_high_usd` | 数字 | 排在搜索结果上方的广告，出价的高位，美元。 | `standard` | 有 |
| `monthly` | 对象列表 | 最近 12 个月每月的搜索量，早的在前。 | `standard` | 有 |
| `monthly[].month` | 文本 | 年月，如 2026-11。 | `standard` | 有 |
| `monthly[].volume` | 整数 | 这个月的搜索量。 | `standard` | 有 |
| `intents` | 文本列表 | 搜索意图：informational 查资料、navigational 找网站、commercial 比较选购、transactional 要下单。取值：`informational`、`navigational`、`commercial`、`transactional`。 | `compact` | 有 |
| `related_keywords` | 对象列表 | 相关词，最多 30 个，搜索量高的在前。 | `compact` | 这个接口不提供 |
| `related_keywords[].keyword` | 文本 | 关键词。 | `compact` | 这个接口不提供 |
| `related_keywords[].volume` | 整数 | 月搜索量。 | `compact` | 这个接口不提供 |
| `related_keywords[].difficulty` | 整数 | 难度，0 到 100；没有数据时为 null。 | `compact` | 这个接口不提供 |
| `questions` | 对象列表 | 大家用问句怎么搜，最多 30 个，搜索量高的在前。 | `compact` | 这个接口不提供 |
| `questions[].keyword` | 文本 | 关键词。 | `compact` | 这个接口不提供 |
| `questions[].volume` | 整数 | 月搜索量。 | `compact` | 这个接口不提供 |
| `questions[].difficulty` | 整数 | 难度，0 到 100；没有数据时为 null。 | `compact` | 这个接口不提供 |
| `updated_at` | 时间 | 数据更新时间。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 191 B、`standard` 659 B、`full` 659 B（按 2026-12-26 09:22 UTC 录下的那次返回量的）。

## 翻页

每页 100 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0450，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0450 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

没有数据的词不出现在结果里；词一律按小写返回。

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
curl "https://api.dataxapi.com/v1/seo/keywords/metrics/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["coffee grinder","espresso machine"]}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.keywords.metrics.list(keywords=["coffee grinder", "espresso machine"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.keywords.metrics.list({ keywords: ["coffee grinder", "espresso machine"] });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call seo.keywords.metrics.list 'keywords=coffee grinder,espresso machine'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `seo.keywords.metrics.list`。

## 返回

### 200

取自 2026-12-26 09:22 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 4.4 KB（精简 1.7 KB，完整 4.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "eb4d00d0-c8bf-48e8-8434-eacbd7c16b61",
  "data": {
    "items": [
      {
        "keyword": "weekend hiking",
        "region": "US",
        "volume": 12100,
        "difficulty": 6,
        "cpc_usd": 1.27,
        "competition_level": "high",
        "bid_low_usd": 0.15,
        "bid_high_usd": 1.48,
        "monthly": [
          { "month": "2025-12", "volume": 6600 },
          { "month": "2026-01", "volume": 6600 },
          // … 另有 10 条
        ],
        "intents": ["commercial"],
        "updated_at": "2026-12-15T09:02:07.000Z"
      },
      // … 另有 5 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 6
  },
  "warnings": [],
  "meta": {
    "capability": "seo.keywords.metrics.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T09:22:35.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "referring_domains_needed": "capability",
      "referring_domains_median": "capability",
      "competition": "capability",
      "related_keywords": "capability",
      "questions": "capability"
    },
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### 空结果

取自 2026-12-26 09:22 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 571 B（精简 571 B，完整 571 B）。

```jsonc
{
  "code": "ok",
  "request_id": "713372ee-fefc-4897-8b37-a5dbf2e4e3f8",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "seo.keywords.metrics.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T09:22:15.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "referring_domains_needed": "capability",
      "referring_domains_median": "capability",
      "competition": "capability",
      "related_keywords": "capability",
      "questions": "capability"
    },
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "0fa820d3-f735-47ea-b802-6fbf0c2d72aa",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keywords is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "42cc395d-4c38-42fa-9b52-5e8006e43dee",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.045",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.045). Top up at top_up_url: $10 at least, about 222 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.045）。到 top_up_url 充值：最低 $10，按这次的价格约够 222 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "8994aa41-7c5c-4f7f-bf2c-d1d32ddf5728",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/seo/keywords/metrics/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `seo.keywords.metrics.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md，然后帮我用 DataXAPI 的接口 seo.keywords.metrics.list（批量关键词搜索量与难度）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fkeywords%2Fmetrics%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.keywords.metrics.list%EF%BC%88%E6%89%B9%E9%87%8F%E5%85%B3%E9%94%AE%E8%AF%8D%E6%90%9C%E7%B4%A2%E9%87%8F%E4%B8%8E%E9%9A%BE%E5%BA%A6%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fkeywords%2Fmetrics%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.keywords.metrics.list%EF%BC%88%E6%89%B9%E9%87%8F%E5%85%B3%E9%94%AE%E8%AF%8D%E6%90%9C%E7%B4%A2%E9%87%8F%E4%B8%8E%E9%9A%BE%E5%BA%A6%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)、[Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/)、[Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/)、[Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/)

SEO 数据的接口：[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)

怎么做和常见问题：[SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call/)

相关：[SEO 数据的全部接口](https://dataxapi.com/zh/apis/seo/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[关键词数据对象的字段](https://dataxapi.com/zh/docs/objects/keyword_metrics/)

## 常见问题

### 批量关键词搜索量与难度 API 多少钱？

$0.0450 一次。单次最高扣费 $0.0450。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 100 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

### 对象不存在会怎样？

没有数据的词不出现在结果里；词一律按小写返回。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)
