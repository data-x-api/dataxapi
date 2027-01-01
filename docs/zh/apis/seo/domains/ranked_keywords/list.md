# 网站排名关键词 API

用域名查它在 Google（默认美国，可换国家和语言）有排名的关键词：名次、月搜索量、难度、估算流量和落地页，带来流量最多的排在最前，一页最多 100 个。每次最多 100 条；$0.0650 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/seo/domains/ranked_keywords/list`
- 编号：`seo.domains.ranked_keywords.list`
- 也叫：网站排名词
- 价格：$0.0650 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 100 条, 一页，带翻下一页的游标
- 返回自然排名词，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=seo.domains.ranked_keywords.list&params=%7B%22domain%22%3A%22example.org%22%7D)
- 英文名：[Keywords a site ranks for API](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/)

## 能拿到什么

2026-12-26 14:40 UTC 录下的真实返回，这里是前 7 行。

| 字段 | 值 |
| --- | --- |
| rank | 1 |
| absolute_rank | 2 |
| volume | 550,000 |
| difficulty | 0 |
| intent | informational |
| traffic | 301,515.91 |
| updated_at | 2026-11-20 17:54 UTC |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | 文本 | 是 | 网站的域名，如 example.com。示例：`example.org`。 |
| `region` | 文本 |  | 两位大写国家代码，默认 US；支持 94 个国家和地区。Google 没有中国大陆的数据，不能填 CN。示例：`GB`。 |
| `lang` | 文本 |  | 两位小写语言代码，要是这个国家有的语言；不填按该国的主要语言，美国是 en。示例：`en`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 100 向上取整翻页，最多 1 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

同一组词，连续几天查排名要多少钱

输入 query=coffee grinder、region=US、lang=en。设备固定为默认一组，不传 device。每天同一时区从首页开始，有游标再取第二页。保留页码和 position，按自然结果中目标域名首次出现的顺序比较，未见就记观察范围。搜索调用次数、关键词月搜索量和网站月访问量分开记。AI 概览用 prompt 和 country，no_answer 也是一次有效回答。可选项按整个期间另填，填 0 跳过。

仅查网站流量 · https://github.com/data-x-api/seo-research-skills/blob/main/skills/bulk-website-traffic/scripts/site_traffic.py

Google 搜索结果 (google_search.results.search) · 关键词数 × 地区数 × 设备组（固定 1） × 页深（1–2） × 天数 · $0.0009/页 · 空页预算 $0.0009 · 单次上限 $0.0009

可选 · Google AI 概览（AI Overviews） (google_search.ai_overviews.get) · AI 概览次数 · $0.00192/次 · 单次上限 $0.00192

可选 · 网站排名关键词 (seo.domains.ranked_keywords.list) · 域名关键词页数 · $0.065/页 · 空页预算 $0.065 · 单次上限 $0.065

可选 · 网站或网址的外链明细 (seo.backlinks.list) · 外链查询次数 · $0.05/次 · 空页预算 $0.05 · 单次上限 $0.05

可选 · Similarweb 网站流量估算 (similarweb.sites.metrics) · 网站流量查询次数 · $0.002/次 · 查无预算 $0.002 · 单次上限 $0.002

按默认数量，整单估算 $0.0009，预算上限 $0.0009。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

## 返回字段

`data.items` 是自然排名词对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `url` | 链接 | 排名页面。 | `compact` | 有 |
| `rank` | 整数 | 自然排名。 | `compact` | 有 |
| `absolute_rank` | 整数 | 含其他结果的总排名。 | `compact` | 有 |
| `volume` | 整数 | 搜索量估算。 | `compact` | 有 |
| `difficulty` | 数字 | 关键词难度。 | `compact` | 有 |
| `intent` | 文本 | 搜索意图：informational 查资料、navigational 找网站、commercial 比较选购、transactional 要下单。 | `compact` | 有 |
| `cpc` | 数字 | Google 广告每次点击的平均出价，美元。 | `compact` | 有 |
| `traffic` | 数字 | 这个词每月给该页面带来的自然访问量估算。 | `compact` | 有 |
| `updated_at` | 时间 | 更新时间。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 247 B、`standard` 247 B、`full` 247 B（按 2026-12-26 14:40 UTC 录下的那次返回量的）。

## 翻页

每页 100 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 1 页，每翻一页按一次调用收费（$0.065），最多 $0.065。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0650，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0650 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-01 06:16 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/seo/domains/ranked_keywords/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.domains.ranked_keywords.list(domain="example.org")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.domains.ranked_keywords.list({ domain: "example.org" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call seo.domains.ranked_keywords.list domain=example.org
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `seo.domains.ranked_keywords.list`。

## 返回

### 200

取自 2026-12-26 14:40 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 24.6 KB（精简 24.6 KB，完整 24.6 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "cd39e206-e6ad-4962-b88f-a8eff4210016",
  "data": {
    "items": [
      {
        "keyword": "outdoors",
        "url": "https://www.dataxapi.com/examples/1896195481040206",
        "rank": 1,
        "absolute_rank": 2,
        "volume": 550000,
        "difficulty": 0,
        "intent": "informational",
        "cpc": null,
        "traffic": 301515.90625,
        "updated_at": "2026-11-20T17:54:10.000Z"
      },
      // … 另有 99 条
    ]
  },
  "page": {
    "next_cursor": "c1.9yP_gjpCSE8UG2QYRHowDLCZgLpxegN3riqh2igy",
    "cursor_expires_at": "2026-12-26T15:40:45.000Z",
    "has_more": true,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.ranked_keywords.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T14:40:45.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.065",
      "currency": "USD",
      "balance_after": "9.935"
    }
  }
}
```

### 空结果

取自 2026-12-26 14:40 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 415 B（精简 415 B，完整 415 B）。

```jsonc
{
  "code": "ok",
  "request_id": "aa59e782-1e31-4329-825f-64051969e4c6",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.ranked_keywords.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T14:40:45.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.065",
      "currency": "USD",
      "balance_after": "9.935"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "680765f7-a7d3-4e89-ac82-b356634064bf",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["domain is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "368e5b19-fb3b-487c-b00c-e7a2bf41ba9d",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.065",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.065). Top up at top_up_url: $10 at least, about 153 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.065）。到 top_up_url 充值：最低 $10，按这次的价格约够 153 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "2b60ab11-c734-4255-8562-fb2464f23356",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `seo.domains.ranked_keywords.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md，然后帮我用 DataXAPI 的接口 seo.domains.ranked_keywords.list（网站排名关键词）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fdomains%2Franked_keywords%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.domains.ranked_keywords.list%EF%BC%88%E7%BD%91%E7%AB%99%E6%8E%92%E5%90%8D%E5%85%B3%E9%94%AE%E8%AF%8D%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseo%2Fdomains%2Franked_keywords%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seo.domains.ranked_keywords.list%EF%BC%88%E7%BD%91%E7%AB%99%E6%8E%92%E5%90%8D%E5%85%B3%E9%94%AE%E8%AF%8D%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/)、[Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/)、[Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)、[Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/)、[Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)

SEO 数据的接口：[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)

怎么做和常见问题：[SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call/)

相关：[SEO 数据的全部接口](https://dataxapi.com/zh/apis/seo/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[自然排名词对象的字段](https://dataxapi.com/zh/docs/objects/ranked_keyword/)

## 常见问题

### 网站排名关键词 API 多少钱？

$0.0650 一次。单次最高扣费 $0.0650。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 100 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 1 页，每翻一页按一次调用收费（$0.065），最多 $0.065。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

目标不存在时也可能返回空列表。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)
