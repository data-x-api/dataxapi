# 抖音商品详情 API

按商品编号或商品链接取抖音商城的一件商品：标题、现价和原价（人民币）、已售件数、评价数、主图和详情图、店铺、规格选项、商品属性、保障服务、运费和发货地。每次取一个对象；$0.0250 一次。出错、超时、对象不存在都不收费。

- 地址：`GET https://api.dataxapi.com/v1/douyin/shop/products/get`
- 编号：`douyin.shop.products.get`
- 也叫：抖音商城商品详情、抖音电商商品详情、抖音小店商品信息、抖音商品价格、抖店商品详情
- 价格：$0.0250 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个商品对象
- 返回商品，预览结构，以后可能调整
- 没有商品编号？[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/) → `id` · 两步各调一次共 $0.0500
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=douyin.shop.products.get&params=%7B%22id%22%3A%223844860747389731062%22%7D)
- 英文名：[Douyin product detail API](https://dataxapi.com/apis/douyin/shop/products/get/)

## 能拿到什么

2026-12-09 13:06 UTC 录下的真实返回，这里是前 4 行。

| 字段 | 值 |
| --- | --- |
| price | 14.9 |
| original_price | 19.9 |
| metrics.sold | 697,000 |
| metrics.reviews | 60,000 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `id`、`url` 里给且只给一个 | 商品编号，一串 19 位左右的数字：商品搜索结果的 id，或商品链接里 id= 后面那串。手里只有链接时，填到 url。示例：`3844860747389731062`。 |
| `url` | 文本 | `id`、`url` 里给且只给一个 | 商品链接，原样粘贴即可：商品页的网页链接 https://haohuo.jinritemai.com/…?id=…，或含这条链接的整段分享文字。示例：`https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`。长链接：`https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`。带链接的分享文案：`【抖音商城】示例商品 https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062 复制链接打开抖音`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个商品对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取商品详情和取商品评价的接口。 | `compact` | 有 |
| `url` | 链接 | 能直接打开的链接。 | `compact` | 有 |
| `title` | 文本 | 商品标题。 | `compact` | 有 |
| `description` | 文本 | 商品详情里的文字说明。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 这个接口不提供 |
| `price` | 金额 | 现价；有多个规格时是最低的那一档。在这个平台上：商品页上显示的优惠后价格，有多个规格时是最低的那一档；不一定是下单时实付的价。 | `compact` | 有 |
| `original_price` | 金额 | 打折前的价格；没有折扣时为 null。在这个平台上：优惠前的价格；页面上没有优惠时为 null。 | `standard` | 有 |
| `currency` | 文本 | 价格的货币，ISO 4217 代码。 | `compact` | 有 |
| `images` | 链接列表 | 商品图片地址。在这个平台上：商品页顶部的主图。 | `standard` | 有 |
| `rating` | 数字 | 买家评分，满分 5。 | `compact` | 这个接口不提供 |
| `metrics` | 对象 | 商品的数字。 | `compact` | 有 |
| `metrics.sold` | 整数 | 已售件数。在这个平台上：商品页上显示的已售件数；“万”级的数是约数（见 approximate）。 | `compact` | 有 |
| `metrics.reviews` | 整数 | 评价数。在这个平台上：商品页上显示的评价数；带“+”的是下限（见 approximate）。 | `compact` | 有 |
| `shop` | 对象 | 卖这件商品的店铺。 | `compact` | 有 |
| `shop.id` | 文本 | 店铺编号。 | `compact` | 有 |
| `shop.name` | 文本 | 店铺名。 | `compact` | 有 |
| `ext.detail_images` | 链接列表 | 商品详情页里的长图（商家的图文说明，全是图片）。 | `full` | 有 |
| `ext.assurances` | 文本列表 | 商品页上列的保障服务，平台的原话，如运费险、七天无理由退货；空列表只说明这次没取到，不说明没有。 | `full` | 有 |
| `ext.shipping_shown` | 文本 | 商品页上显示的运费，平台的原话，如“免运费”；没显示时为 null。 | `full` | 有 |
| `ext.dispatch_shown` | 文本 | 商品页上显示的发货或送达时效，平台的原话：有的写几天内发货，有的写预计哪天送达，要分清是发货还是送达请看原话；没显示时为 null。 | `full` | 有 |
| `ext.ships_from` | 文本 | 商品页上显示的发货地，平台的原话，一般是省市，不是精确地址；没显示时为 null。 | `full` | 有 |
| `ext.variants` | 对象列表 | 规格组和每组的选项，按商品页的顺序，如颜色、尺码。 | `full` | 有 |
| `ext.variants[].name` | 文本 | 规格组的名字，如“颜色”。 | `full` | 有 |
| `ext.variants[].options` | 文本列表 | 这一组的选项，平台的原话。 | `full` | 有 |
| `ext.properties` | 对象列表 | 商品属性（参数表），如品牌、材质；值可能被平台省略了一部分。 | `full` | 有 |
| `ext.properties[].name` | 文本 | 属性名。 | `full` | 有 |
| `ext.properties[].value` | 文本 | 属性值，平台的原话。 | `full` | 有 |
| `ext.positive_rate` | 数字 | 好评率，0 到 1（0.904 是 90.4%）；平台没显示时为 null，不等于 0。 | `full` | 有 |
| `ext.on_sale` | 是否 | 取数时是否在售；不等于每个规格都有货。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 454 B、`standard` 1.4 KB、`full` 5.1 KB（按 2026-12-09 13:06 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0250，每次调用收一次 |
| 对象不存在（404） | 不收费 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0250 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/douyin/shop/products/get" \
  --data-urlencode "id=3844860747389731062" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.shop.products.get(id="3844860747389731062")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.shop.products.get({ id: "3844860747389731062" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call douyin.shop.products.get id=3844860747389731062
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `douyin.shop.products.get`。

## 返回

### 200

取自 2026-12-09 13:06 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 1.8 KB（精简 824 B，完整 5.5 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "f2757cd8-5ba0-4dfe-bb70-fd55c15e4408",
  "data": {
    "item": {
      "id": "7726083910328699526",
      "url": "https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=7726083910328699526",
      "title": "折叠露营椅",
      "price": "14.9",
      "original_price": "19.9",
      "currency": "CNY",
      "images": [
        "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/b8c9e98aec9dd25c99ab~tplv-dy-resize.jpeg",
        "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/69bace47c8b4dbd5a9bf~tplv-dy-resize.jpeg",
        // … 另有 4 条
      ],
      "metrics": { "sold": 697000, "reviews": 60000 },
      "shop": { "id": "7678660659850524409", "name": "轻山户外旗舰店" },
      "approximate": [
        { "field": "metrics.sold", "kind": "approximate" },
        { "field": "metrics.reviews", "kind": "lower_bound" }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-09T13:06:23.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "description": "capability", "rating": "capability" },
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
  "request_id": "dbd959f1-03ba-4c5f-a9ca-3397df2b461f",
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
  "request_id": "4ecd9f86-ad59-4b52-8071-4d665b8d1d8c",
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

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "733bc0d8-8e33-44c7-a71f-b533d950338d",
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
  "request_id": "0b247195-0a0c-4340-b5e6-e1db080b9ed9",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/douyin/shop/products/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `douyin.shop.products.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/douyin/shop/products/get.md，然后帮我用 DataXAPI 的接口 douyin.shop.products.get（抖音商品详情）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.shop.products.get%EF%BC%88%E6%8A%96%E9%9F%B3%E5%95%86%E5%93%81%E8%AF%A6%E6%83%85%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.shop.products.get%EF%BC%88%E6%8A%96%E9%9F%B3%E5%95%86%E5%93%81%E8%AF%A6%E6%83%85%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

抖音的接口：[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/)、[抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/)、[抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/)、[抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/)、[抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/)、[抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/)、[抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/)、[抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/)、[抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/)、[抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/)、[抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/)、[抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending/)、[抖音搜索框联想词](https://dataxapi.com/zh/apis/douyin/keywords/related/)、[抖音直播搜索](https://dataxapi.com/zh/apis/douyin/lives/search/)、[抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search/)、[抖音音乐搜索](https://dataxapi.com/zh/apis/douyin/music/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get/)、[抖音音乐详情（背景音乐 MP3 和使用人数）](https://dataxapi.com/zh/apis/douyin/music/get/)、[抖音直播间状态](https://dataxapi.com/zh/apis/douyin/live/rooms/get/)、[抖音同款音乐作品](https://dataxapi.com/zh/apis/douyin/tracks/videos/list/)、[抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/)、[抖音热词上榜历史](https://dataxapi.com/zh/apis/douyin/trends/history/list/)、[抖音热门视频评论关键词](https://dataxapi.com/zh/apis/douyin/videos/comment_keywords/list/)、[抖音热门视频点赞者省份分布](https://dataxapi.com/zh/apis/douyin/videos/like_provinces/list/)、[抖音批量作品详情](https://dataxapi.com/zh/apis/douyin/videos/batch/get/)、[抖音批量作者资料](https://dataxapi.com/zh/apis/douyin/users/batch/get/)、[抖音用户视频（备用版）](https://dataxapi.com/zh/apis/douyin/backup/users/videos/list/)、[抖音视频搜索（备用版）](https://dataxapi.com/zh/apis/douyin/backup/videos/search/)

抖音巨量算数的接口：[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)、[抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数达人粉丝画像](https://dataxapi.com/zh/apis/douyin/index/creators/audience/get/)、[抖音巨量算数达人核心指标](https://dataxapi.com/zh/apis/douyin/index/creators/metrics/)、[抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/)、[抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/)、[抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/)、[抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)

抖音星图的接口：[抖音星图达人商业报价](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get/)、[抖音星图达人搜索](https://dataxapi.com/zh/apis/douyin/xingtu/creators/search/)、[抖音星图达人资料](https://dataxapi.com/zh/apis/douyin/xingtu/creators/get/)、[抖音星图达人粉丝画像](https://dataxapi.com/zh/apis/douyin/xingtu/creators/audience/get/)、[抖音星图达人传播数据](https://dataxapi.com/zh/apis/douyin/xingtu/creators/metrics/)、[抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list/)、[抖音星图达人内容热词](https://dataxapi.com/zh/apis/douyin/xingtu/creators/keywords/get/)、[抖音星图达人星图指数](https://dataxapi.com/zh/apis/douyin/xingtu/creators/scores/get/)、[抖音星图达人内容分布](https://dataxapi.com/zh/apis/douyin/xingtu/creators/content_mix/get/)、[抖音星图达人转化能力](https://dataxapi.com/zh/apis/douyin/xingtu/creators/conversion/get/)、[抖音星图营销活动日历](https://dataxapi.com/zh/apis/douyin/xingtu/campaigns/list/)、[抖音星图视频数据报告（播放量、完播率）](https://dataxapi.com/zh/apis/douyin/xingtu/videos/get/)、[抖音星图达人粉丝画像（备用版）](https://dataxapi.com/zh/apis/douyin/xingtu/backup/creators/audience/get/)

相关：[抖音的全部接口](https://dataxapi.com/zh/apis/douyin/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[商品对象的字段](https://dataxapi.com/zh/docs/objects/product/)

## 常见问题

### 抖音商品详情 API 多少钱？

$0.0250 一次。单次最高扣费 $0.0250。

### 什么情况下不收费？

出错、超时、对象不存在都不收费。

### 对象不存在会怎样？

返回 404 not_found，不收费。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

### price 是到手价吗？

不一定。price 是商品页上显示的优惠后价格，有多个规格时是最低的那一档；original_price 是优惠前的价格，页面上没有优惠时为 null。下单时叠加的券和运费不算在里面，运费看完整档的 ext.shipping_shown（平台原话，如“免运费”）。

### 已售件数是准确数吗？

照商品页上显示的数给。页面写成“已售 91.7万”这种“万”级的数时，metrics.sold 是 917000，同一条的 approximate 里标着 metrics.sold 是约数；评价数显示成“7.8万+”时是下限，标成 lower_bound。页面显示几位数的准确数时，approximate 里不出现它。

### 手里只有商品链接怎么办？

把链接原样填到 url：商品页的网页链接（haohuo.jinritemai.com，带 id=），或含这条链接的整段分享文字都行。链接里 id= 后面那串数字就是商品编号，也可以直接填到 id。

### 规格、参数表和详情图在哪？

都在完整档（view=full）的 ext 里：ext.variants 是规格组和每组的选项（如颜色、容量），ext.properties 是参数表（属性名和值），ext.detail_images 是详情页的长图，ext.assurances 是保障服务（如运费险、七天无理由退货）。三档价格相同。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/douyin/shop/products/get/)
