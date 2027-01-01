# 小红书低粉黑马爆文榜 API

按类目和榜日取最多 50 篇低粉高互动笔记，带作者粉丝数、总互动、点赞和收藏展示值，可查昨天及历史榜。每日 18:00 更新昨日榜单，支持近 30 天（北京时间），每次 $0.0150 起，失败不扣费。

- 地址：`GET https://api.dataxapi.com/v1/xiaohongshu/notes/breakout/list`
- 编号：`xiaohongshu.notes.breakout.list`
- 也叫：小红书低粉黑马爆文榜 API
- 价格：$0.0150 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 50 条, 一次给全，不翻页
- 返回低粉爆文，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=xiaohongshu.notes.breakout.list&params=%7B%22date%22%3A%222026-12-28%22%2C%22category%22%3A%22%E6%97%B6%E5%B0%9A%E7%A9%BF%E6%90%AD%22%7D)
- 英文名：[Xiaohongshu breakout notes by small creators API](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list/)

## 能拿到什么

2026-12-29 18:49 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| rank | 1 |
| published_at | 2026-12-27 17:01 UTC |
| likes | 1w+ |
| shares | 134 |
| comments | 83 |
| followers | 1,910 |
| interactions | 1w+ |
| saves | 601 |

## 互动和点赞分开留

12 月 28 日时尚穿搭榜首的作者有 1910 名粉丝。互动与点赞的展示标签恰好都是 1w+，各是单独的字段。按笔记编号去重后再比收藏和评论。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `date` | 文本 | 是 | 已收录的历史榜日，按中国时间填写 YYYY-MM-DD，最晚昨天。示例：`2026-12-28`。 |
| `category` | 文本 | 是 | 榜单类目，请填写以下原词之一：综合全部、出行代步、医疗保健、休闲爱好、综合杂项、婚庆婚礼、居家装修、影视娱乐、星座情感、拍摄记录、学习教育、旅行度假、亲子育儿、日常生活、科学探索、数码科技、时尚穿搭、化妆美容、个人护理、美味佳肴、职业发展、宠物天地、新闻资讯、体育锻炼、潮流鞋包。示例：`时尚穿搭`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

从昨日榜单到正文和评论

北京时间每天 18:00 更新昨日低粉榜。填昨天的 date 和 category=时尚穿搭。把笔记 id 传给详情和评论，保留作者编号和互动原文。次日同类目按笔记号看新上榜项。

滚动热门内容筛选 · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

小红书低粉黑马爆文榜 (xiaohongshu.notes.breakout.list) · 每天类目数 × 天数 · $0.015/次 · 空页预算 $0 · 单次上限 $0.015

小红书笔记详情 (xiaohongshu.notes.get) · 每天精读篇数 × 天数 · $0.02/次 · 查无预算 $0.02 · 单次上限 $0.02

小红书笔记评论 (xiaohongshu.notes.comments.list) · 每天精读篇数 × 每篇评论页数 × 天数 · $0.02/页 · 空页预算 $0.02 · 查无价未列明，按单次上限预留，实扣看回执 · 单次上限 $0.02

按默认数量，整单估算 $0.055，预算上限 $0.055。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

## 返回字段

`data.items` 是低粉爆文对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `date` | 文本 | 榜日（中国时间）。 | `compact` | 有 |
| `category` | 文本 | 榜单类目。 | `compact` | 有 |
| `rank` | 整数 | 榜位，从1起。 | `compact` | 有 |
| `title` | 文本 | 标题。 | `compact` | 有 |
| `author` | 文本 | 作者或账号名。 | `compact` | 有 |
| `published_at` | 时间 | 发布时间。 | `compact` | 有 |
| `cover` | 链接 | 封面。 | `compact` | 有 |
| `likes` | 文本 | 点赞展示值。 | `compact` | 有 |
| `shares` | 文本 | 转发展示值。 | `compact` | 有 |
| `comments` | 文本 | 评论展示值。 | `compact` | 有 |
| `id` | 文本 | 笔记编号。 | `compact` | 有 |
| `author_id` | 文本 | 作者编号。 | `compact` | 有 |
| `followers` | 整数 | 作者粉丝数。 | `compact` | 有 |
| `interactions` | 文本 | 总互动展示值。 | `compact` | 有 |
| `saves` | 文本 | 收藏展示值。 | `compact` | 有 |
| `description` | 文本 | 笔记摘要。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `standard` | 有 |
| `estimated_reads` | 文本 | 预估阅读展示值。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 453 B、`standard` 597 B、`full` 597 B（按 2026-12-29 18:49 UTC 录下的那次返回量的）。

## 翻页

每页 50 条。每页条数由平台决定，不收 `limit`。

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
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/breakout/list" \
  --data-urlencode "date=2026-12-28" \
  --data-urlencode "category=时尚穿搭" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.breakout.list(date="2026-12-28", category="时尚穿搭")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xiaohongshu.notes.breakout.list({ date: "2026-12-28", category: "时尚穿搭" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call xiaohongshu.notes.breakout.list date=2026-12-28 'category=时尚穿搭'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `xiaohongshu.notes.breakout.list`。

## 返回

### 200

取自 2026-12-29 18:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 29.6 KB（精简 22.5 KB，完整 29.6 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "534537f7-e7e8-4d3e-a776-967f5d96f277",
  "data": {
    "items": [
      {
        "date": "2026-12-28",
        "category": "时尚穿搭",
        "rank": 1,
        "title": null,
        "author": "一颗柠檬糖",
        "published_at": "2026-12-27T17:01:46.000Z",
        "cover": "https://www.xiaohongshu.com/explore/69958028000000001e96333f",
        "likes": "1w+",
        "shares": "134",
        "comments": "83",
        "id": "69958028000000001e96333f",
        "author_id": "62d085140000000004c46d2c",
        "followers": 1910,
        "interactions": "1w+",
        "saves": "601",
        "description": null,
        "estimated_reads": null
      },
      // … 另有 49 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.notes.breakout.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:34.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

### 200 · 另一份示例

取自 2026-12-29 18:49 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 414 B（精简 414 B，完整 414 B）。

```jsonc
{
  "code": "ok",
  "request_id": "19d35ee7-a470-4004-a678-760b7b0f823e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.notes.breakout.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:34.000Z",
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
  "request_id": "e4d605f4-4b44-49ef-9b83-83943ad1809a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["date is required", "category is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "ff5a0c58-b249-49dd-b5bc-e65958d5b29a",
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
  "request_id": "e9d456f2-80be-4e2c-9e05-716e243496ba",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `xiaohongshu.notes.breakout.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list.md，然后帮我用 DataXAPI 的接口 xiaohongshu.notes.breakout.list（小红书低粉黑马爆文榜）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fnotes%2Fbreakout%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.notes.breakout.list%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E4%BD%8E%E7%B2%89%E9%BB%91%E9%A9%AC%E7%88%86%E6%96%87%E6%A6%9C%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fnotes%2Fbreakout%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.notes.breakout.list%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E4%BD%8E%E7%B2%89%E9%BB%91%E9%A9%AC%E7%88%86%E6%96%87%E6%A6%9C%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

小红书的接口：[小红书图片搜索](https://dataxapi.com/zh/apis/xiaohongshu/images/search/)、[小红书笔记详情](https://dataxapi.com/zh/apis/xiaohongshu/notes/get/)、[小红书评论回复](https://dataxapi.com/zh/apis/xiaohongshu/comments/replies/list/)、[小红书笔记评论](https://dataxapi.com/zh/apis/xiaohongshu/notes/comments/list/)、[小红书笔记搜索](https://dataxapi.com/zh/apis/xiaohongshu/notes/search/)、[小红书话题笔记](https://dataxapi.com/zh/apis/xiaohongshu/topics/notes/list/)、[小红书话题详情](https://dataxapi.com/zh/apis/xiaohongshu/topics/get/)、[小红书热点](https://dataxapi.com/zh/apis/xiaohongshu/trends/list/)、[小红书用户资料](https://dataxapi.com/zh/apis/xiaohongshu/users/get/)、[小红书用户笔记](https://dataxapi.com/zh/apis/xiaohongshu/users/notes/list/)、[小红书用户搜索](https://dataxapi.com/zh/apis/xiaohongshu/users/search/)、[小红书搜索框联想词](https://dataxapi.com/zh/apis/xiaohongshu/keywords/related/)、[小红书视频笔记详情（视频地址和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/get/)、[小红书视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/xiaohongshu/videos/transcript/get/)、[小红书无水印原图和实况图下载地址](https://dataxapi.com/zh/apis/xiaohongshu/notes/media/get/)、[小红书无水印视频下载地址（各档清晰度和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/media/get/)、[小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/)、[小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get/)、[小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get/)、[小红书低粉黑马爆文榜](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list/)

小红书蒲公英的接口：[小红书蒲公英关键词逐日搜索指数](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/history/)、[小红书蒲公英关联词](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/related/)、[小红书蒲公英博主搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/search/)、[小红书蒲公英博主详情](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/get/)、[小红书蒲公英博主粉丝画像](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/audience/get/)、[小红书蒲公英博主数据表现](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/metrics/)、[小红书蒲公英博主笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list/)、[小红书蒲公英博主粉丝趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history/)、[小红书蒲公英相似博主](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/related/)、[小红书蒲公英内容广场热门笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/trending/)、[小红书蒲公英博主合作成本和数据概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/metrics/)、[小红书蒲公英博主粉丝概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/)、[小红书蒲公英博主核心数据趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/history/)、[小红书蒲公英笔记数据](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/get/)、[小红书蒲公英内容广场搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search/)、[小红书蒲公英关键词大盘](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/metrics/)、[小红书蒲公英直播买手搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/live_creators/search/)

小红书商城的接口：[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[小红书店铺详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/get/)、[小红书店铺在售商品](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list/)

相关：[小红书的全部接口](https://dataxapi.com/zh/apis/xiaohongshu/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[低粉爆文对象的字段](https://dataxapi.com/zh/docs/objects/breakout_note/)

## 常见问题

### 小红书低粉黑马爆文榜 API 多少钱？

$0.0150 一次。单次最高扣费 $0.0150。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 50 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-01 06:16 UTC。目录修订号 7dca118fb25c8e0c。 [网页版](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list/)
