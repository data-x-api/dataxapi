# 1688 工厂资质档案 API

用会员编号核对一家店的工厂标记、成立日、诚信通年限、员工、面积、产线设备、加工方式、年交易额档位和起订量，每次 $0.0030 起，失败不扣费。

- 地址：`GET https://api.dataxapi.com/v1/alibaba_1688/factories/get`
- 编号：`alibaba_1688.factories.get`
- 也叫：1688 工厂资质档案 API
- 价格：$0.0030 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个工厂资质对象
- 返回工厂资质，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=alibaba_1688.factories.get&params=%7B%22id%22%3A%22b2b-22211672588606e7aa%22%7D)
- 英文名：[1688 factory profile API](https://dataxapi.com/apis/alibaba_1688/factories/get/)

## 能拿到什么

2026-12-29 18:49 UTC 录下的真实返回，这里是前 1 行。

| name | model | count |
| --- | --- | --- |
| 铆钉机 | 大中小 | 50 |

## 从产线和设备读加工能力

实查一家工厂，档案列出 19 人、1500 平方米厂房和 1 条产线，设备含 50 台铆钉机。报价前再核对对应产品的起订量。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 找厂结果里的 member_id。示例：`b2b-22211672588606e7aa`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

找一家工厂，再核对货盘

输入 query=露营推车。把 member_id 原样填进档案和货盘的 id，保存推广标记、货号和起订量。次日用同一会员号复查，按货号查价时再核规格和单位。

按商品号复查价格 · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_watch.py

1688 源头工厂搜索 (alibaba_1688.factories.search) · 每天搜索页数 × 天数 · $0.02/页 · 空页预算 $0 · 单次上限 $0.02

1688 工厂资质档案 (alibaba_1688.factories.get) · 每天核对工厂数 × 天数 · $0.003/次 · 查无价未列明，按单次上限预留，实扣看回执 · 单次上限 $0.003

1688 工厂在售商品 (alibaba_1688.factories.products.list) · 每天核对工厂数 × 每家货盘页数 × 天数 · $0.015/页 · 空页预算 $0 · 单次上限 $0.015

按默认数量，整单估算 $0.038，预算上限 $0.038。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

## 返回字段

`data.item` 是一个工厂资质对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `member_id` | 文本 | 工厂会员编号。 | `compact` | 有 |
| `shop_name` | 文本 | 店铺名称。 | `compact` | 有 |
| `location` | 文本 | 所在地。 | `compact` | 有 |
| `main_products` | 文本列表 | 主营产品。 | `compact` | 有 |
| `factory_area_m2` | 数字 | 厂房面积（平方米）。 | `compact` | 有 |
| `employee_count` | 整数 | 员工数。 | `compact` | 有 |
| `trust_pass_years` | 整数 | 诚信通年限。 | `compact` | 有 |
| `url` | 链接 | 店铺链接。 | `compact` | 有 |
| `is_factory` | 是否 | 工厂标记。 | `compact` | 有 |
| `established_at` | 文本 | 成立日。 | `compact` | 有 |
| `production_line_count` | 整数 | 产线数。 | `compact` | 有 |
| `equipment` | 对象列表 | 设备。 | `compact` | 有 |
| `equipment[].name` | 文本 | 设备名。 | `compact` | 有 |
| `equipment[].model` | 文本 | 型号。 | `compact` | 有 |
| `equipment[].count` | 整数 | 数量。 | `compact` | 有 |
| `processing_modes` | 文本列表 | 加工模式。 | `compact` | 有 |
| `annual_trade_volume_label` | 文本 | 年交易额档位。 | `compact` | 有 |
| `minimum_order` | 文本 | 起订量原文。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 621 B、`standard` 621 B、`full` 621 B（按 2026-12-29 18:49 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0030，每次调用收一次 |
| 对象不存在（404） | 不收费 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0030 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-01 06:16 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/get" \
  --data-urlencode "id=b2b-22211672588606e7aa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.factories.get(id="b2b-22211672588606e7aa")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.factories.get({ id: "b2b-22211672588606e7aa" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call alibaba_1688.factories.get id=b2b-22211672588606e7aa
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `alibaba_1688.factories.get`。

## 返回

### 200

取自 2026-12-29 18:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 945 B（精简 945 B，完整 945 B）。

```jsonc
{
  "code": "ok",
  "request_id": "2d7def15-3efc-4ca1-8288-31b886761d6f",
  "data": {
    "item": {
      "member_id": "b2b-22211672588606e7aa",
      "shop_name": "轻山户外旗舰店",
      "location": "邢台",
      "main_products": [
        "营地推车",
        "野营折叠桌椅",
        // … 另有 1 条
      ],
      "factory_area_m2": 1500,
      "employee_count": 19,
      "trust_pass_years": 2,
      "url": "https://www.dataxapi.com/examples/1674803981092473",
      "is_factory": true,
      "established_at": "2025-11-06",
      "production_line_count": 1,
      "equipment": [
        { "name": "铆钉机", "model": "大中小", "count": 50 }
      ],
      "processing_modes": [
        "清加工",
        "来样加工",
        // … 另有 2 条
      ],
      "annual_trade_volume_label": "2000万以上",
      "minimum_order": "1个"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:40.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "91e4bdf9-4d9b-4962-82df-0c4280af9b48",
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
  "request_id": "92eabd58-7574-46df-bad0-69d9e6e99a14",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "61cd48f5-40de-4fef-963a-e7f9a07ec1ea",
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
  "request_id": "85f2adf5-e676-42c2-b2aa-6b306f238ae7",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/alibaba_1688/factories/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `alibaba_1688.factories.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/alibaba_1688/factories/get.md，然后帮我用 DataXAPI 的接口 alibaba_1688.factories.get（1688 工厂资质档案）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Ffactories%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.factories.get%EF%BC%881688%20%E5%B7%A5%E5%8E%82%E8%B5%84%E8%B4%A8%E6%A1%A3%E6%A1%88%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Falibaba_1688%2Ffactories%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20alibaba_1688.factories.get%EF%BC%881688%20%E5%B7%A5%E5%8E%82%E8%B5%84%E8%B4%A8%E6%A1%A3%E6%A1%88%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)

1688的接口：[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search/)、[1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/)、[1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list/)

怎么做和常见问题：[怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](https://dataxapi.com/zh/answers/1688-factory-profile-catalog-match/)

相关：[1688的全部接口](https://dataxapi.com/zh/apis/alibaba_1688/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[工厂资质对象的字段](https://dataxapi.com/zh/docs/objects/factory_profile/)

## 常见问题

### 1688 工厂资质档案 API 多少钱？

$0.0030 一次。单次最高扣费 $0.0030。

### 什么情况下不收费？

出错、超时、对象不存在都不收费。

### 对象不存在会怎样？

返回 404 not_found，不收费。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/)
