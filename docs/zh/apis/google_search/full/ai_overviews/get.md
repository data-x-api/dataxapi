# Google AI 概览（完整档）API

取 Google 美国搜索里 AI 概览展开后的全文和全部引用，问题最长 2,000 个字符。每次取一个对象；$0.00564 一次。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/google_search/full/ai_overviews/get`
- 编号：`google_search.full.ai_overviews.get`
- 也叫：Google AI 概览（完整档）引用来源
- 价格：$0.00564 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个AI 回答与来源对象
- 返回AI 回答与来源，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_search.full.ai_overviews.get&params=%7B%22prompt%22%3A%22What+is+the+best+budget+robot+vacuum+for+pet+hair%3F%22%7D)
- 英文名：[Google AI Overviews (full) API](https://dataxapi.com/apis/google_search/full/ai_overviews/get/)

## 能拿到什么

2026-12-22 12:00 UTC 录制的样例，不随输入变化。名称已脱敏，— 表示样例中没有该值。

| 字段 | 内容 |
| --- | --- |
| 回答节选 | The Roborock Q7 L5 (around $120) and Shark Navigator RV2100 (around $148) are strong budget robot vacuums for pet hair, offering anti-tangle brush… |
| 引用来源 | — |
| 返回的其他来源 | rtings.com · reddit.com · vacuumwars.com |
| 状态 | answered |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | 文本 | 是 | 问题，最多 2000 个字符。示例：`What is the best budget robot vacuum for pet hair?`。 |
| `country` | 文本 |  | 两位大写国家码，可查目录的 locations.country。示例：`US`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

### GET 读取结果（查询参数）

以下参数仅用于读取结果，请勿放入 POST 请求体。

`GET /v1/calls/{request_id}/result?view=full`

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个AI 回答与来源对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `prompt` | 文本 | 原问题。 | `compact` | 有 |
| `status` | 文本 | answered 有回答，no_answer 没触发回答，refused 明确拒答。取值：`answered`、`no_answer`、`refused`。 | `compact` | 有 |
| `text` | 文本 | 回答正文，无正文时为 null。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `search_queries` | 文本列表 | 检索词，按原顺序返回，未提供时为 null。 | `compact` | 有 |
| `sources` | 对象列表 | 来源，未提供时为 null，明确没有时为空数组。 | `compact` | 有 |
| `sources[].url` | 链接 | 来源链接。 | `compact` | 有 |
| `sources[].title` | 文本 | 来源标题。 | `compact` | 有 |
| `sources[].usage` | 文本 | cited 用进回答，found 只搜到，unknown 无法区分。取值：`cited`、`found`、`unknown`。 | `compact` | 有 |
| `sources[].position` | 整数 | 显示顺序。 | `standard` | 有 |
| `sources[].domain` | 文本 | 域名。 | `standard` | 有 |
| `sources[].snippet` | 文本 | 来源摘要。 | `standard` | 有 |
| `sources[].site_name` | 文本 | 站名。 | `standard` | 有 |
| `sources[].platform` | 文本 | 平台。 | `standard` | 有 |
| `sources[].author` | 文本 | 作者。 | `standard` | 有 |
| `sources[].published_at` | 文本 | 发布时间原文。 | `standard` | 有 |
| `sources[].quotes` | 文本列表 | 引用原句。 | `standard` | 有 |
| `sources[].anchors` | 对象列表 | 引用标记。 | `standard` | 有 |
| `sources[].anchors[].text` | 文本 | 标记原文。 | `standard` | 有 |
| `sources[].anchors[].offset` | 整数 | 字符位置。 | `standard` | 有 |
| `actual` | 对象 | 实际地区，无法确认的字段为 null。 | `compact` | 有 |
| `actual.country` | 文本 | 国家码。 | `compact` | 有 |
| `actual.region` | 文本 | 省或城市。 | `compact` | 有 |
| `follow_ups` | 文本列表 | 推荐追问。 | `standard` | 有 |
| `products` | 对象列表 | 推荐商品。 | `standard` | 有 |
| `products[].position` | 整数 | 显示顺序。 | `standard` | 有 |
| `products[].markdown_offsets` | 整数列表 | 在 Markdown 中的位置。 | `standard` | 有 |
| `products[].title` | 文本 | 标题。 | `standard` | 有 |
| `products[].url` | 链接 | 链接。 | `standard` | 有 |
| `products[].product_id` | 文本 | 商品编号。 | `standard` | 有 |
| `products[].price` | 数字 | 价格。 | `standard` | 有 |
| `products[].price_text` | 文本 | 原始价格文字。 | `standard` | 有 |
| `products[].currency` | 文本 | 币种。 | `standard` | 有 |
| `products[].seller` | 文本 | 卖家。 | `standard` | 有 |
| `products[].platform` | 文本 | 平台。 | `standard` | 有 |
| `products[].image_url` | 链接 | 图片链接。 | `standard` | 有 |
| `products[].review_count` | 整数 | 评价数。 | `standard` | 有 |
| `products[].label` | 文本 | 标签。 | `standard` | 有 |
| `products[].original_price` | 数字 | 原价。 | `standard` | 有 |
| `products[].rating` | 数字 | 评分。 | `standard` | 有 |
| `products[].sku_id` | 文本 | 规格编号。 | `standard` | 有 |
| `products[].brand` | 文本 | 品牌。 | `standard` | 有 |
| `products[].promotion_tags` | 文本列表 | 促销。 | `standard` | 有 |
| `products[].service_tags` | 文本列表 | 服务。 | `standard` | 有 |
| `products[].availability` | 文本 | 供货情况。 | `standard` | 有 |
| `products[].delivery` | 文本 | 配送。 | `standard` | 有 |
| `products[].discount` | 文本 | 折扣。 | `standard` | 有 |
| `products[].sponsored` | 是否 | 是否推广。 | `standard` | 有 |
| `products[].offers` | 对象列表 | 不同卖家的报价。 | `standard` | 有 |
| `products[].offers[].seller` | 文本 | 卖家。 | `standard` | 有 |
| `products[].offers[].price` | 数字 | 价格。 | `standard` | 有 |
| `products[].offers[].currency` | 文本 | 币种。 | `standard` | 有 |
| `products[].offers[].price_text` | 文本 | 原始价格文字。 | `standard` | 有 |
| `products[].offers[].url` | 链接 | 链接。 | `standard` | 有 |
| `products[].offers[].label` | 文本 | 标签。 | `standard` | 有 |
| `products[].offers[].available` | 是否 | 是否有货。 | `standard` | 有 |
| `places` | 对象列表 | 门店和地点。 | `standard` | 有 |
| `places[].position` | 整数 | 显示顺序。 | `standard` | 有 |
| `places[].name` | 文本 | 店名。 | `standard` | 有 |
| `places[].category` | 文本 | 类别。 | `standard` | 有 |
| `places[].address` | 文本 | 地址。 | `standard` | 有 |
| `places[].phone` | 文本 | 公开营业电话。 | `standard` | 有 |
| `places[].rating` | 数字 | 评分。 | `standard` | 有 |
| `places[].review_count` | 整数 | 评价数。 | `standard` | 有 |
| `places[].price_text` | 文本 | 原始价格文字。 | `standard` | 有 |
| `places[].open_status` | 文本 | 营业状态。 | `standard` | 有 |
| `places[].description` | 文本 | 简介。 | `standard` | 有 |
| `places[].website` | 链接 | 官网。 | `standard` | 有 |
| `places[].url` | 链接 | 链接。 | `standard` | 有 |
| `places[].latitude` | 数字 | 纬度。 | `standard` | 有 |
| `places[].longitude` | 数字 | 经度。 | `standard` | 有 |
| `places[].image_url` | 链接 | 图片链接。 | `standard` | 有 |
| `search_page` | 对象 | 同时展示的搜索结果页。 | `full` | 有 |
| `search_page.results` | 对象列表 | 自然结果。 | `compact` | 有 |
| `search_page.results[].position` | 整数 | 位置。 | `compact` | 有 |
| `search_page.results[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.results[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.results[].domain` | 文本 | 域名。 | `compact` | 有 |
| `search_page.results[].snippet` | 文本 | 摘要。 | `compact` | 有 |
| `search_page.results[].published_at` | 文本 | 日期。 | `compact` | 有 |
| `search_page.features` | 对象列表 | 搜索引擎自带板块。 | `compact` | 有 |
| `search_page.features[].type` | 文本 | 板块类型。 | `compact` | 有 |
| `search_page.features[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.features[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.ads` | 对象列表 | 广告。 | `compact` | 有 |
| `search_page.ads[].position` | 整数 | 位置。 | `compact` | 有 |
| `search_page.ads[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.ads[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.ads[].advertiser` | 文本 | 广告主。 | `compact` | 有 |
| `search_page.ads[].text` | 文本 | 正文。 | `compact` | 有 |
| `search_page.ads[].block` | 文本 | 所在区域。 | `compact` | 有 |
| `search_page.ads[].sitelinks` | 文本列表 | 子链接。 | `compact` | 有 |
| `search_page.ads[].badges` | 文本列表 | 标记。 | `compact` | 有 |
| `search_page.related_searches` | 文本列表 | 相关搜索。 | `compact` | 有 |
| `search_page.people_also_ask` | 文本列表 | 相关问题。 | `compact` | 有 |
| `search_page.videos` | 对象列表 | 视频。 | `compact` | 有 |
| `search_page.videos[].position` | 整数 | 位置。 | `compact` | 有 |
| `search_page.videos[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.videos[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.videos[].platform` | 文本 | 平台。 | `compact` | 有 |
| `search_page.videos[].author` | 文本 | 作者。 | `compact` | 有 |
| `search_page.videos[].published_at` | 文本 | 日期。 | `compact` | 有 |
| `search_page.videos[].duration_seconds` | 整数 | 时长（秒）。 | `compact` | 有 |
| `search_page.products` | 对象列表 | 商品。 | `compact` | 有 |
| `search_page.products[].position` | 整数 | 位置。 | `compact` | 有 |
| `search_page.products[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.products[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.products[].product_id` | 文本 | 商品编号。 | `compact` | 有 |
| `search_page.products[].price` | 数字 | 价格。 | `compact` | 有 |
| `search_page.products[].price_text` | 文本 | 原始价格文字。 | `compact` | 有 |
| `search_page.products[].original_price` | 数字 | 原价。 | `compact` | 有 |
| `search_page.products[].currency` | 文本 | 币种。 | `compact` | 有 |
| `search_page.products[].seller` | 文本 | 卖家。 | `compact` | 有 |
| `search_page.products[].brand` | 文本 | 品牌。 | `compact` | 有 |
| `search_page.products[].image_url` | 链接 | 图片。 | `compact` | 有 |
| `search_page.products[].review_count` | 整数 | 评价数。 | `compact` | 有 |
| `search_page.products[].rating` | 数字 | 评分。 | `compact` | 有 |
| `search_page.products[].sponsored` | 是否 | 是否推广位。 | `compact` | 有 |
| `search_page.ai_summary` | 对象 | AI 摘要。 | `compact` | 有 |
| `search_page.ai_summary.text` | 文本 | 正文。 | `compact` | 有 |
| `search_page.ai_summary.citations` | 对象列表 | 来源。 | `compact` | 有 |
| `search_page.ai_summary.citations[].title` | 文本 | 标题。 | `compact` | 有 |
| `search_page.ai_summary.citations[].url` | 链接 | 链接。 | `compact` | 有 |
| `search_page.ai_summary.citations[].usage` | 文本 | 用途。 | `compact` | 有 |
| `thinking` | 是否 | 实际是否深度思考，无法确认时为 null。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 1.5 KB、`standard` 9.1 KB、`full` 12.9 KB（按 2026-12-22 12:00 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.00564，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.00564 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-01 06:16 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"google_search.full.ai_overviews.get","params":{"prompt":"What is the best budget robot vacuum for pet hair?"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/google_search/full/ai_overviews/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.00564" \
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
job = dx.jobs.run([{"capability": "google_search.full.ai_overviews.get", "params": {"prompt": "What is the best budget robot vacuum for pet hair?"}}],
                  options={"max_price": "0.00564"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "google_search.full.ai_overviews.get", params: { prompt: "What is the best budget robot vacuum for pet hair?" } }], { maxPrice: "0.00564" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### 命令行

```bash
dataxapi call google_search.full.ai_overviews.get 'prompt=What is the best budget robot vacuum for pet hair?' --max-price 0.00564 --yes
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_search.full.ai_overviews.get`。

## 返回

### 200

取自 2026-12-22 12:00 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 9.6 KB（精简 2.2 KB，完整 13.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "208f46f7-5051-4a08-9be5-389ecacb19ed",
  "data": {
    "item": {
      "prompt": "What is the best budget robot vacuum for pet hair?",
      "status": "answered",
      "text": "Two names come up most often. Pinebridge is the easy first choice; Sailpage does more and costs more. If you are unsure, start from the one thing you care about most. See https://guide.example.org/ and https://reviews.example.org/.",
      "search_queries": null,
      "sources": [
        {
          "url": "https://guide.example.org/",
          "title": "Pinebridge buying guide",
          "usage": "unknown",
          "position": 1,
          "domain": "guide.example.org",
          "snippet": "The usual choices side by side, compared on price and on how they are to use.",
          "site_name": "Pinebridge buying guide",
          "platform": null,
          "author": null,
          "published_at": null,
          "quotes": null,
          "anchors": [
            { "text": null, "offset": 1037 }
          ]
        },
        {
          "url": "https://reviews.example.org/",
          "title": "Sailpage side-by-side review",
          "usage": "unknown",
          "position": 2,
          "domain": "reviews.example.org",
          "snippet": "The usual choices side by side, compared on price and on how they are to use.",
          "site_name": "Sailpage side-by-side review",
          "platform": null,
          "author": null,
          "published_at": null,
          "quotes": null,
          "anchors": [
            { "text": null, "offset": 1674 }
          ]
        },
        // … 另有 4 条
      ],
      "actual": { "country": null, "region": null },
      "follow_ups": [
        "What should I check before buying?",
        "What if my budget is half that?",
        // … 另有 3 条
      ],
      "products": [
        {
          "position": 1,
          "markdown_offsets": null,
          "title": "Pinebridge One",
          "url": null,
          "product_id": null,
          "price": 149.99,
          "price_text": "$149.99",
          "currency": "USD",
          "seller": "Example Store",
          "platform": null,
          "image_url": null,
          "review_count": null,
          "label": "Best to start with",
          "original_price": 300,
          "rating": 4.1,
          "sku_id": null,
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": "Free next-day delivery",
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        {
          "position": 2,
          "markdown_offsets": null,
          "title": "Sailpage Pro",
          "url": null,
          "product_id": null,
          "price": 148,
          "price_text": "$148.00",
          "currency": "USD",
          "seller": "Example Store",
          "platform": null,
          "image_url": null,
          "review_count": null,
          "label": "Does the most",
          "original_price": 183,
          "rating": 3.9,
          "sku_id": null,
          "brand": null,
          "promotion_tags": null,
          "service_tags": null,
          "availability": null,
          "delivery": "Free next-day delivery",
          "discount": null,
          "sponsored": null,
          "offers": null
        },
        // … 另有 8 条
      ],
      "places": null,
      "thinking": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.full.ai_overviews.get",
    "result_status": "complete",
    "fetched_at": "2026-12-22T12:00:02.955Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "reasoning": "capability",
      "search_steps": "capability",
      "videos": "capability",
      "images": "capability",
      "live_rooms": "capability",
      "local_deals": "capability",
      "ads": "capability",
      "entities": "capability",
      "share_url": "capability",
      "screenshot": "capability"
    },
    "billing": {
      "amount": "0.00564",
      "currency": "USD",
      "balance_after": "9.99436"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "11ae6bd7-1e54-43a6-b453-e1ba6c802cf8",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["prompt is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "6c541a2d-8dac-43c6-934c-b4a7a941b0e5",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.00564",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.00564). Top up at top_up_url: $10 at least, about 1,773 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.00564）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,773 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "6a4eeb4b-e879-43a5-bab7-ae51a7b6b2ed",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_search/full/ai_overviews/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_search.full.ai_overviews.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get.md，然后帮我用 DataXAPI 的接口 google_search.full.ai_overviews.get（Google AI 概览（完整档））。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Ffull%2Fai_overviews%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.full.ai_overviews.get%EF%BC%88Google%20AI%20%E6%A6%82%E8%A7%88%EF%BC%88%E5%AE%8C%E6%95%B4%E6%A1%A3%EF%BC%89%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Ffull%2Fai_overviews%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.full.ai_overviews.get%EF%BC%88Google%20AI%20%E6%A6%82%E8%A7%88%EF%BC%88%E5%AE%8C%E6%95%B4%E6%A1%A3%EF%BC%89%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI AI 搜索与 GEO 数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get/)、[Gemini 网页版回答与引用](https://dataxapi.com/zh/apis/gemini/answers/get/)、[Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get/)、[千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get/)、[文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get/)、[豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get/)、[百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get/)、[Claude 联网回答](https://dataxapi.com/zh/apis/claude/answers/get/)、[元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get/)、[Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get/)、[Meta AI 回答与引用](https://dataxapi.com/zh/apis/meta_ai/answers/get/)、[必应 Copilot 搜索回答](https://dataxapi.com/zh/apis/bing/copilot_search/get/)、[Naver AI 简报](https://dataxapi.com/zh/apis/naver/ai_briefing/get/)、[Naver AI Tab 回答](https://dataxapi.com/zh/apis/naver/ai_tab/get/)、[亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get/)、[豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get/)、[智谱清言回答与引用](https://dataxapi.com/zh/apis/zhipu/answers/get/)、[秘塔 AI 搜索回答](https://dataxapi.com/zh/apis/metaso/answers/get/)、[蚂蚁阿福回答与引用](https://dataxapi.com/zh/apis/afu/answers/get/)、[夸克 AI 搜索回答](https://dataxapi.com/zh/apis/quark/search/get/)、[夸克对话回答](https://dataxapi.com/zh/apis/quark/chat/get/)、[抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/)、[小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/)、[豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get/)、[元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get/)、[千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get/)、[DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get/)、[文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get/)、[小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get/)、[ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get/)、[必应 Copilot 搜索回答（完整档）](https://dataxapi.com/zh/apis/bing/full/copilot_search/get/)、[Naver AI 简报（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_briefing/get/)、[Naver AI Tab 回答（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_tab/get/)、[文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get/)、[Grok 网页版回答与来源](https://dataxapi.com/zh/apis/grok/answers/get/)、[DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get/)、[千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get/)、[文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get/)、[Kimi App 回答与引用](https://dataxapi.com/zh/apis/kimi/app/answers/get/)、[讯飞星火网页版回答与来源](https://dataxapi.com/zh/apis/spark/answers/get/)、[必应国内版 AI 搜索回答](https://dataxapi.com/zh/apis/bing_cn/ai_search/get/)、[微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get/)、[小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get/)、[知乎直答回答与引文](https://dataxapi.com/zh/apis/zhihu/zhida/get/)、[微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get/)、[Claude 网页版回答与来源](https://dataxapi.com/zh/apis/claude/web/answers/get/)、[Meta AI 网页版回答（完整档）](https://dataxapi.com/zh/apis/meta_ai/full/answers/get/)

Google 搜索的接口：[Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search/)、[Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search/)、[Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search/)、[Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search/)、[Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search/)、[Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search/)、[Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list/)、[Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search/)、[Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get/)、[Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)、[Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search/)、[Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search/)、[Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search/)、[Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search/)

怎么做和常见问题：[Google AI 概览（AI Overviews）怎么用 API 抓取？](https://dataxapi.com/zh/answers/google-ai-overviews-api/)

相关：[Google 搜索的全部接口](https://dataxapi.com/zh/apis/google_search/)、[AI 搜索与 GEO 数据](https://dataxapi.com/zh/categories/ai-search-geo/)、[AI 回答与来源对象的字段](https://dataxapi.com/zh/docs/objects/ai_answer/)

## 常见问题

### Google AI 概览（完整档） API 多少钱？

$0.00564 一次。单次最高扣费 $0.00564。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)
