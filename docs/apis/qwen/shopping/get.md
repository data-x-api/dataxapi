# Qwen shopping answers with product cards API

Get a Qwen shopping answer with any product cards, including stores, prices and positions, from $0.0600 per call with no charge for failures.

- Endpoint: `POST https://api.dataxapi.com/v1/qwen/shopping/get`
- ID: `qwen.shopping.get`
- Also known as: Qwen shopping answers with product cards API
- Price: $0.0600 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one shopping answer object
- Returns shopping answer, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=qwen.shopping.get&params=%7B%22prompt%22%3A%22%E5%AE%B6%E7%94%A8%E5%92%96%E5%95%A1%E6%9C%BA%E6%8E%A8%E8%8D%90%E5%93%AA%E6%AC%BE%E6%80%A7%E4%BB%B7%E6%AF%94%E9%AB%98%22%7D)
- In Chinese: [千问购物问答与商品卡 API](https://dataxapi.com/zh/apis/qwen/shopping/get/)

## What you get

The first 2 rows of a response recorded 2026-12-29 18:49 UTC.

| price | origin_price | sales | pos |
| --- | --- | --- | --- |
| 1098.30 | ￥2999 | 2000+人付款 | 0 |
| 538.99 | ￥1599 | 1000+人付款 | 1 |

## Measure product placement per prompt

A home espresso machine query returned four cards, starting at position 0. Keep the original prompt and item ID to track changes. A complete answer with no cards counts as one completed query. Use the existing job ID to poll.

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `prompt` | text | Yes | One shopping question, up to 1000 characters. Example: `家用咖啡机推荐哪款性价比高`. |

Every request to this endpoint is a POST, with its parameters in the JSON body.

### GET result parameters (query string)

Use these parameters only when reading the result. Omit them from the POST body.

`GET /v1/calls/{request_id}/result?view=full`

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one shopping answer object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `question` | text | Shopping question. | `compact` | Yes |
| `answer` | text | Full answer. | `compact` | Yes |
| `cards` | list of object | Product cards in answer order. | `compact` | Yes |
| `cards[].item_id` | text | Product ID. | `compact` | Yes |
| `cards[].title` | text | Product title. | `compact` | Yes |
| `cards[].shop_name` | text | Store name. | `compact` | Yes |
| `cards[].price` | text | Price text. | `compact` | Yes |
| `cards[].origin_price` | text | Original price label. | `compact` | Yes |
| `cards[].sales` | text | Sales label. | `compact` | Yes |
| `cards[].pos` | integer | Zero-based position. | `compact` | Yes |
| `cards[].image` | link | Product image. | `compact` | Yes |
| `cards[].url` | link | Product URL. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 3.1 KB, `standard` 3.1 KB, `full` 3.1 KB (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0600, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0600 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `run_not_found` | No run under this run ID | No | No |
| 409 | `call_in_progress` | The call under this idempotency key is still running; ask again with the same key shortly | No | With the same idempotency key |
| 409 | `idempotency_conflict` | This idempotency key was used for a different request | No | After a fix |
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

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

### CLI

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

Add this to your MCP client, then ask your agent to call `qwen.shopping.get`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.5 KB in the standard view (3.5 KB compact, 3.5 KB full).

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
        // … 2 more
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

An example written to the specification, not a recorded response.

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

An example written to the specification, not a recorded response.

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

An example written to the specification, not a recorded response.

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

[This example as a JSON file](https://dataxapi.com/apis/qwen/shopping/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `qwen.shopping.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/qwen/shopping/get.md and help me use the DataXAPI endpoint qwen.shopping.get (Qwen shopping answers with product cards).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fqwen%2Fshopping%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20qwen.shopping.get%20%28Qwen%20shopping%20answers%20with%20product%20cards%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fqwen%2Fshopping%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20qwen.shopping.get%20%28Qwen%20shopping%20answers%20with%20product%20cards%29.)

## Related

Part of DataXAPI's AI search and GEO data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, Apps and reviews, Jobs and real estate, AI images and video.

More AI search and GEO data on other platforms: [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get/), [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get/), [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get/), [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/), [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get/), [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get/), [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get/), [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get/), [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get/), [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get/), [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get/), [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get/), [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get/), [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/), [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get/), [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get/), [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get/), [Quark AI search answers](https://dataxapi.com/apis/quark/search/get/), [Quark chat answers](https://dataxapi.com/apis/quark/chat/get/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/), [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get/), [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get/)

Qwen endpoints: [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get/), [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get/), [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get/), [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get/)

Related: [All Qwen endpoints](https://dataxapi.com/apis/qwen/), [AI search and GEO data](https://dataxapi.com/categories/ai-search-geo/), [The shopping answer object's fields](https://dataxapi.com/docs/objects/shopping_answer/)

## Questions

### How much does the Qwen shopping answers with product cards API cost?

$0.0600 per call. The most one call can cost is $0.0600.

### When am I not charged?

Errors and timeouts are not charged.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/qwen/shopping/get/)
