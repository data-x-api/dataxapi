# 微博每日热搜明细 API

按日取热搜词、峰值、最高名次、首末上榜时间和累计在榜分钟，每页 50 条，最多 10 页，每次 $0.0040 起，失败不扣费。

- 地址：`GET https://api.dataxapi.com/v1/weibo/trends/daily/list`
- 编号：`weibo.trends.daily.list`
- 也叫：微博每日热搜明细 API
- 价格：$0.0040 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 50 条, 一页，带翻下一页的游标
- 返回热搜日榜条目，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=weibo.trends.daily.list&params=%7B%22date%22%3A%222026-12-29%22%7D)
- 英文名：[Weibo daily hot search history API](https://dataxapi.com/apis/weibo/trends/daily/list/)

## 能拿到什么

2026-12-29 18:50 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| rank | 1 |
| label | 爆 |
| hot_value | 15,269,785 |
| hot_at | 2026-12-29 08:55 UTC |
| best_rank | 11 |
| first_seen_at | 2026-12-29 07:05 UTC |
| last_seen_at | 2026-12-29 09:50 UTC |
| duration_minutes | 168 |

## 为什么 509 个词只能取 500 个

12 月 29 日总数 509，缺失分钟为 0。首条累计在榜 168 分钟。每页 50 条，最多 10 页，仍差 9 个词。缺失分钟与分页覆盖要分别记录。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `date` | 文本 | 是 | 哪一天，写成 2026-12-24。示例：`2026-12-29`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 50 向上取整翻页，最多 2 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是热搜日榜条目对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `title` | 文本 | 热搜词。 | `compact` | 有 |
| `rank` | 整数 | 此榜单位次。 | `compact` | 有 |
| `url` | 链接 | 搜索链接。 | `compact` | 有 |
| `label` | 文本 | 榜单标签。 | `compact` | 有 |
| `hot_value` | 整数 | 峰值热度。 | `compact` | 有 |
| `date` | 文本 | 榜日。 | `compact` | 有 |
| `hot_at` | 时间 | 峰值时刻。 | `compact` | 有 |
| `best_rank` | 整数 | 最高名次。 | `compact` | 有 |
| `first_seen_at` | 时间 | 首次上榜。 | `compact` | 有 |
| `last_seen_at` | 时间 | 末次上榜。 | `compact` | 有 |
| `duration_minutes` | 整数 | 累计在榜分钟。 | `compact` | 有 |
| `total_count` | 整数 | 全天总词数。 | `compact` | 有 |
| `missing_minutes` | 整数 | 缺失分钟数。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 434 B、`standard` 434 B、`full` 434 B（按 2026-12-29 18:50 UTC 录下的那次返回量的）。

## 翻页

每页 50 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.004），最多 $0.008。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 30 分钟。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0040，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0040 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 2 页：一次请求最多 $0.0080；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/weibo/trends/daily/list" \
  --data-urlencode "date=2026-12-29" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.weibo.trends.daily.list(date="2026-12-29")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.weibo.trends.daily.list({ date: "2026-12-29" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call weibo.trends.daily.list date=2026-12-29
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `weibo.trends.daily.list`。

## 返回

### 200

取自 2026-12-29 18:50 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 21.6 KB（精简 21.6 KB，完整 21.6 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "12c79b0d-8375-4ea2-8690-89f21901a4a5",
  "data": {
    "items": [
      {
        "title": "关于周末露营，我踩过的五个坑",
        "rank": 1,
        "url": "https://weibo.com/6280092678/49ItlLUcG",
        "label": "爆",
        "hot_value": 15269785,
        "date": "2026-12-29",
        "hot_at": "2026-12-29T08:55:00.000Z",
        "best_rank": 11,
        "first_seen_at": "2026-12-29T07:05:00.000Z",
        "last_seen_at": "2026-12-29T09:50:58.000Z",
        "duration_minutes": 168,
        "total_count": 509,
        "missing_minutes": 0
      },
      // … 另有 49 条
    ]
  },
  "page": {
    "next_cursor": "c1._0k6r6Oi7Q2JE3PFQQQEjwUYuwLQypSBpcQxbtOI",
    "cursor_expires_at": "2026-12-29T19:20:07.000Z",
    "has_more": true,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.trends.daily.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:50:07.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 200 · 另一份示例

取自 2026-12-29 18:50 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 406 B（精简 406 B，完整 406 B）。

```jsonc
{
  "code": "ok",
  "request_id": "a179798d-f9b9-485e-83c2-2d78513a8ea3",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.trends.daily.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:50:07.000Z",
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
  "request_id": "3059400f-c21e-4016-9094-2b905a7ba91f",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["date is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "d76cf1cd-6d22-4f27-9254-a0778c6cab0d",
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
  "request_id": "409f103f-110f-40b6-a96c-96085fa1c413",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/weibo/trends/daily/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `weibo.trends.daily.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/weibo/trends/daily/list.md，然后帮我用 DataXAPI 的接口 weibo.trends.daily.list（微博每日热搜明细）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweibo%2Ftrends%2Fdaily%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20weibo.trends.daily.list%EF%BC%88%E5%BE%AE%E5%8D%9A%E6%AF%8F%E6%97%A5%E7%83%AD%E6%90%9C%E6%98%8E%E7%BB%86%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweibo%2Ftrends%2Fdaily%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20weibo.trends.daily.list%EF%BC%88%E5%BE%AE%E5%8D%9A%E6%AF%8F%E6%97%A5%E7%83%AD%E6%90%9C%E6%98%8E%E7%BB%86%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的社交媒体数据：[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[B站评论回复](https://dataxapi.com/zh/apis/bilibili/comments/replies/list/)、[B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list/)、[B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get/)、[B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list/)、[B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/)、[B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get/)、[B站视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/bilibili/videos/transcript/get/)、[B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/)、[B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/)、[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)

微博的接口：[微博评论回复](https://dataxapi.com/zh/apis/weibo/comments/replies/list/)、[微博评论](https://dataxapi.com/zh/apis/weibo/posts/comments/list/)、[微博详情](https://dataxapi.com/zh/apis/weibo/posts/get/)、[微博视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/weibo/posts/transcript/get/)、[微博点赞用户](https://dataxapi.com/zh/apis/weibo/posts/likers/list/)、[微博实时搜索](https://dataxapi.com/zh/apis/weibo/posts/search/)、[微博热搜榜](https://dataxapi.com/zh/apis/weibo/trends/list/)、[微博用户粉丝列表](https://dataxapi.com/zh/apis/weibo/users/followers/list/)、[微博用户资料](https://dataxapi.com/zh/apis/weibo/users/get/)、[微博用户微博](https://dataxapi.com/zh/apis/weibo/users/posts/list/)、[微博用户搜索](https://dataxapi.com/zh/apis/weibo/users/search/)、[微博话题搜索](https://dataxapi.com/zh/apis/weibo/topics/search/)、[微博转发列表](https://dataxapi.com/zh/apis/weibo/posts/reposts/list/)、[微博按时间搜索](https://dataxapi.com/zh/apis/weibo/posts/timerange/search/)、[微博视频和图片下载地址](https://dataxapi.com/zh/apis/weibo/posts/media/get/)、[微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get/)、[微博热搜历史快照](https://dataxapi.com/zh/apis/weibo/trends/snapshot/list/)、[微博每日热搜明细](https://dataxapi.com/zh/apis/weibo/trends/daily/list/)、[微博热搜榜（备用版）](https://dataxapi.com/zh/apis/weibo/backup/trends/list/)

相关：[微博的全部接口](https://dataxapi.com/zh/apis/weibo/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[热搜日榜条目对象的字段](https://dataxapi.com/zh/docs/objects/daily_trend/)

## 常见问题

### 微博每日热搜明细 API 多少钱？

$0.0040 一次。一次调用（一页）最高扣费 $0.0040。带 limit 一次请求最多翻 2 页、$0.0080。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 50 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.004），最多 $0.008。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 30 分钟。最后一页的 page.has_more 是 false。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/weibo/trends/daily/list/)
