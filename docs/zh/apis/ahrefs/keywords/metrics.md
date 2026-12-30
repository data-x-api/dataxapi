# Ahrefs 关键词难度与搜索量 API

查你输入的这一个词在 Ahrefs 的准确数字：难度分（0 到 100）、月搜索量、每次点击出价，以及排进前 10 大约要多少个网站的外链。要扩展相关词，用 ahrefs.keywords.related；通常要 12 到 29 秒，只要搜索量、想快点，用 semrush.keywords.metrics。每次取一个对象；$0.0080 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/ahrefs/keywords/metrics`
- 编号：`ahrefs.keywords.metrics`
- 也叫：Ahrefs 关键词难度、Ahrefs 关键词 KD 值、Ahrefs 搜索量
- 价格：$0.0080 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个关键词数据对象
- 返回关键词数据，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=ahrefs.keywords.metrics&params=%7B%22keyword%22%3A%22ceramic+mug%22%7D)
- 英文名：[Ahrefs keyword difficulty and volume API](https://dataxapi.com/apis/ahrefs/keywords/metrics/)

## 能拿到什么

2026-12-26 07:32 UTC 录下的真实返回，这里是前 5 行。

| 字段 | 值 |
| --- | --- |
| volume | 300,000 |
| difficulty | 79 |
| cpc_usd | 5.06 |
| referring_domains_needed | 329 |
| updated_at | 2026-12-24 21:15 UTC |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | 文本 | 是 | 一次查一个词。示例：`ceramic mug`。 |
| `region` | 文本 |  | 两位大写国家代码，默认 US；支持 94 个国家和地区，没有中国大陆。示例：`GB`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个关键词数据对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `region` | 文本 | 数据是哪个国家或地区的，两位大写代码。 | `compact` | 有 |
| `volume` | 整数 | 月搜索量。 | `compact` | 有 |
| `difficulty` | 整数 | 排进自然结果前 10 的难度，0 到 100，越大越难。 | `compact` | 有 |
| `cpc_usd` | 数字 | 搜索广告每次点击的平均出价，美元。 | `compact` | 有 |
| `referring_domains_needed` | 整数 | 要排进前 10，大约需要多少个不同网站的外链。 | `compact` | 有 |
| `referring_domains_median` | 整数 | 现在排在前面的网页，外链来源网站数的中位数。 | `compact` | 这个接口不提供 |
| `competition` | 数字 | 投这个词的广告竞争程度，0 到 1。 | `compact` | 这个接口不提供 |
| `competition_level` | 文本 | 投这个词的广告竞争程度：low 低、medium 中、high 高。取值：`low`、`medium`、`high`。 | `compact` | 这个接口不提供 |
| `bid_low_usd` | 数字 | 排在搜索结果上方的广告，出价的低位，美元。 | `standard` | 这个接口不提供 |
| `bid_high_usd` | 数字 | 排在搜索结果上方的广告，出价的高位，美元。 | `standard` | 这个接口不提供 |
| `monthly` | 对象列表 | 最近 12 个月每月的搜索量，早的在前。 | `standard` | 这个接口不提供 |
| `monthly[].month` | 文本 | 年月，如 2026-11。 | `standard` | 这个接口不提供 |
| `monthly[].volume` | 整数 | 这个月的搜索量。 | `standard` | 这个接口不提供 |
| `intents` | 文本列表 | 搜索意图：informational 查资料、navigational 找网站、commercial 比较选购、transactional 要下单。取值：`informational`、`navigational`、`commercial`、`transactional`。 | `compact` | 这个接口不提供 |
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

每条数据的典型体积：`compact` 157 B、`standard` 157 B、`full` 157 B（按 2026-12-26 07:32 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0080，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0080 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-30 06:16 UTC，按价目版本 196，2026-12-29 21:33 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/ahrefs/keywords/metrics" \
  --data-urlencode "keyword=ceramic mug" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.ahrefs.keywords.metrics(keyword="ceramic mug")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.ahrefs.keywords.metrics({ keyword: "ceramic mug" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call ahrefs.keywords.metrics 'keyword=ceramic mug'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `ahrefs.keywords.metrics`。

## 返回

### 200

取自 2026-12-26 07:32 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 735 B（精简 735 B，完整 735 B）。

```jsonc
{
  "code": "ok",
  "request_id": "f7f79a46-f177-49e8-be28-b282261c9f31",
  "data": {
    "item": {
      "keyword": "ceramic mug",
      "region": "US",
      "volume": 300000,
      "difficulty": 79,
      "cpc_usd": 5.06,
      "referring_domains_needed": 329,
      "updated_at": "2026-12-24T21:15:34.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "ahrefs.keywords.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:32:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "referring_domains_median": "capability",
      "competition": "capability",
      "intents": "capability",
      "related_keywords": "capability",
      "questions": "capability",
      "competition_level": "capability",
      "bid_low_usd": "capability",
      "bid_high_usd": "capability",
      "monthly": "capability"
    },
    "billing": {
      "amount": "0.008",
      "currency": "USD",
      "balance_after": "9.992"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "981490c1-3fd7-4505-92ff-27053afecdaf",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "17edbd22-589c-4557-97df-f6a9a8a7bc10",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.008",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.008). Top up at top_up_url: $10 at least, about 1,250 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.008）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,250 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "529718e4-64fe-4734-aba7-3544206f8495",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.008",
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
  "request_id": "98aeb60e-d842-4b1e-9052-5577dcdc8f5f",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/ahrefs/keywords/metrics.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `ahrefs.keywords.metrics`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md，然后帮我用 DataXAPI 的接口 ahrefs.keywords.metrics（Ahrefs 关键词难度与搜索量）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fahrefs%2Fkeywords%2Fmetrics.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20ahrefs.keywords.metrics%EF%BC%88Ahrefs%20%E5%85%B3%E9%94%AE%E8%AF%8D%E9%9A%BE%E5%BA%A6%E4%B8%8E%E6%90%9C%E7%B4%A2%E9%87%8F%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fahrefs%2Fkeywords%2Fmetrics.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20ahrefs.keywords.metrics%EF%BC%88Ahrefs%20%E5%85%B3%E9%94%AE%E8%AF%8D%E9%9A%BE%E5%BA%A6%E4%B8%8E%E6%90%9C%E7%B4%A2%E9%87%8F%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/)、[Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/)、[Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/)

Ahrefs的接口：[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)

怎么做和常见问题：[SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call/)

相关：[Ahrefs的全部接口](https://dataxapi.com/zh/apis/ahrefs/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[关键词数据对象的字段](https://dataxapi.com/zh/docs/objects/keyword_metrics/)

## 常见问题

### Ahrefs 关键词难度与搜索量 API 多少钱？

$0.0080 一次。单次最高扣费 $0.0080。

### 什么情况下不收费？

出错和超时不收费。

### 对象不存在会怎样？

返回 404 not_found。报错里的 charged 和 amount 写明这次扣了多少。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

### 和 Ahrefs 关键词拓展（ahrefs.keywords.related）有什么区别？

这个接口查你输入的那一个词，给准确数字：月搜索量、0 到 100 的难度分、每次点击出价，以及排进前 10 大约要多少个网站的外链。ahrefs.keywords.related 用来找更多词，一次最多 40 个相关词，搜索量是区间，难度是简单、中等、困难这样的档次。先拓词，再用这个接口逐个查准数。

### 一次能查几个词？

一次一个，每次 $0.0080。查一批就同时发多个请求。

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)
