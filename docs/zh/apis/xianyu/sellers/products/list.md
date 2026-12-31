# 闲鱼卖家在售商品 API

用卖家编号翻页列出一个闲鱼卖家挂着的商品：标题、标价和图片。每次最多 10 条；$0.0040 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/xianyu/sellers/products/list`
- 编号：`xianyu.sellers.products.list`
- 也叫：闲鱼店铺商品
- 价格：$0.0040 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 10 条, 一页，带翻下一页的游标
- 返回商品，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=xianyu.sellers.products.list&params=%7B%22id%22%3A%222220857453541%22%7D)
- 英文名：[Xianyu seller listings API](https://dataxapi.com/apis/xianyu/sellers/products/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-17 22:44 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 商品标题 | 轻量双人露营帐篷 |
| 现价 | 28.8 CNY |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 路径里第一个资源的编号。示例：`2220857453541`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 每页条数。每页条数，1 到 10。 |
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
| `shop.id` | 文本 | 店铺编号。 | `compact` | 有 |
| `shop.name` | 文本 | 店铺名。 | `compact` | 这个接口不提供 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 221 B、`standard` 1.1 KB、`full` 1.1 KB（按 2026-12-17 22:44 UTC 录下的那次返回量的）。

## 翻页

每页 10 条。可以用 `limit` 调。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 30 分钟。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0040，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0040 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

查不到目标时可能返回空列表。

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
curl -G "https://api.dataxapi.com/v1/xianyu/sellers/products/list" \
  --data-urlencode "id=2220857453541" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xianyu.sellers.products.list(id="2220857453541")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xianyu.sellers.products.list({ id: "2220857453541" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call xianyu.sellers.products.list id=2220857453541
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `xianyu.sellers.products.list`。

## 返回

### 200

取自 2026-12-17 22:44 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 6.3 KB（精简 1.6 KB，完整 6.3 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "9aa0b8f0-72ab-454c-997f-80b646cf6351",
  "data": {
    "items": [
      {
        "id": "1030902818372969",
        "url": "https://www.dataxapi.com/examples/1030902818372969",
        "title": "轻量双人露营帐篷",
        "price": "28.8",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/69db8549a353d81b.jpg",
          "https://images.dataxapi.com/examples/8d479b86492c9766.jpg",
          // … 另有 7 条
        ],
        "shop": { "id": "1368963381144226" }
      },
      // … 另有 4 条
    ]
  },
  "page": {
    "next_cursor": "c1.35_EfE8Y2gqA4sqLobRRvj2OatWgBktVK24PwTf-",
    "cursor_expires_at": "2026-12-17T23:14:43.000Z",
    "has_more": true,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "xianyu.sellers.products.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T22:44:43.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.name": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 空结果

取自 2026-12-17 22:44 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 537 B（精简 537 B，完整 537 B）。

```jsonc
{
  "code": "ok",
  "request_id": "6ce17928-cd81-4555-9433-06b40fa43983",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xianyu.sellers.products.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T22:44:43.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.name": "capability",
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
  "request_id": "99103234-05b8-4a7a-8904-5c362cbf0018",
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
  "request_id": "377f258d-2abb-4a41-8a0f-119b58c46991",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.004",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.004). Top up at top_up_url: $10 at least, about 2,500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.004）。到 top_up_url 充值：最低 $10，按这次的价格约够 2,500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "ce126d7b-53fc-4f4e-9e69-dabe13c9712f",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/xianyu/sellers/products/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `xianyu.sellers.products.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/xianyu/sellers/products/list.md，然后帮我用 DataXAPI 的接口 xianyu.sellers.products.list（闲鱼卖家在售商品）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxianyu%2Fsellers%2Fproducts%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xianyu.sellers.products.list%EF%BC%88%E9%97%B2%E9%B1%BC%E5%8D%96%E5%AE%B6%E5%9C%A8%E5%94%AE%E5%95%86%E5%93%81%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxianyu%2Fsellers%2Fproducts%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xianyu.sellers.products.list%EF%BC%88%E9%97%B2%E9%B1%BC%E5%8D%96%E5%AE%B6%E5%9C%A8%E5%94%AE%E5%95%86%E5%93%81%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)、[eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/)、[得物商品价格](https://dataxapi.com/zh/apis/dewu/products/get/)、[Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get/)、[Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search/)、[京东商品详情](https://dataxapi.com/zh/apis/jd/products/get/)、[京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search/)、[快手小店热销榜](https://dataxapi.com/zh/apis/kuaishou/shop/products/trending/)、[Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search/)、[Shopify 店铺商品](https://dataxapi.com/zh/apis/shopify/sellers/products/list/)、[淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search/)

闲鱼的接口：[闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get/)、[闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending/)、[闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search/)、[闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list/)

怎么做和常见问题：[小红书怎么从一个商品查到同店货盘，比较规格和券后价？](https://dataxapi.com/zh/answers/xiaohongshu-shop-inventory-sku-prices/)

相关：[闲鱼的全部接口](https://dataxapi.com/zh/apis/xianyu/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[商品对象的字段](https://dataxapi.com/zh/docs/objects/product/)

## 常见问题

### 闲鱼卖家在售商品 API 多少钱？

$0.0040 一次。单次最高扣费 $0.0040。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 10 条。可以用 limit 调。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 30 分钟。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

查不到目标时可能返回空列表。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/xianyu/sellers/products/list/)
