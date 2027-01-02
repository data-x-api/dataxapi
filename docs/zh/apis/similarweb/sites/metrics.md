# Similarweb 网站流量估算 API

用域名查一个网站的月访问量和近三个月走势、访客国家分布、全球排名、跳出率、停留时间，以及搜索、社交、AI 等渠道各占多少。每次取一个对象；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/similarweb/sites/metrics`
- 编号：`similarweb.sites.metrics`
- 也叫：网站流量、网站月访问量、网站访问量趋势、网站访客来自哪些国家
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个站点访问估算对象
- 返回站点访问估算，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=similarweb.sites.metrics&params=%7B%22domain%22%3A%22example.org%22%7D)
- 英文名：[Similarweb website traffic API](https://dataxapi.com/apis/similarweb/sites/metrics/)

## 能拿到什么

2026-12-17 23:39 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| snapshot | 2026-11-01 |
| monthly_visits | 10,411,768 |
| direct_share | 32.9% |
| organic_search_share | 50.3% |
| paid_search_share | 0.0% |
| referral_share | 6.0% |
| global_rank | 5,762 |
| bounce_rate | 45.4% |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | 文本 | 是 | 只填网站的域名，如 example.com，不带 https:// 和路径。数据是整个网站的估算，不能查单篇文章或单个网址。示例：`example.org`。 |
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

`data.item` 是一个站点访问估算对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `domain` | 文本 | 网站域名。 | `compact` | 有 |
| `snapshot` | 时间 | 统计月份。 | `compact` | 有 |
| `monthly_visits` | 数字 | 月访问量估算。 | `compact` | 有 |
| `direct_share` | 数字 | 直接访问占比（0 到 1）。 | `standard` | 有 |
| `organic_search_share` | 数字 | 自然搜索占比（0 到 1）。 | `standard` | 有 |
| `paid_search_share` | 数字 | 付费搜索占比（0 到 1）。 | `standard` | 有 |
| `referral_share` | 数字 | 引荐访问占比（0 到 1）。 | `standard` | 有 |
| `global_rank` | 整数 | 全球排名。 | `compact` | 有 |
| `bounce_rate` | 数字 | 跳出率（0 到 1）。 | `compact` | 有 |
| `pages_per_visit` | 数字 | 每次访问页数。 | `compact` | 有 |
| `visit_seconds` | 数字 | 平均访问秒数。 | `compact` | 有 |
| `visits_history` | 对象列表 | 近几个月的月访问量估算，从早到晚，通常是最近三个月。 | `compact` | 有 |
| `visits_history[].month` | 文本 | 年月，如 2026-11。 | `compact` | 有 |
| `visits_history[].visits` | 数字 | 当月访问量估算。 | `compact` | 有 |
| `top_countries` | 对象列表 | 访客最多的国家或地区，从多到少，最多五个。 | `compact` | 有 |
| `top_countries[].country` | 文本 | 国家或地区的英文名。 | `compact` | 有 |
| `top_countries[].code` | 文本 | 两位大写国家或地区代码。 | `compact` | 有 |
| `top_countries[].share` | 数字 | 占全部访问的比例（0 到 1）。 | `compact` | 有 |
| `country_code` | 文本 | 主要国家或地区的两位代码，country_rank 是在这里的排名。 | `compact` | 有 |
| `country_rank` | 整数 | 在主要国家或地区的排名。 | `compact` | 有 |
| `category` | 文本 | 网站分类，英文，大类和小类用斜杠隔开。 | `compact` | 有 |
| `category_rank` | 整数 | 在所属分类里的排名。 | `compact` | 有 |
| `organic_social_share` | 数字 | 自然社交媒体占比（0 到 1）。 | `standard` | 有 |
| `paid_social_share` | 数字 | 付费社交媒体占比（0 到 1）。 | `standard` | 有 |
| `display_ads_share` | 数字 | 展示广告占比（0 到 1）。 | `standard` | 有 |
| `email_share` | 数字 | 邮件占比（0 到 1）。 | `standard` | 有 |
| `affiliate_share` | 数字 | 联盟推广占比（0 到 1）。 | `standard` | 有 |
| `gen_ai_share` | 数字 | AI 聊天工具带来的占比（0 到 1）。 | `standard` | 有 |
| `top_keywords` | 对象列表 | 带来流量最多的搜索词，最多五个。 | `standard` | 有 |
| `top_keywords[].keyword` | 文本 | 搜索词。 | `standard` | 有 |
| `top_keywords[].volume` | 整数 | 搜索量估算。 | `standard` | 有 |
| `top_keywords[].cpc_usd` | 数字 | 每次点击费用（美元）。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 821 B、`standard` 1.5 KB、`full` 1.5 KB（按 2026-12-17 23:39 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
curl -G "https://api.dataxapi.com/v1/similarweb/sites/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.similarweb.sites.metrics(domain="example.org")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.similarweb.sites.metrics({ domain: "example.org" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call similarweb.sites.metrics domain=example.org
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `similarweb.sites.metrics`。

## 返回

### 200

取自 2026-12-17 23:39 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 1.8 KB（精简 1.1 KB，完整 1.8 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "08701e37-5cce-4f02-921f-610e79cefc27",
  "data": {
    "item": {
      "domain": "example.org",
      "snapshot": "2026-11-01T00:00:00.000Z",
      "monthly_visits": 10411768,
      "direct_share": 0.3288004864966133,
      "organic_search_share": 0.503302666580568,
      "paid_search_share": 0.00007051531352093819,
      "referral_share": 0.059661099206978235,
      "global_rank": 5762,
      "bounce_rate": 0.45444815795485766,
      "pages_per_visit": 2.7881309558618184,
      "visit_seconds": 137.6975695044914,
      "visits_history": [
        { "month": "2026-09", "visits": 10535583 },
        { "month": "2026-10", "visits": 11209673 },
        // … 另有 1 条
      ],
      "top_countries": [
        {
          "country": "United States",
          "code": "US",
          "share": 0.16783162465651272
        },
        {
          "country": "United Kingdom",
          "code": "GB",
          "share": 0.11427232019343711
        },
        // … 另有 3 条
      ],
      "country_code": "US",
      "country_rank": 7517,
      "category": "computers_electronics_and_technology/programming_and_developer_software",
      "category_rank": 173,
      "organic_social_share": 0.036365666667312585,
      "paid_social_share": 0.00011363208118959846,
      "display_ads_share": 0.0005215106524874367,
      "email_share": 0.003335523818985849,
      "affiliate_share": 0.000004606046345425813,
      "gen_ai_share": 0.06782429313599832,
      "top_keywords": [
        { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
        { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
        // … 另有 3 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:35.000Z",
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

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "e765b03f-c91b-4077-89ba-c5047580f672",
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
  "request_id": "b2da6e12-1a41-4758-a5ce-bb206acd28f7",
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

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "067b135c-4f45-45bb-8ffa-991a6ac2c4c8",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.002",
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
  "request_id": "7e611cdb-288e-4b89-8e76-1c45245f842a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/similarweb/sites/metrics.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `similarweb.sites.metrics`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/similarweb/sites/metrics.md，然后帮我用 DataXAPI 的接口 similarweb.sites.metrics（Similarweb 网站流量估算）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fsimilarweb%2Fsites%2Fmetrics.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20similarweb.sites.metrics%EF%BC%88Similarweb%20%E7%BD%91%E7%AB%99%E6%B5%81%E9%87%8F%E4%BC%B0%E7%AE%97%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fsimilarweb%2Fsites%2Fmetrics.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20similarweb.sites.metrics%EF%BC%88Similarweb%20%E7%BD%91%E7%AB%99%E6%B5%81%E9%87%8F%E4%BC%B0%E7%AE%97%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/)、[Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/)、[Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)

Similarweb的接口：[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/)、[Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/)

怎么做和常见问题：[SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call/)、[查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api/)

相关：[Similarweb的全部接口](https://dataxapi.com/zh/apis/similarweb/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[站点访问估算对象的字段](https://dataxapi.com/zh/docs/objects/site_traffic/)

## 常见问题

### Similarweb 网站流量估算 API 多少钱？

$0.0020 一次。单次最高扣费 $0.0020。

### 什么情况下不收费？

出错和超时不收费。

### 对象不存在会怎样？

返回 404 not_found。报错里的 charged 和 amount 写明这次扣了多少。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)
