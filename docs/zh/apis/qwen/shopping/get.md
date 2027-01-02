# 千问购物问答与商品卡 API

按问题取千问完整导购回答和实际推荐的商品卡，含商品编号、店名、标价、销量展示值和原始顺位，每次 $0.0600 起，失败不扣费。

- 地址：`POST https://api.dataxapi.com/v1/qwen/shopping/get`
- 编号：`qwen.shopping.get`
- 也叫：千问购物问答与商品卡 API
- 价格：$0.0600 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个导购回答对象
- 返回导购回答，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=qwen.shopping.get&params=%7B%22prompt%22%3A%22%E5%AE%B6%E7%94%A8%E5%92%96%E5%95%A1%E6%9C%BA%E6%8E%A8%E8%8D%90%E5%93%AA%E6%AC%BE%E6%80%A7%E4%BB%B7%E6%AF%94%E9%AB%98%22%7D)
- 英文名：[Qwen shopping answers with product cards API](https://dataxapi.com/apis/qwen/shopping/get/)

## 能拿到什么

2026-12-29 18:49 UTC 录下的真实返回，这里是前 2 行。

| price | origin_price | sales | pos |
| --- | --- | --- | --- |
| 1098.30 | ￥2999 | 2000+人付款 | 0 |
| 538.99 | ￥1599 | 1000+人付款 | 1 |

## 按问题追踪商品顺位

同一个家用咖啡机问题的一次回答带 4 张商品卡，首张 `pos` 为 0。按问题、日期、商品编号保存顺位，分别统计回答提到品牌和商品卡命中。完整回答不带商品卡也按一个问题计费。查进度沿用任务号，重取用原结果地址。

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | 文本 | 是 | 一个购物问题，最多1000个字符。示例：`家用咖啡机推荐哪款性价比高`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

### GET 读取结果（查询参数）

以下参数仅用于读取结果，请勿放入 POST 请求体。

`GET /v1/calls/{request_id}/result?view=full`

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个导购回答对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `question` | 文本 | 购物问题。 | `compact` | 有 |
| `answer` | 文本 | 千问回答全文。 | `compact` | 有 |
| `cards` | 对象列表 | 按回答顺序排列的商品卡。 | `compact` | 有 |
| `cards[].item_id` | 文本 | 商品编号。 | `compact` | 有 |
| `cards[].title` | 文本 | 商品名。 | `compact` | 有 |
| `cards[].shop_name` | 文本 | 店铺名。 | `compact` | 有 |
| `cards[].price` | 文本 | 价格展示值。 | `compact` | 有 |
| `cards[].origin_price` | 文本 | 原价展示值。 | `compact` | 有 |
| `cards[].sales` | 文本 | 销量展示值。 | `compact` | 有 |
| `cards[].pos` | 整数 | 原始顺位，从0起。 | `compact` | 有 |
| `cards[].image` | 链接 | 商品图。 | `compact` | 有 |
| `cards[].url` | 链接 | 商品链接。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 3.1 KB、`standard` 3.1 KB、`full` 3.1 KB（按 2026-12-29 18:49 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0600，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0600 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"qwen.shopping.get","params":{"prompt":"家用咖啡机推荐哪款性价比高"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/qwen/shopping/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.06" \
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
job = dx.jobs.run([{"capability": "qwen.shopping.get", "params": {"prompt": "家用咖啡机推荐哪款性价比高"}}],
                  options={"max_price": "0.06"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "qwen.shopping.get", params: { prompt: "家用咖啡机推荐哪款性价比高" } }], { maxPrice: "0.06" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### 命令行

```bash
dataxapi call qwen.shopping.get 'prompt=家用咖啡机推荐哪款性价比高' --max-price 0.06 --yes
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `qwen.shopping.get`。

## 返回

### 200

取自 2026-12-29 18:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 3.5 KB（精简 3.5 KB，完整 3.5 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "cecec9b9-7ec8-4f5b-b489-6006adb820e9",
  "data": {
    "item": {
      "question": "家用咖啡机推荐哪款性价比高",
      "answer": "家用咖啡机可以先按台面大小和每天杯数选。只冲一杯可以看松桥小型款，常做拿铁可以比较带蒸汽棒的款式。",
      "cards": [
        {
          "item_id": "113250292323",
          "title": "松桥家用咖啡机 1 型",
          "shop_name": "Pine & Oak Home旗舰店",
          "price": "1098.30",
          "origin_price": "￥2999",
          "sales": "2000+人付款",
          "pos": 0,
          "image": "https://www.dataxapi.com/examples/1928090812886626",
          "url": "https://www.dataxapi.com/examples/1017725362176602"
        },
        {
          "item_id": "190022476330",
          "title": "松桥家用咖啡机 2 型",
          "shop_name": "Lumen Outdoor旗舰店",
          "price": "538.99",
          "origin_price": "￥1599",
          "sales": "1000+人付款",
          "pos": 1,
          "image": "https://www.dataxapi.com/examples/1791329639150239",
          "url": "https://www.dataxapi.com/examples/1853101147377733"
        },
        // … 另有 2 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "qwen.shopping.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "7fdc8f24-31dd-4a5d-bbd2-2722f6d03d84",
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
  "request_id": "751407a9-7bfd-49ef-8636-b74dc1afec72",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.06",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.06). Top up at top_up_url: $10 at least, about 166 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.06）。到 top_up_url 充值：最低 $10，按这次的价格约够 166 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "9388e3c7-aefb-4c29-be5f-d5cb2492be42",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/qwen/shopping/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `qwen.shopping.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/qwen/shopping/get.md，然后帮我用 DataXAPI 的接口 qwen.shopping.get（千问购物问答与商品卡）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fqwen%2Fshopping%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20qwen.shopping.get%EF%BC%88%E5%8D%83%E9%97%AE%E8%B4%AD%E7%89%A9%E9%97%AE%E7%AD%94%E4%B8%8E%E5%95%86%E5%93%81%E5%8D%A1%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fqwen%2Fshopping%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20qwen.shopping.get%EF%BC%88%E5%8D%83%E9%97%AE%E8%B4%AD%E7%89%A9%E9%97%AE%E7%AD%94%E4%B8%8E%E5%95%86%E5%93%81%E5%8D%A1%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI AI 搜索与 GEO 数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、应用与点评、招聘与房产、AI 生图与视频。

其他平台的 AI 搜索与 GEO 数据：[ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get/)、[Gemini 网页版回答与引用](https://dataxapi.com/zh/apis/gemini/answers/get/)、[Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get/)、[豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get/)、[百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get/)、[Claude 联网回答](https://dataxapi.com/zh/apis/claude/answers/get/)、[元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get/)、[Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get/)、[Meta AI 回答与引用](https://dataxapi.com/zh/apis/meta_ai/answers/get/)、[必应 Copilot 搜索回答](https://dataxapi.com/zh/apis/bing/copilot_search/get/)、[Naver AI 简报](https://dataxapi.com/zh/apis/naver/ai_briefing/get/)、[Naver AI Tab 回答](https://dataxapi.com/zh/apis/naver/ai_tab/get/)、[亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get/)、[豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get/)、[智谱清言回答与引用](https://dataxapi.com/zh/apis/zhipu/answers/get/)、[秘塔 AI 搜索回答](https://dataxapi.com/zh/apis/metaso/answers/get/)、[蚂蚁阿福回答与引用](https://dataxapi.com/zh/apis/afu/answers/get/)、[夸克 AI 搜索回答](https://dataxapi.com/zh/apis/quark/search/get/)、[夸克对话回答](https://dataxapi.com/zh/apis/quark/chat/get/)、[抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/)、[小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/)、[豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get/)、[元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get/)

千问的接口：[千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get/)、[千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get/)、[千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get/)、[千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get/)

怎么做和常见问题：[怎么用 API 记录千问 AI 导购的完整回答和淘宝、天猫商品卡顺序？](https://dataxapi.com/zh/answers/qwen-shopping-product-cards-geo/)

相关：[千问的全部接口](https://dataxapi.com/zh/apis/qwen/)、[AI 搜索与 GEO 数据](https://dataxapi.com/zh/categories/ai-search-geo/)、[导购回答对象的字段](https://dataxapi.com/zh/docs/objects/shopping_answer/)

## 常见问题

### 千问购物问答与商品卡 API 多少钱？

$0.0600 一次。单次最高扣费 $0.0600。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/qwen/shopping/get/)
