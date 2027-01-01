# 1688 以图搜货 API

用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号，有起订量时加 view=full 查看。每次最多 5 条；$0.0150 一次。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/alibaba_1688/products/image/search`
- 编号：`alibaba_1688.products.image.search`
- 也叫：1688 图片搜货、1688 以图找同款
- 价格：$0.0150 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 5 条, 一次给全，不翻页
- 返回商品，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=alibaba_1688.products.image.search&params=%7B%22image_url%22%3A%22https%3A%2F%2Fcbu01.alicdn.com%2FO1CN01omgviU2NfvzOUp1cM_%21%212212292019991-0-cib.jpg%22%7D)
- 英文名：[1688 search by image API](https://dataxapi.com/apis/alibaba_1688/products/image/search/)

## 能拿到什么

数字、价格和日期录制于 2026-12-23 08:31 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 商品标题 | 速干运动 T 恤 |
| 现价 | 12 CNY |
| 店铺名 | 轻山户外旗舰店 |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `image_url` | 文本 | 是 | 一张公开的 HTTPS 图片链接。示例：`https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg`。 |

这个接口只用 POST，参数放在 JSON 请求体里。

### GET 读取结果（查询参数）

以下参数仅用于读取结果，请勿放入 POST 请求体。

`GET /v1/calls/{request_id}/result?view=full`

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是商品对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取商品详情和取商品评价的接口。 | `compact` | 有 |
| `url` | 链接 | 能直接打开的链接。 | `compact` | 有 |
| `title` | 文本 | 商品标题。 | `compact` | 有 |
| `description` | 文本 | 商品详情里的文字说明。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 这个接口不提供 |
| `price` | 金额 | 现价；有多个规格时是最低的那一档。 | `compact` | 有 |
| `original_price` | 金额 | 打折前的价格；没有折扣时为 null。 | `standard` | 这个接口不提供 |
| `currency` | 文本 | 价格的货币，ISO 4217 代码。 | `compact` | 有 |
| `images` | 链接列表 | 商品图片地址。 | `standard` | 有 |
| `rating` | 数字 | 买家评分，满分 5。 | `compact` | 这个接口不提供 |
| `metrics` | 对象 | 商品的数字。 | `compact` | 这个接口不提供 |
| `metrics.sold` | 整数 | 已售件数。 | `compact` | 这个接口不提供 |
| `metrics.reviews` | 整数 | 评价数。 | `compact` | 这个接口不提供 |
| `shop` | 对象 | 卖这件商品的店铺。 | `compact` | 有 |
| `shop.id` | 文本 | 店铺编号。 | `compact` | 这个接口不提供 |
| `shop.name` | 文本 | 店铺名。 | `compact` | 有 |
| `ext.minimum_order` | 整数 | 起订量。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 268 B、`standard` 357 B、`full` 386 B（按 2026-12-23 08:31 UTC 录下的那次返回量的）。

## 翻页

每页 5 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0150，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0150 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
  -d '{"items":[{"capability":"alibaba_1688.products.image.search","params":{"image_url":"https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/alibaba_1688/products/image/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.015" \
  -d "{\"quote_ref\":\"$QUOTE_REF\"}" | jq -r .data.job_id)

# 3. Read the job every 5 seconds until it is done
while :; do
  JOB=$(curl -s "https://api.dataxapi.com/v1/jobs/$JOB_ID" \
    -H "Authorization: Bearer $DATAXAPI_API_KEY")
  case $(printf '%s' "$JOB" | jq -r .data.status) in queued|running) sleep 5 ;; *) break ;; esac
done

# 4. Read the result by the item's request_id: it is in data.items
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
job = dx.jobs.run([{"capability": "alibaba_1688.products.image.search", "params": {"image_url": "https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg"}}],
                  options={"max_price": "0.015"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "alibaba_1688.products.image.search", params: { image_url: "https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg" } }], { maxPrice: "0.015" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### 命令行

```bash
dataxapi call alibaba_1688.products.image.search 'image_url=https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg' --max-price 0.015 --yes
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `alibaba_1688.products.image.search`。

## 返回

### 200

取自 2026-12-23 08:31 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 2.3 KB（精简 1.8 KB，完整 2.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "7ba49801-60cb-4366-9470-75b8079ea430",
  "data": {
    "items": [
      {
        "id": "1668556930026769",
        "url": "https://www.dataxapi.com/examples/1668556930026769",
        "title": "速干运动 T 恤",
        "price": "12",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/9bd60e30e5f0645e.jpg"
        ],
        "shop": { "name": "轻山户外旗舰店" }
      },
      // … 另有 4 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.image.search",
    "result_status": "complete",
    "fetched_at": "2026-12-23T08:31:53.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

### 空结果

取自 2026-12-22 22:36 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 541 B（精简 541 B，完整 541 B）。

```jsonc
{
  "code": "ok",
  "request_id": "7d4bb3ad-5ce0-4e45-90a0-7a73acb4fea2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.image.search",
    "result_status": "empty",
    "fetched_at": "2026-12-22T22:36:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "f2ab2ee8-40c1-4786-b1f0-9a00346bad84",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["image_url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "4612ee55-f4ac-47b7-947a-0c881a01334a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.015). Top up at top_up_url: $10 at least, about 666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.015）。到 top_up_url 充值：最低 $10，按这次的价格约够 666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "eb886495-5fe8-4445-b85a-63f654c08667",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/alibaba_1688/products/image/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `alibaba_1688.products.image.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/alibaba_1688/products/image/search.md，然后帮我用 DataXAPI 的接口 alibaba_1688.products.image.search（1688 以图搜货）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Fproducts%2Fimage%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.products.image.search%EF%BC%881688%20%E4%BB%A5%E5%9B%BE%E6%90%9C%E8%B4%A7%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Fproducts%2Fimage%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.products.image.search%EF%BC%881688%20%E4%BB%A5%E5%9B%BE%E6%90%9C%E8%B4%A7%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)、[eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/)、[得物商品价格](https://dataxapi.com/zh/apis/dewu/products/get/)、[闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get/)、[Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get/)、[Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search/)、[京东商品详情](https://dataxapi.com/zh/apis/jd/products/get/)、[京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search/)、[快手小店热销榜](https://dataxapi.com/zh/apis/kuaishou/shop/products/trending/)、[Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search/)、[Shopify 店铺商品](https://dataxapi.com/zh/apis/shopify/sellers/products/list/)

1688的接口：[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search/)、[1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/)、[1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list/)

怎么做和常见问题：[1688 以图搜货怎么用 API 做？一张图找到同款货源](https://dataxapi.com/zh/answers/1688-image-search-api/)、[淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？](https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api/)、[怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](https://dataxapi.com/zh/answers/1688-factory-profile-catalog-match/)

相关：[1688的全部接口](https://dataxapi.com/zh/apis/alibaba_1688/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[商品对象的字段](https://dataxapi.com/zh/docs/objects/product/)

## 常见问题

### 1688 以图搜货 API 多少钱？

$0.0150 一次。单次最高扣费 $0.0150。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 5 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)
