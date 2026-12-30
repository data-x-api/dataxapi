# 网页 SEO 体检 API

给一个网址做 SEO 体检：总分、标题和描述、各级标题、字数、内外链数、加载时间，以及三十多项检查里哪些没过。要体检整个网站，先用 web.urls.list 列出网址，再逐页查。每次取一个对象；$0.0010 一次。出错、超时、对象不存在都不收费。

- 地址：`GET https://api.dataxapi.com/v1/web/pages/audit/get`
- 编号：`web.pages.audit.get`
- 也叫：网站体检、网页体检、SEO 体检、SEO 检查、页面 SEO 检测
- 价格：$0.0010 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个网页 SEO 体检对象
- 返回网页 SEO 体检，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=web.pages.audit.get&params=%7B%22url%22%3A%22https%3A%2F%2Fexample.org%2F%22%7D)
- 英文名：[Page SEO audit API](https://dataxapi.com/apis/web/pages/audit/get/)

## 能拿到什么

2026-12-26 13:48 UTC 录下的真实返回，这里是前 2 行。

| level |
| --- |
| 1 |
| 2 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | 文本 | 是 | 一个公开网页的网址。看的是网页直接返回的 HTML，不运行脚本。示例：`https://example.org/`。长链接：`https://example.org/`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个网页 SEO 体检对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `url` | 链接 | 体检的网址。 | `compact` | 有 |
| `final_url` | 链接 | 网站跳转后的实际地址。 | `compact` | 有 |
| `score` | 数字 | SEO 总分，0 到 100。 | `compact` | 有 |
| `status_code` | 整数 | 网页返回的状态码。 | `compact` | 有 |
| `title` | 文本 | 网页标题。 | `compact` | 有 |
| `title_length` | 整数 | 标题有多少个字符。 | `compact` | 有 |
| `description` | 文本 | 网页描述（meta description），没写为 null。 | `compact` | 有 |
| `description_length` | 整数 | 描述有多少个字符。 | `compact` | 有 |
| `canonical` | 链接 | 规范网址（canonical），没写为 null。 | `compact` | 有 |
| `headings` | 对象列表 | 各级标题。 | `compact` | 有 |
| `headings[].level` | 整数 | 几级标题，1 到 6。 | `compact` | 有 |
| `headings[].texts` | 文本列表 | 这一级的标题文字。 | `compact` | 有 |
| `words` | 整数 | 正文有多少个词；中文没有空格，看 characters 更准。 | `compact` | 有 |
| `characters` | 整数 | 正文有多少个字符。 | `compact` | 有 |
| `internal_links` | 整数 | 站内链接数。 | `compact` | 有 |
| `external_links` | 整数 | 站外链接数。 | `compact` | 有 |
| `images` | 整数 | 图片数。 | `compact` | 有 |
| `size_bytes` | 整数 | 网页 HTML 的大小，字节。 | `compact` | 有 |
| `load_ms` | 整数 | 取回这份 HTML 用了多少毫秒。 | `compact` | 有 |
| `failed_checks` | 对象列表 | 没过的检查，全过为空列表。 | `compact` | 有 |
| `failed_checks[].check` | 文本 | 检查项的代号。取值：`not_https`、`no_title`、`title_too_long`、`title_too_short`、`duplicate_title_tag`、`title_unrelated`、`no_description`、`description_unrelated`、`duplicate_meta_tags`、`no_h1`、`no_image_alt`、`no_image_title`、`no_favicon`、`too_little_text`、`too_much_text`、`low_text_share`、`high_text_share`、`hard_to_read`、`placeholder_text`、`slow_load`、`slow_server`、`render_blocking`、`not_compressed`、`page_too_small`、`page_too_large`、`over_3mb`、`no_doctype`、`no_charset`、`deprecated_tags`、`meta_refresh`、`links_to_http`、`uses_flash`、`uses_frames`、`url_not_friendly`。 | `compact` | 有 |
| `failed_checks[].problem` | 文本 | 问题是什么，英文。 | `compact` | 有 |
| `failed_checks[].problem_zh` | 文本 | 问题是什么，中文。 | `compact` | 有 |
| `checked_at` | 时间 | 体检时间。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 1.2 KB、`standard` 1.2 KB、`full` 1.2 KB（按 2026-12-26 13:48 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0010，每次调用收一次 |
| 对象不存在（404） | 不收费 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0010 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-30 06:16 UTC，按价目版本 196，2026-12-29 21:33 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/web/pages/audit/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.audit.get(url="https://example.org/")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.audit.get({ url: "https://example.org/" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call web.pages.audit.get url=https://example.org/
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `web.pages.audit.get`。

## 返回

### 200

取自 2026-12-26 13:48 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 1.5 KB（精简 1.5 KB，完整 1.5 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "c9eb23c2-9c66-4c38-9f30-abea75a5efa1",
  "data": {
    "item": {
      "url": "https://example.org/",
      "final_url": "https://example.org/",
      "score": 98.17,
      "status_code": 200,
      "title": "Example Domain Guides",
      "title_length": 21,
      "description": "How to use example domains in documents and in tests",
      "description_length": 52,
      "canonical": null,
      "headings": [
        {
          "level": 1,
          "texts": [
            "Example domains",
            "When to use one",
            // … 另有 3 条
          ]
        },
        {
          "level": 2,
          "texts": [
            "Example domains",
            "When to use one",
            // … 另有 7 条
          ]
        }
      ],
      "words": 516,
      "characters": 3382,
      "internal_links": 66,
      "external_links": 66,
      "images": 1,
      "size_bytes": 51970,
      "load_ms": 25,
      "failed_checks": [
        {
          "check": "title_too_short",
          "problem": "The title is too short",
          "problem_zh": "标题太短"
        },
        {
          "check": "no_image_title",
          "problem": "Images without a title attribute",
          "problem_zh": "有图片没写 title 属性"
        },
        // … 另有 2 条
      ],
      "checked_at": "2026-12-26T13:48:30.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.audit.get",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.001",
      "currency": "USD",
      "balance_after": "9.999"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "caaa7e14-4093-474f-bd30-ae17eaa0e9ae",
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
  "request_id": "b946de40-038d-4c8e-8c60-046855abdd53",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.001",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.001). Top up at top_up_url: $10 at least, about 10,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.001）。到 top_up_url 充值：最低 $10，按这次的价格约够 10,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "34322566-63f8-48e1-a19c-fcd25027c869",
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
  "request_id": "ba37b869-4d46-4278-a54b-a88f76275375",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/web/pages/audit/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `web.pages.audit.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/web/pages/audit/get.md，然后帮我用 DataXAPI 的接口 web.pages.audit.get（网页 SEO 体检）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Faudit%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.audit.get%EF%BC%88%E7%BD%91%E9%A1%B5%20SEO%20%E4%BD%93%E6%A3%80%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweb%2Fpages%2Faudit%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20web.pages.audit.get%EF%BC%88%E7%BD%91%E9%A1%B5%20SEO%20%E4%BD%93%E6%A3%80%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI SEO 与网站流量数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 SEO 与网站流量数据：[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)、[Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/)、[Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/)、[网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/)、[Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/)、[批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/)、[长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/)、[网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/)、[网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/)、[网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/)、[两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/)、[网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/)、[网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/)、[百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)

网页的接口：[网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get/)、[网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get/)、[整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list/)、[网站链接发现](https://dataxapi.com/zh/apis/web/urls/list/)、[全网搜索](https://dataxapi.com/zh/apis/web/results/search/)、[网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/)、[网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/)、[网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get/)、[批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list/)、[按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list/)

相关：[网页的全部接口](https://dataxapi.com/zh/apis/web/)、[SEO 与网站流量数据](https://dataxapi.com/zh/categories/seo/)、[网页 SEO 体检对象的字段](https://dataxapi.com/zh/docs/objects/page_audit/)

## 常见问题

### 网页 SEO 体检 API 多少钱？

$0.0010 一次。单次最高扣费 $0.0010。

### 什么情况下不收费？

出错、超时、对象不存在都不收费。

### 对象不存在会怎样？

返回 404 not_found，不收费。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/web/pages/audit/get/)
