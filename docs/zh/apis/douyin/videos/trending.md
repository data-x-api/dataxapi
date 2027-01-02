# 抖音视频榜 API

取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数。每次约 9 条，最多 10 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/douyin/videos/trending`
- 编号：`douyin.videos.trending`
- 也叫：抖音低粉爆款榜、抖音热门视频榜、抖音爆款视频、抖音高完播率榜、抖音高点赞率榜、抖音高涨粉率榜
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页最多 10 条, 一页，带翻下一页的游标
- 返回标准的内容结构，各平台相同
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=douyin.videos.trending)
- 英文名：[Douyin trending videos API](https://dataxapi.com/apis/douyin/videos/trending/)

## 能拿到什么

2026-10-12 18:44 UTC 录制的样例，不随输入变化。名称已脱敏，— 表示样例中没有该值。

| 标题或正文 | 作者 | 赞 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 对抗路选手… | 小… | 3,791,034 | 107,542,051 | 2026-10-10 12:20 |
| 谁的小时候还没有个八音盒的生日礼物了 八音盒pro plus m… | 大… | 1,133,508 | 27,009,178 | 2026-10-05 10:09 |
| 日常“挂壁” 不是在八卦 就是在八卦的… | 牛… | 1,962,890 | 36,065,853 | 2026-10-08 13:39 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `board` | 文本 |  | 选哪个榜：低粉爆款、高点赞率、高完播率、高涨粉率。取值：`low_fan`（默认）、`high_like`、`high_completion`、`high_follow`。示例：`low_fan`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 9 向上取整翻页，最多 10 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

从低粉榜复查一批作品

用 board=low_fan 取榜单。每批最多 20 个不同作品号填 ids，在返回情况里填每批实际成功项数。末批较小时，另填每天末批的成功项数。次日按作品号核互动和评论，点赞者地域不能当粉丝画像。

滚动热门内容筛选 · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

抖音视频榜 (douyin.videos.trending) · 每天榜单页数 × 天数 · $0.002/页 · 空页预算 $0.002 · 单次上限 $0.002

抖音批量作品详情 (douyin.videos.batch.get) · 每天批数 × 天数 · 每项 $0.00115，每次最低 $0.0015 · 空页预算 $0 · 单次上限 $0.023

抖音视频评论 (douyin.videos.comments.list) · 每天评论总页数 × 天数 · $0.002/页 · 空页预算 $0.002 · 单次上限 $0.002

按默认数量，整单估算 $0.0055，预算上限 $0.027。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

一天取榜单和评论各一页，详情两批分别成功 20 项和 1 项。只累加详情批次，榜单和评论各计一次。 $0.002 × 2 + $0.023 + $0.0015 = $0.0285

## 返回字段

`data.items` 是内容对象的列表。稳定：字段只增不改。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取详情的接口。 | `compact` | 有 |
| `url` | 链接 | 能直接打开的链接。 | `compact` | 有 |
| `type` | 文本 | 内容形态。取值：`video`、`image`、`text`、`article`。 | `compact` | 有 |
| `title` | 文本 | 标题。 | `compact` | 这个接口不提供 |
| `text` | 文本 | 正文。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `lang` | 文本 | 正文的语言。 | `standard` | 这个接口不提供 |
| `published_at` | 时间 | 发布时间。 | `compact` | 有 |
| `author` | 对象 | 作者。 | `compact` | 有 |
| `author.id` | 文本 | 作者的账号编号。 | `compact` | 这个接口不提供 |
| `author.username` | 文本 | 作者的账号名。 | `compact` | 这个接口不提供 |
| `author.name` | 文本 | 作者的显示名。 | `compact` | 有 |
| `author.avatar_url` | 链接 | 作者头像。 | `standard` | 有 |
| `author.verified` | 是否 | 作者是否认证。 | `standard` | 这个接口不提供 |
| `author.followers` | 整数 | 作者的粉丝数。 | `standard` | 有 |
| `metrics` | 对象 | 互动数。 | `compact` | 有 |
| `metrics.likes` | 整数 | 点赞数。 | `compact` | 有 |
| `metrics.comments` | 整数 | 评论数。 | `compact` | 这个接口不提供 |
| `metrics.shares` | 整数 | 分享数。 | `compact` | 这个接口不提供 |
| `metrics.favorites` | 整数 | 收藏数。 | `compact` | 这个接口不提供 |
| `metrics.views` | 整数 | 播放或阅读数。 | `compact` | 有 |
| `metrics.reposts` | 整数 | 转发数。 | `compact` | 平台没有 |
| `images` | 链接列表 | 图片地址。 | `standard` | 这个接口不提供 |
| `hashtags` | 文本列表 | 话题标签，不带 #。 | `standard` | 这个接口不提供 |
| `mentions` | 对象列表 | 正文里提及的账号。 | `standard` | 这个接口不提供 |
| `mentions[].id` | 文本 | 账号编号。 | `standard` | 这个接口不提供 |
| `mentions[].username` | 文本 | 账号名。 | `standard` | 这个接口不提供 |
| `mentions[].name` | 文本 | 显示名。 | `standard` | 这个接口不提供 |
| `is_pinned` | 是否 | 是否被作者置顶。 | `standard` | 这个接口不提供 |
| `post_id` | 文本 | 它回复的那条内容所在的主帖编号；不是回复则为 null。 | `compact` | 平台没有 |
| `parent_id` | 文本 | 它直接回复的那一条的编号；不是回复则为 null。 | `compact` | 平台没有 |
| `root_id` | 文本 | 所在回复串里第一层那一条的编号。 | `compact` | 平台没有 |
| `ext.new_followers` | 整数 | 这条内容带来的新增粉丝数。 | `full` | 有 |
| `ext.like_rate` | 数字 | 点赞率：点赞数除以播放数，0 到 1。 | `full` | 有 |
| `ext.follow_rate` | 数字 | 涨粉率：新增粉丝数除以播放数，0 到 1。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 324 B、`standard` 479 B、`full` 552 B（按 2026-10-12 18:44 UTC 录下的那次返回量的）。

## 翻页

每页约 9 条，最多 10 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 10 页，每翻一页按一次调用收费（$0.002），最多 $0.02。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

结果来自共享快照，每 10 分钟更新一次；`meta.cached` 会标明，`meta.fetched_at` 是取数时间。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 10 页：一次请求最多 $0.0200；带 `X-Max-Price` 时只翻它够的页数 |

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
curl "https://api.dataxapi.com/v1/douyin/videos/trending" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.trending()
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.videos.trending();
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call douyin.videos.trending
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `douyin.videos.trending`。

## 返回

### 200

取自 2026-10-12 18:44 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 5.0 KB（精简 3.7 KB，完整 5.7 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "80fea416-3374-403d-9b4a-ab4ce03a74d1",
  "data": {
    "items": [
      {
        "id": "7475660590366390521",
        "url": "https://www.douyin.com/video/7475660590366390521",
        "type": "video",
        "text": "周末露营这件事，越简单越好",
        "published_at": "2026-10-10T12:20:55.000Z",
        "author": {
          "name": "一颗柠檬糖",
          "avatar_url": "https://p3-pc.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-avt-0015_7b73d10dffb6191146d5.jpeg",
          "followers": 55851
        },
        "metrics": { "likes": 3791034, "views": 107542051 }
      },
      // … 另有 8 条
    ]
  },
  "page": {
    "next_cursor": "c1.PS5xQIrRah1Rwpe_Lxpsf-0eRwDcLjLeBBPJXPIo",
    "cursor_expires_at": "2026-10-12T19:44:17.000Z",
    "has_more": true,
    "returned": 9
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.trending",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:44:17.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "capability",
      "lang": "capability",
      "author.id": "capability",
      "author.username": "capability",
      "author.verified": "capability",
      "metrics.comments": "capability",
      "metrics.shares": "capability",
      "metrics.favorites": "capability",
      "metrics.reposts": "platform",
      "images": "capability",
      "hashtags": "capability",
      "mentions": "capability",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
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

取自 2026-10-12 18:44 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 816 B（精简 816 B，完整 816 B）。

```jsonc
{
  "code": "ok",
  "request_id": "62db02e0-dac4-4827-9f90-f1abc386ead5",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.trending",
    "result_status": "empty",
    "fetched_at": "2026-10-12T18:44:17.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "capability",
      "lang": "capability",
      "author.id": "capability",
      "author.username": "capability",
      "author.verified": "capability",
      "metrics.comments": "capability",
      "metrics.shares": "capability",
      "metrics.favorites": "capability",
      "metrics.reposts": "platform",
      "images": "capability",
      "hashtags": "capability",
      "mentions": "capability",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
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
  "request_id": "30ae048a-d6a4-4805-a74c-66b727980454",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "board must be one of low_fan, high_like, high_completion, high_follow"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "8b4a6b0c-1355-46cd-9d3e-2bc782016ee0",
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
  "request_id": "3c83fc7a-4339-426e-ba51-a1f4eea05d16",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

这份录制的返回：平台原始 JSON 5,411 token，DataXAPI 的 JSON 1,791 token，AI 通过 DataXAPI 的 MCP 读到 1,142 token，少 79%（2026-11-06 统计）。

[这份示例的 JSON 文件](https://dataxapi.com/apis/douyin/videos/trending.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `douyin.videos.trending`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/douyin/videos/trending.md，然后帮我用 DataXAPI 的接口 douyin.videos.trending（抖音视频榜）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fvideos%2Ftrending.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.videos.trending%EF%BC%88%E6%8A%96%E9%9F%B3%E8%A7%86%E9%A2%91%E6%A6%9C%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fdouyin%2Fvideos%2Ftrending.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20douyin.videos.trending%EF%BC%88%E6%8A%96%E9%9F%B3%E8%A7%86%E9%A2%91%E6%A6%9C%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/)、[微信公众号低粉爆文榜](https://dataxapi.com/zh/apis/wechat_mp/articles/trending/)、[Reddit 热门帖子](https://dataxapi.com/zh/apis/reddit/posts/trending/)

抖音的接口：[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/)、[抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/)、[抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/)、[抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/)、[抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/)、[抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/)、[抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/)、[抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/)、[抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/)、[抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/)、[抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/)、[抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending/)、[抖音搜索框联想词](https://dataxapi.com/zh/apis/douyin/keywords/related/)、[抖音直播搜索](https://dataxapi.com/zh/apis/douyin/lives/search/)、[抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search/)、[抖音音乐搜索](https://dataxapi.com/zh/apis/douyin/music/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get/)、[抖音音乐详情（背景音乐 MP3 和使用人数）](https://dataxapi.com/zh/apis/douyin/music/get/)、[抖音直播间状态](https://dataxapi.com/zh/apis/douyin/live/rooms/get/)、[抖音同款音乐作品](https://dataxapi.com/zh/apis/douyin/tracks/videos/list/)、[抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/)、[抖音热词上榜历史](https://dataxapi.com/zh/apis/douyin/trends/history/list/)、[抖音热门视频评论关键词](https://dataxapi.com/zh/apis/douyin/videos/comment_keywords/list/)、[抖音热门视频点赞者省份分布](https://dataxapi.com/zh/apis/douyin/videos/like_provinces/list/)、[抖音批量作品详情](https://dataxapi.com/zh/apis/douyin/videos/batch/get/)、[抖音批量作者资料](https://dataxapi.com/zh/apis/douyin/users/batch/get/)、[抖音用户视频（备用版）](https://dataxapi.com/zh/apis/douyin/backup/users/videos/list/)、[抖音视频搜索（备用版）](https://dataxapi.com/zh/apis/douyin/backup/videos/search/)

抖音巨量算数的接口：[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)、[抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数达人粉丝画像](https://dataxapi.com/zh/apis/douyin/index/creators/audience/get/)、[抖音巨量算数达人核心指标](https://dataxapi.com/zh/apis/douyin/index/creators/metrics/)、[抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/)、[抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/)、[抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/)、[抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)

抖音星图的接口：[抖音星图达人商业报价](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get/)、[抖音星图达人搜索](https://dataxapi.com/zh/apis/douyin/xingtu/creators/search/)、[抖音星图达人资料](https://dataxapi.com/zh/apis/douyin/xingtu/creators/get/)、[抖音星图达人粉丝画像](https://dataxapi.com/zh/apis/douyin/xingtu/creators/audience/get/)、[抖音星图达人传播数据](https://dataxapi.com/zh/apis/douyin/xingtu/creators/metrics/)、[抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list/)、[抖音星图达人内容热词](https://dataxapi.com/zh/apis/douyin/xingtu/creators/keywords/get/)、[抖音星图达人星图指数](https://dataxapi.com/zh/apis/douyin/xingtu/creators/scores/get/)、[抖音星图达人内容分布](https://dataxapi.com/zh/apis/douyin/xingtu/creators/content_mix/get/)、[抖音星图达人转化能力](https://dataxapi.com/zh/apis/douyin/xingtu/creators/conversion/get/)、[抖音星图营销活动日历](https://dataxapi.com/zh/apis/douyin/xingtu/campaigns/list/)、[抖音星图视频数据报告（播放量、完播率）](https://dataxapi.com/zh/apis/douyin/xingtu/videos/get/)、[抖音星图达人粉丝画像（备用版）](https://dataxapi.com/zh/apis/douyin/xingtu/backup/creators/audience/get/)

单独成页的取值：[抖音低粉爆款榜 API](https://dataxapi.com/zh/apis/douyin/videos/trending/low_fan/)、[抖音高点赞率榜 API](https://dataxapi.com/zh/apis/douyin/videos/trending/high_like/)、[抖音高完播率榜 API](https://dataxapi.com/zh/apis/douyin/videos/trending/high_completion/)、[抖音高涨粉率榜 API](https://dataxapi.com/zh/apis/douyin/videos/trending/high_follow/)

相关：[抖音的全部接口](https://dataxapi.com/zh/apis/douyin/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[这件事在 3 个平台上的对照](https://dataxapi.com/zh/roles/posts-trending/)、[内容对象的字段](https://dataxapi.com/zh/docs/objects/post/)

## 常见问题

### 抖音视频榜 API 多少钱？

$0.0020 一次。一次调用（一页）最高扣费 $0.0020。带 limit 一次请求最多翻 10 页、$0.0200。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页约 9 条，最多 10 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 10 页，每翻一页按一次调用收费（$0.002），最多 $0.02。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/douyin/videos/trending/)
