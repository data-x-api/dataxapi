# Google 地图地点搜索 API

按关键词和城市在 Google 地图上搜地点和商家，一次最多 20 个：名称、类别、地址、经纬度、电话、网站、评分、评价数、营业时间和地点编号。每次最多 20 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/google_maps/places/search`
- 编号：`google_maps.places.search`
- 也叫：谷歌地图商家搜索、Google 地图搜商家、按城市找商家、谷歌地图找店
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一次给全，不翻页
- 返回地点，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_maps.places.search&params=%7B%22query%22%3A%22bakery%22%2C%22location%22%3A%22Seattle%2C+WA%22%7D)
- 英文名：[Google Maps place search API](https://dataxapi.com/apis/google_maps/places/search/)

## 能拿到什么

2026-12-02 06:44 UTC 录下的真实返回，这里是前 4 行。

| 字段 | 值 |
| --- | --- |
| latitude | 51.53 |
| longitude | -0.13 |
| rating | 4.8 |
| metrics.reviews | 913 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 要找什么，和在 Google 地图搜索框里输入的一样（如 coffee shop）。示例：`bakery`。 |
| `location` | 文本 | 是 | 在哪里找：城市加州或国家，照地图的写法（如 Austin, TX）。示例：`Seattle, WA`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是地点对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 地点编号（Google 的 place ID），可原样传给取地点评价的接口。 | `compact` | 有 |
| `url` | 链接 | 在地图上打开这个地点的链接。 | `compact` | 有 |
| `name` | 文本 | 地点名称。 | `compact` | 有 |
| `category` | 文本 | 主类别，照地图的原话（如 Coffee shop）。 | `compact` | 有 |
| `categories` | 文本列表 | 地图给它列的所有类别，主类别在内。 | `standard` | 有 |
| `description` | 文本 | 地图给的一句话介绍；没有的为 null。 | `standard` | 这个接口不提供 |
| `address` | 文本 | 完整地址，照地图的写法。 | `compact` | 有 |
| `latitude` | 数字 | 纬度，十进制度数。 | `compact` | 有 |
| `longitude` | 数字 | 经度，十进制度数。 | `compact` | 有 |
| `phone` | 文本 | 地点公开的电话，照地图的写法（有的带国家区号，有的不带）；没有的为 null。 | `compact` | 有 |
| `website` | 链接 | 地点公开的网站；没有的为 null。 | `compact` | 有 |
| `rating` | 数字 | 访客评分，满分 5；还没有评价的为 null。 | `compact` | 有 |
| `metrics` | 对象 | 地点的数字。 | `compact` | 有 |
| `metrics.reviews` | 整数 | 评价数。 | `compact` | 有 |
| `hours` | 对象列表 | 营业时间，周一到周日每天一条；地图上没写的为 null。 | `standard` | 有 |
| `hours[].day` | 文本 | 星期几：monday 到 sunday。取值：`monday`、`tuesday`、`wednesday`、`thursday`、`friday`、`saturday`、`sunday`。 | `standard` | 有 |
| `hours[].hours` | 文本 | 这一天的营业时间，照地图的原话（英文）：几点到几点，或休息、全天营业。 | `standard` | 有 |
| `permanently_closed` | 是否 | 地图是否标着“永久停业”。 | `standard` | 这个接口不提供 |
| `image_url` | 链接 | 地图上这个地点的主图。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 405 B、`standard` 1.1 KB、`full` 1.1 KB（按 2026-12-02 06:44 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
curl -G "https://api.dataxapi.com/v1/google_maps/places/search" \
  --data-urlencode "query=bakery" \
  --data-urlencode "location=Seattle, WA" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_maps.places.search(query="bakery", location="Seattle, WA")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_maps.places.search({ query: "bakery", location: "Seattle, WA" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call google_maps.places.search query=bakery 'location=Seattle, WA'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_maps.places.search`。

## 返回

### 200

取自 2026-12-02 06:44 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 5.8 KB（精简 2.4 KB，完整 5.8 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "cbc550ec-8a62-46c8-9015-fa75be75c073",
  "data": {
    "items": [
      {
        "id": "ChIJYsa-yh6RUpkbYS287LRWHXw",
        "url": "https://www.google.com/maps/place/?q=place_id:ChIJYsa-yh6RUpkbYS287LRWHXw",
        "name": "Corner Lot Bakery",
        "category": "Bakery",
        "categories": [
          "Bakery",
          "Point of interest",
          // … 另有 6 条
        ],
        "address": "903 Columbia Rd, London EC1R 4QL",
        "latitude": 51.5294378,
        "longitude": -0.1296096,
        "phone": "+44 20 7946 0637",
        "website": "https://www.cornerlotbakery.com/",
        "rating": 4.8,
        "metrics": { "reviews": 913 },
        "hours": [
          { "day": "monday", "hours": "8 AM–6 PM" },
          { "day": "tuesday", "hours": "8 AM–6 PM" },
          // … 另有 5 条
        ],
        "image_url": "https://lh3.googleusercontent.com/p/IT7z8Jmt4RCONJ-47a7cDquGFiEw6QWRJFH2LLK_=w408-h306"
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
    "capability": "google_maps.places.search",
    "result_status": "complete",
    "fetched_at": "2026-12-02T06:44:59.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "permanently_closed": "capability",
      "description": "capability"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 空结果

取自 2026-12-02 06:44 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 468 B（精简 468 B，完整 468 B）。

```jsonc
{
  "code": "ok",
  "request_id": "6291cb48-a28a-44dd-91bb-46a898b143c2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_maps.places.search",
    "result_status": "empty",
    "fetched_at": "2026-12-02T06:44:59.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "permanently_closed": "capability",
      "description": "capability"
    },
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
  "request_id": "dc26b62a-ffba-4ecf-974b-7b67d584bdb2",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required", "location is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "737c0162-9fba-4e48-ab07-1e58b96b7d23",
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

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "cdbc3e25-09f6-4f9d-8025-769055165942",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_maps/places/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_maps.places.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_maps/places/search.md，然后帮我用 DataXAPI 的接口 google_maps.places.search（Google 地图地点搜索）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_maps%2Fplaces%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_maps.places.search%EF%BC%88Google%20%E5%9C%B0%E5%9B%BE%E5%9C%B0%E7%82%B9%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_maps%2Fplaces%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_maps.places.search%EF%BC%88Google%20%E5%9C%B0%E5%9B%BE%E5%9C%B0%E7%82%B9%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)、[eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/)

Google 地图的接口：[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[Google 地图商家联系方式](https://dataxapi.com/zh/apis/google_maps/contacts/search/)

相关：[电商数据](https://dataxapi.com/zh/categories/commerce/)、[地点对象的字段](https://dataxapi.com/zh/docs/objects/place/)

## 常见问题

### Google 地图地点搜索 API 多少钱？

$0.0020 一次。单次最高扣费 $0.0020。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/google_maps/places/search/)
