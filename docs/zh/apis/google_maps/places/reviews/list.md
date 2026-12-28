# Google 地图地点评价 API

按地点编号取 Google 地图上这个地点的 20 条评价，最新的或最相关的在前：星级、正文、时间、点赞数、评价者和商家回复。每次最多 20 条；$0.0012 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/google_maps/places/reviews/list`
- 编号：`google_maps.places.reviews.list`
- 也叫：谷歌地图评论、Google 地图商家评价、谷歌商家评论、Google 评价抓取
- 价格：$0.0012 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一次给全，不翻页
- 返回地点评价，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_maps.places.reviews.list&params=%7B%22id%22%3A%22ChIJLU7jZClu5kcR4PcOOO6p3I0%22%7D)
- 英文名：[Google Maps place reviews API](https://dataxapi.com/apis/google_maps/places/reviews/list/)

## 能拿到什么

2026-12-02 06:45 UTC 录下的真实返回，这里是前 5 行。

| 字段 | 值 |
| --- | --- |
| rating | 5 |
| published_at | 2026-11-30 14:55 UTC |
| author.reviews | 111 |
| author.local_guide | true |
| metrics.likes | 0 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 地点编号（Google 的 place ID），地点搜索和地点详情返回的 id。示例：`ChIJLU7jZClu5kcR4PcOOO6p3I0`。 |
| `sort` | 文本 |  | 最新的在前，或 Google 认为最相关的在前。取值：`latest`（默认）、`relevance`。示例：`latest`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是地点评价对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 评价编号。 | `compact` | 有 |
| `url` | 链接 | 在地图上打开这条评价的链接。 | `standard` | 有 |
| `text` | 文本 | 评价正文；只打了星没写字的为 null。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `rating` | 数字 | 给这个地点的星级，1 到 5。 | `compact` | 有 |
| `published_at` | 时间 | 发表时间；改过的评价是最后修改的时间。 | `compact` | 有 |
| `author` | 对象 | 评价者。 | `compact` | 有 |
| `author.id` | 文本 | 评价者在地图上的编号。 | `compact` | 有 |
| `author.name` | 文本 | 评价者在地图上公开的名字。 | `compact` | 有 |
| `author.url` | 链接 | 评价者在地图上的主页。 | `standard` | 有 |
| `author.avatar_url` | 链接 | 评价者头像。 | `standard` | 有 |
| `author.reviews` | 整数 | 评价者一共写过多少条评价。 | `standard` | 有 |
| `author.local_guide` | 是否 | 是不是地图的本地向导（Local Guide）。 | `standard` | 有 |
| `metrics` | 对象 | 评价的数字。 | `compact` | 有 |
| `metrics.likes` | 整数 | 觉得有用（点赞）的人数。 | `compact` | 有 |
| `owner_reply` | 文本 | 商家的回复；没有回复的为 null。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 327 B、`standard` 811 B、`full` 811 B（按 2026-12-02 06:45 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0012，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0012 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-28 06:19 UTC，按价目版本 190，2026-12-28 04:57 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

分不清“地点不存在”和“地点还没有评价”：两种情况都返回空结果，不返回 404，也不收费。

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
curl -G "https://api.dataxapi.com/v1/google_maps/places/reviews/list" \
  --data-urlencode "id=ChIJLU7jZClu5kcR4PcOOO6p3I0" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_maps.places.reviews.list(id="ChIJLU7jZClu5kcR4PcOOO6p3I0")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_maps.places.reviews.list({ id: "ChIJLU7jZClu5kcR4PcOOO6p3I0" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call google_maps.places.reviews.list id=ChIJLU7jZClu5kcR4PcOOO6p3I0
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_maps.places.reviews.list`。

## 返回

### 200

取自 2026-12-02 06:45 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 4.4 KB（精简 2.0 KB，完整 4.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "8c21e486-8fc9-4012-8658-e3a93a492027",
  "data": {
    "items": [
      {
        "id": "Ci9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
        "url": "https://www.google.com/maps/reviews/data=!4m5!14m4!1m3!1m2!1sCi9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
        "text": "Clean, quiet and easy to find. Would come back.",
        "rating": 5,
        "published_at": "2026-11-30T14:55:25.000Z",
        "author": {
          "id": "124037944925761450716",
          "name": "Field Notes Studio",
          "url": "https://www.google.com/maps/contrib/124037944925761450716",
          "avatar_url": "https://lh3.googleusercontent.com/a-/NFq8Gwna_PjvKKXDOmHseHCr5E6vpfwcGPb9_GZ7=s120-c",
          "reviews": 111,
          "local_guide": true
        },
        "metrics": { "likes": 0 },
        "owner_reply": null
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
    "capability": "google_maps.places.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-02T06:45:33.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0012",
      "currency": "USD",
      "balance_after": "9.9988"
    }
  }
}
```

### 空结果

取自 2026-12-02 06:45 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 414 B（精简 414 B，完整 414 B）。

```jsonc
{
  "code": "ok",
  "request_id": "f8feaab1-bd6a-40be-8995-e235b7384cd2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_maps.places.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-02T06:45:33.000Z",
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
  "request_id": "0ebdff3a-4a32-43c5-aaea-1630c4bb6b96",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "c6643f22-a419-4046-bcb1-d0aaa5573ee8",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0012). Top up at top_up_url: $10 at least, about 8,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0012）。到 top_up_url 充值：最低 $10，按这次的价格约够 8,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "2d2e2618-f8a2-4dfa-b853-b1f5cf95c714",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_maps/places/reviews/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_maps.places.reviews.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_maps/places/reviews/list.md，然后帮我用 DataXAPI 的接口 google_maps.places.reviews.list（Google 地图地点评价）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_maps%2Fplaces%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_maps.places.reviews.list%EF%BC%88Google%20%E5%9C%B0%E5%9B%BE%E5%9C%B0%E7%82%B9%E8%AF%84%E4%BB%B7%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_maps%2Fplaces%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_maps.places.reviews.list%EF%BC%88Google%20%E5%9C%B0%E5%9B%BE%E5%9C%B0%E7%82%B9%E8%AF%84%E4%BB%B7%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)、[eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/)

Google 地图的接口：[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[Google 地图商家联系方式](https://dataxapi.com/zh/apis/google_maps/contacts/search/)

相关：[电商数据](https://dataxapi.com/zh/categories/commerce/)、[地点评价对象的字段](https://dataxapi.com/zh/docs/objects/place_review/)

## 常见问题

### Google 地图地点评价 API 多少钱？

$0.0012 一次。单次最高扣费 $0.0012。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

### 对象不存在会怎样？

分不清“地点不存在”和“地点还没有评价”：两种情况都返回空结果，不返回 404，也不收费。

---

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)
