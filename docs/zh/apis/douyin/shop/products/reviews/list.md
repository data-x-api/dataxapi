# 抖音商品评价 API

按商品编号或商品链接一页一页取抖音商城一件商品的买家评价，可按综合或最新排，可只看好评、中评、差评、带图视频或有追评的：正文、评价时间、买的规格、晒图、好中差评、有用数、浏览数、追评和商家回复。每次最多 20 条；$0.0250 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/douyin/shop/products/reviews/list`
- 编号：`douyin.shop.products.reviews.list`
- 也叫：抖音商城评价、抖音商品评论、抖音电商评价、抖音小店评价、抖音差评、抖店评价采集
- 价格：$0.0250 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一页，带翻下一页的游标
- 返回评价，预览结构，以后可能调整
- 没有商品编号？[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/) → `id` · 两步各调一次共 $0.0500
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=douyin.shop.products.reviews.list&params=%7B%22id%22%3A%223846910479511454147%22%7D)
- 英文名：[Douyin product reviews API](https://dataxapi.com/apis/douyin/shop/products/reviews/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-09 13:09 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 评价正文 | 物流很快，尺寸刚好 |
| 评价者的显示名 | 橘子汽水不加冰 |
| 评价时间 | 2024-10-03 03:24 UTC |
| 买的是哪个规格 | 规格：单杯装 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `id`、`url` 里给且只给一个 | 商品编号，一串 19 位左右的数字：商品搜索结果的 id，或商品链接里 id= 后面那串。手里只有链接时，填到 url。示例：`3846910479511454147`。 |
| `url` | 文本 | `id`、`url` 里给且只给一个 | 商品链接，原样粘贴即可：商品页的网页链接 https://haohuo.jinritemai.com/…?id=…，或含这条链接的整段分享文字。示例：`https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3846910479511454147`。长链接：`https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`。带链接的分享文案：`【抖音商城】示例商品 https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062 复制链接打开抖音`。 |
| `sort` | 文本 |  | relevance 按抖音的综合排序（默认），latest 按评价时间从新到旧。取值：`relevance`（默认）、`latest`。示例：`latest`。 |
| `filter` | 文本 |  | 只看一类：positive 好评、neutral 中评、negative 差评、with_media 带图或视频、with_followups 有追评；不填看全部。取值：`positive`、`neutral`、`negative`、`with_media`、`with_followups`。示例：`negative`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 20 向上取整翻页，最多 5 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是评价对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号。 | `compact` | 有 |
| `product_id` | 文本 | 所评商品的编号。 | `compact` | 有 |
| `text` | 文本 | 评价正文；只打分没写字的评价为 null。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `rating` | 数字 | 买家给商品的评分，满分 5。 | `compact` | 看请求形式 |
| `published_at` | 时间 | 评价时间。 | `compact` | 有 |
| `author` | 对象 | 评价者。 | `compact` | 有 |
| `author.id` | 文本 | 评价者的账号编号。 | `compact` | 这个接口不提供 |
| `author.name` | 文本 | 评价者的显示名，按平台展示的样子（可能已打码）。 | `compact` | 有 |
| `author.avatar_url` | 链接 | 评价者头像。 | `standard` | 有 |
| `images` | 链接列表 | 买家晒的图片地址。 | `standard` | 有 |
| `variant` | 文本 | 买的是哪个规格，按平台的原文。 | `standard` | 有 |
| `ext.sentiment` | 文本 | 平台给这条评价的归类：positive 好评、neutral 中评、negative 差评。取值：`positive`、`neutral`、`negative`。 | `full` | 有 |
| `ext.helpful` | 整数 | 觉得这条评价有用的人数。 | `full` | 有 |
| `ext.views` | 整数 | 这条评价被看过的次数，平台显示的数。 | `full` | 有 |
| `ext.shop_reply` | 文本 | 商家对这条评价的回复；没有回复为 null。 | `full` | 有 |
| `ext.anonymous` | 是否 | 是否匿名评价（匿名时名字是打码的）。 | `full` | 有 |
| `ext.video_urls` | 链接列表 | 买家晒的视频地址；没有视频为空列表。 | `full` | 有 |
| `ext.followups` | 对象列表 | 买家后来追加的评价（追评），按时间先后；没有追评为空列表。 | `full` | 有 |
| `ext.followups[].published_at` | 时间 | 追评时间。 | `full` | 有 |
| `ext.followups[].text` | 文本 | 追评正文；只晒图没写字时为 null。 | `full` | 有 |
| `ext.followups[].images` | 链接列表 | 追评里晒的图片地址。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

带 `id`, `sort=relevance`, `filter=positive` 时：不返回 `rating`。

带 `id`, `sort=relevance`, `filter=neutral` 时：不返回 `rating`。

带 `id`, `sort=relevance`, `filter=negative` 时：不返回 `rating`。

带 `id`, `sort=relevance`, `filter=with_media` 时：不返回 `rating`。

带 `id`, `sort=relevance`, `filter=with_followups` 时：不返回 `rating`。

带 `id`, `sort=latest`, `filter=positive` 时：不返回 `rating`。

带 `id`, `sort=latest`, `filter=neutral` 时：不返回 `rating`。

带 `id`, `sort=latest`, `filter=negative` 时：不返回 `rating`。

带 `id`, `sort=latest`, `filter=with_media` 时：不返回 `rating`。

带 `id`, `sort=latest`, `filter=with_followups` 时：不返回 `rating`。

带 `url`, `sort=relevance`, `filter=positive` 时：不返回 `rating`。

带 `url`, `sort=relevance`, `filter=neutral` 时：不返回 `rating`。

带 `url`, `sort=relevance`, `filter=negative` 时：不返回 `rating`。

带 `url`, `sort=relevance`, `filter=with_media` 时：不返回 `rating`。

带 `url`, `sort=relevance`, `filter=with_followups` 时：不返回 `rating`。

带 `url`, `sort=latest`, `filter=positive` 时：不返回 `rating`。

带 `url`, `sort=latest`, `filter=neutral` 时：不返回 `rating`。

带 `url`, `sort=latest`, `filter=negative` 时：不返回 `rating`。

带 `url`, `sort=latest`, `filter=with_media` 时：不返回 `rating`。

带 `url`, `sort=latest`, `filter=with_followups` 时：不返回 `rating`。

每条数据的典型体积：`compact` 304 B、`standard` 1.2 KB、`full` 1.5 KB（按 2026-12-09 13:09 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.025），最多 $0.125。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0250，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0250 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 5 页：一次请求最多 $0.125；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2026-12-30 06:16 UTC，按价目版本 196，2026-12-29 21:33 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

分不清“商品不存在”和“商品还没有评价”：两种情况都返回空结果，不返回 404。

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
curl -G "https://api.dataxapi.com/v1/douyin/shop/products/reviews/list" \
  --data-urlencode "id=3846910479511454147" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.shop.products.reviews.list(id="3846910479511454147")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.shop.products.reviews.list({ id: "3846910479511454147" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call douyin.shop.products.reviews.list id=3846910479511454147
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `douyin.shop.products.reviews.list`。

## 返回

### 200

取自 2026-12-09 13:09 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 23.8 KB（精简 6.4 KB，完整 30.2 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "876f7a5c-5d45-44b1-845c-e76755da146c",
  "data": {
    "items": [
      {
        "id": "7066087815661345046",
        "product_id": "7490407948292819820",
        "text": "物流很快，尺寸刚好",
        "published_at": "2024-10-03T03:24:18.000Z",
        "author": {
          "name": "橘子汽水不加冰",
          "avatar_url": "https://p3-pc.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-avt-0015_b62006250baa9de6569d.jpeg"
        },
        "images": [
          "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/189332814696dfc71857~tplv-dy-resize.jpeg",
          "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/0c0c08169bab791dbe80~tplv-dy-resize.jpeg",
          // … 另有 3 条
        ],
        "variant": "规格：单杯装"
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": "c1.ZPhnxLDqqsXAr__AwwrgGRhd0gyJSaVkT346LCul",
    "cursor_expires_at": "2026-12-09T14:09:51.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-09T13:09:51.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "author.id": "capability", "rating": "capability" },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

### 空结果

取自 2026-12-09 13:07 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 462 B（精简 462 B，完整 462 B）。

```jsonc
{
  "code": "ok",
  "request_id": "886c879b-996b-4052-8c1c-d915907d6cd1",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-09T13:07:08.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "author.id": "capability", "rating": "capability" },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "ae0a2d22-74c3-4e8a-b555-cf8a870cb678",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "14eff92b-6cf0-4399-97e2-20176b64da8b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.025",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.025). Top up at top_up_url: $10 at least, about 400 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.025）。到 top_up_url 充值：最低 $10，按这次的价格约够 400 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "41ce4dd3-0269-4351-b56c-3d95b231f495",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/douyin/shop/products/reviews/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `douyin.shop.products.reviews.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list.md，然后帮我用 DataXAPI 的接口 douyin.shop.products.reviews.list（抖音商品评价）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.shop.products.reviews.list%EF%BC%88%E6%8A%96%E9%9F%B3%E5%95%86%E5%93%81%E8%AF%84%E4%BB%B7%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Freviews%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.shop.products.reviews.list%EF%BC%88%E6%8A%96%E9%9F%B3%E5%95%86%E5%93%81%E8%AF%84%E4%BB%B7%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

抖音的接口：[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/)、[抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/)、[抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/)、[抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/)、[抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/)、[抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/)、[抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/)、[抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/)、[抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/)、[抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/)、[抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/)、[抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending/)、[抖音搜索框联想词](https://dataxapi.com/zh/apis/douyin/keywords/related/)、[抖音直播搜索](https://dataxapi.com/zh/apis/douyin/lives/search/)、[抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search/)、[抖音音乐搜索](https://dataxapi.com/zh/apis/douyin/music/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get/)、[抖音音乐详情（背景音乐 MP3 和使用人数）](https://dataxapi.com/zh/apis/douyin/music/get/)、[抖音直播间状态](https://dataxapi.com/zh/apis/douyin/live/rooms/get/)、[抖音同款音乐作品](https://dataxapi.com/zh/apis/douyin/tracks/videos/list/)、[抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/)、[抖音热词上榜历史](https://dataxapi.com/zh/apis/douyin/trends/history/list/)、[抖音热门视频评论关键词](https://dataxapi.com/zh/apis/douyin/videos/comment_keywords/list/)、[抖音热门视频点赞者省份分布](https://dataxapi.com/zh/apis/douyin/videos/like_provinces/list/)、[抖音批量作品详情](https://dataxapi.com/zh/apis/douyin/videos/batch/get/)、[抖音批量作者资料](https://dataxapi.com/zh/apis/douyin/users/batch/get/)、[抖音用户视频（备用版）](https://dataxapi.com/zh/apis/douyin/backup/users/videos/list/)、[抖音视频搜索（备用版）](https://dataxapi.com/zh/apis/douyin/backup/videos/search/)

抖音巨量算数的接口：[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)、[抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数达人粉丝画像](https://dataxapi.com/zh/apis/douyin/index/creators/audience/get/)、[抖音巨量算数达人核心指标](https://dataxapi.com/zh/apis/douyin/index/creators/metrics/)、[抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/)、[抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/)、[抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/)、[抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)

抖音星图的接口：[抖音星图达人商业报价](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get/)、[抖音星图达人搜索](https://dataxapi.com/zh/apis/douyin/xingtu/creators/search/)、[抖音星图达人资料](https://dataxapi.com/zh/apis/douyin/xingtu/creators/get/)、[抖音星图达人粉丝画像](https://dataxapi.com/zh/apis/douyin/xingtu/creators/audience/get/)、[抖音星图达人传播数据](https://dataxapi.com/zh/apis/douyin/xingtu/creators/metrics/)、[抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list/)、[抖音星图达人内容热词](https://dataxapi.com/zh/apis/douyin/xingtu/creators/keywords/get/)、[抖音星图达人星图指数](https://dataxapi.com/zh/apis/douyin/xingtu/creators/scores/get/)、[抖音星图达人内容分布](https://dataxapi.com/zh/apis/douyin/xingtu/creators/content_mix/get/)、[抖音星图达人转化能力](https://dataxapi.com/zh/apis/douyin/xingtu/creators/conversion/get/)、[抖音星图营销活动日历](https://dataxapi.com/zh/apis/douyin/xingtu/campaigns/list/)、[抖音星图视频数据报告（播放量、完播率）](https://dataxapi.com/zh/apis/douyin/xingtu/videos/get/)、[抖音星图达人粉丝画像（备用版）](https://dataxapi.com/zh/apis/douyin/xingtu/backup/creators/audience/get/)

相关：[抖音的全部接口](https://dataxapi.com/zh/apis/douyin/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[评价对象的字段](https://dataxapi.com/zh/docs/objects/review/)

## 常见问题

### 抖音商品评价 API 多少钱？

$0.0250 一次。一次调用（一页）最高扣费 $0.0250。带 limit 一次请求最多翻 5 页、$0.125。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.025），最多 $0.125。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

分不清“商品不存在”和“商品还没有评价”：两种情况都返回空结果，不返回 404。

### 怎么只看差评，或者最近的评价？

filter=negative 只看差评，positive 好评、neutral 中评、with_media 带图或视频、with_followups 有追评；sort=latest 按评价时间从新到旧。两个可以一起用：filter=negative&sort=latest 就是最近的差评，适合盯质量问题。

### 有没有星级评分、追评和商家回复？

完整档（view=full）的 ext.sentiment 是平台的好评、中评、差评归类，ext.followups 是买家后来追加的评价（带时间和晒图），ext.shop_reply 是商家回复，ext.helpful 是觉得有用的人数。rating（1 到 5 星）有的返回带、有的不带，不带时写在 meta.unavailable 里。

### 怎么在 AI 里用？

先在客户端设置中接入 DataXAPI，然后直接用中文问，再贴上商品链接：“用 DataXAPI 取这件抖音商品最近 60 条差评，归纳买家最常抱怨的三件事。”它会调用 douyin.shop.products.reviews.list，每页扣 $0.0250。

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)
