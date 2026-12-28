# Reddit 社区帖子 API

按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排。最高分默认是最近一天里的，用 window 可改成最近一周、一个月、一年或历来最高。每次最多 25 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/reddit/subreddits/posts/list`
- 编号：`reddit.subreddits.posts.list`
- 也叫：subreddit 帖子、Reddit 版块帖子
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 25 条, 一页，带翻下一页的游标
- 返回标准的内容结构，各平台相同
- `id` 就在链接里：`reddit.com/r/<id>/comments/1nnrvkr/`。
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=reddit.subreddits.posts.list&params=%7B%22id%22%3A%22nasa%22%7D)
- 英文名：[Reddit community posts API](https://dataxapi.com/apis/reddit/subreddits/posts/list/)

## 能拿到什么

2026-10-12 18:46 UTC 录制的样例，不随输入变化。名称已脱敏，— 表示样例中没有该值。

| 标题或正文 | 作者 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| FB marketplace Nasa Fi… | Z… | 30 | 2026-10-11 22:55 |
| NASA Artemis and CLPS lunar miss… | t… | 1 | 2026-10-12 12:59 |
| Vintage Apollo 11 phot… | O… | 4 | 2026-10-11 22:08 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 社区名，不带 r/。示例：`nasa`。 |
| `sort` | 文本 |  | 按热门、最新或最高分排；最高分默认只排最近一天发的帖子，别的时间段用 window。取值：`hot`（默认）、`latest`、`popular`。示例：`hot`。 |
| `window` | 文本 |  | 最高分排序（sort=popular）排哪段时间里发的帖子：最近 24 小时、7 天、30 天、365 天，或 all 历来；不写是最近 24 小时。只能和 sort=popular 一起用。取值：`24h`、`7d`、`30d`、`365d`、`all`。示例：`all`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 25 向上取整翻页，最多 4 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

`sort=hot` 和 `window` 不能一起带。

`sort=latest` 和 `window` 不能一起带。

## 返回字段

`data.items` 是内容对象的列表。稳定：字段只增不改。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取详情的接口。 | `compact` | 有 |
| `url` | 链接 | 能直接打开的链接。 | `compact` | 有 |
| `type` | 文本 | 内容形态。取值：`video`、`image`、`text`、`article`。 | `compact` | 这个接口不提供 |
| `title` | 文本 | 标题。 | `compact` | 有 |
| `text` | 文本 | 正文。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `lang` | 文本 | 正文的语言。 | `standard` | 这个接口不提供 |
| `published_at` | 时间 | 发布时间。 | `compact` | 有 |
| `author` | 对象 | 作者。 | `compact` | 有 |
| `author.id` | 文本 | 作者的账号编号。 | `compact` | 有 |
| `author.username` | 文本 | 作者的账号名。 | `compact` | 有 |
| `author.name` | 文本 | 作者的显示名。 | `compact` | 平台没有 |
| `author.avatar_url` | 链接 | 作者头像。 | `standard` | 这个接口不提供 |
| `author.verified` | 是否 | 作者是否认证。 | `standard` | 这个接口不提供 |
| `author.followers` | 整数 | 作者的粉丝数。 | `standard` | 这个接口不提供 |
| `metrics` | 对象 | 互动数。 | `compact` | 有 |
| `metrics.likes` | 整数 | 点赞数。 | `compact` | 平台没有 |
| `metrics.comments` | 整数 | 评论数。 | `compact` | 有 |
| `metrics.shares` | 整数 | 分享数。 | `compact` | 这个接口不提供 |
| `metrics.favorites` | 整数 | 收藏数。 | `compact` | 平台没有 |
| `metrics.views` | 整数 | 播放或阅读数。 | `compact` | 这个接口不提供 |
| `metrics.reposts` | 整数 | 转发数。 | `compact` | 平台没有 |
| `images` | 链接列表 | 图片地址。 | `standard` | 这个接口不提供 |
| `hashtags` | 文本列表 | 话题标签，不带 #。 | `standard` | 平台没有 |
| `mentions` | 对象列表 | 正文里提及的账号。 | `standard` | 这个接口不提供 |
| `mentions[].id` | 文本 | 账号编号。 | `standard` | 这个接口不提供 |
| `mentions[].username` | 文本 | 账号名。 | `standard` | 这个接口不提供 |
| `mentions[].name` | 文本 | 显示名。 | `standard` | 这个接口不提供 |
| `is_pinned` | 是否 | 是否被作者置顶。 | `standard` | 这个接口不提供 |
| `post_id` | 文本 | 它回复的那条内容所在的主帖编号；不是回复则为 null。 | `compact` | 平台没有 |
| `parent_id` | 文本 | 它直接回复的那一条的编号；不是回复则为 null。 | `compact` | 平台没有 |
| `root_id` | 文本 | 所在回复串里第一层那一条的编号。 | `compact` | 平台没有 |
| `ext.score` | 整数 | 得分：赞成票减反对票，不是点赞数。 | `full` | 有 |
| `ext.upvote_ratio` | 数字 | 赞成票占全部投票的比例，0 到 1。 | `full` | 有 |
| `ext.subreddit` | 文本 | 所在社区的名字，不带 r/；发在作者个人主页的帖子为 null。 | `full` | 有 |
| `ext.link` | 链接 | 链接帖指向的地址；纯文字帖为 null。 | `full` | 有 |
| `ext.nsfw` | 是否 | 是否标为成人内容。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 415 B、`standard` 434 B、`full` 584 B（按 2026-10-12 18:46 UTC 录下的那次返回量的）。

## 翻页

每页 25 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 4 页，每翻一页按一次调用收费（$0.002），最多 $0.008。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 4 页：一次请求最多 $0.0080；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2026-12-28 15:23 UTC，按价目版本 192，2026-12-28 09:47 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

分不清“社区不存在”和“社区里没有帖子”：两种情况都返回空结果，不返回 404。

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
curl -G "https://api.dataxapi.com/v1/reddit/subreddits/posts/list" \
  --data-urlencode "id=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.reddit.subreddits.posts.list(id="nasa")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.reddit.subreddits.posts.list({ id: "nasa" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call reddit.subreddits.posts.list id=nasa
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `reddit.subreddits.posts.list`。

## 返回

### 200

取自 2026-10-12 18:46 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 10.6 KB（精简 10.3 KB，完整 14.0 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "8aca9fc8-1dcf-4376-b3b7-53b23410d633",
  "data": {
    "items": [
      {
        "id": "t3_kzt94p0",
        "url": "https://www.reddit.com/r/CampingGear/comments/kzt94p0/",
        "title": "Everything I pack for weekend hiking",
        "text": null,
        "published_at": "2026-10-11T22:55:35.000Z",
        "author": { "id": "t2_r16o43qe", "username": "northside_coffee" },
        "metrics": { "comments": 30 }
      },
      // … 另有 22 条
    ]
  },
  "page": {
    "next_cursor": "c1.hRcxbGrCtdeZGY8TMmrXkaAVa7PZGXqRn3jxs2Eq",
    "cursor_expires_at": "2026-10-12T19:46:27.000Z",
    "has_more": true,
    "returned": 23
  },
  "warnings": [],
  "meta": {
    "capability": "reddit.subreddits.posts.list",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:46:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "metrics.likes": "platform",
      "metrics.favorites": "platform",
      "metrics.views": "capability",
      "metrics.reposts": "platform",
      "author.name": "platform",
      "author.verified": "capability",
      "author.followers": "capability",
      "hashtags": "platform",
      "mentions": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform",
      "type": "capability",
      "lang": "capability",
      "author.avatar_url": "capability",
      "metrics.shares": "capability",
      "images": "capability",
      "is_pinned": "capability"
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

取自 2026-10-12 18:46 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 875 B（精简 875 B，完整 875 B）。

```jsonc
{
  "code": "ok",
  "request_id": "0021118c-922a-454d-a0a1-12afd39f388e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "reddit.subreddits.posts.list",
    "result_status": "empty",
    "fetched_at": "2026-10-12T18:46:29.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "metrics.likes": "platform",
      "metrics.favorites": "platform",
      "metrics.views": "capability",
      "metrics.reposts": "platform",
      "author.name": "platform",
      "author.verified": "capability",
      "author.followers": "capability",
      "hashtags": "platform",
      "mentions": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform",
      "type": "capability",
      "lang": "capability",
      "author.avatar_url": "capability",
      "metrics.shares": "capability",
      "images": "capability",
      "is_pinned": "capability"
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
  "request_id": "b3b08825-07c2-41da-9485-dd6a95c70eb6",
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
  "request_id": "122e264c-e5c3-4f7b-9233-a9c3aa0eedf4",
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
  "request_id": "b7217dd4-506b-48b5-8888-ac2a66fad055",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

这份录制的返回：平台原始 JSON 7,134 token，DataXAPI 的 JSON 3,365 token，AI 通过 DataXAPI 的 MCP 读到 3,194 token，少 55%（2026-11-06 统计）。

[这份示例的 JSON 文件](https://dataxapi.com/apis/reddit/subreddits/posts/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `reddit.subreddits.posts.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/reddit/subreddits/posts/list.md，然后帮我用 DataXAPI 的接口 reddit.subreddits.posts.list（Reddit 社区帖子）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Freddit%2Fsubreddits%2Fposts%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20reddit.subreddits.posts.list%EF%BC%88Reddit%20%E7%A4%BE%E5%8C%BA%E5%B8%96%E5%AD%90%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Freddit%2Fsubreddits%2Fposts%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20reddit.subreddits.posts.list%EF%BC%88Reddit%20%E7%A4%BE%E5%8C%BA%E5%B8%96%E5%AD%90%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[X 社群帖子](https://dataxapi.com/zh/apis/x/communities/posts/list/)

其他平台的社交媒体数据：[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list/)、[B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get/)、[B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/)、[B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)、[抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/)、[抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/)、[抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/)、[抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/)、[抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/)、[抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending/)、[快手用户作品](https://dataxapi.com/zh/apis/kuaishou/users/videos/list/)、[快手作品详情](https://dataxapi.com/zh/apis/kuaishou/videos/get/)、[快手视频搜索](https://dataxapi.com/zh/apis/kuaishou/videos/search/)、[Telegram 频道消息](https://dataxapi.com/zh/apis/telegram/channels/messages/list/)

Reddit的接口：[Reddit 帖子评论](https://dataxapi.com/zh/apis/reddit/posts/comments/list/)、[Reddit 帖子详情](https://dataxapi.com/zh/apis/reddit/posts/get/)、[Reddit 帖子搜索](https://dataxapi.com/zh/apis/reddit/posts/search/)、[Reddit 热门帖子](https://dataxapi.com/zh/apis/reddit/posts/trending/)、[Reddit 社区帖子](https://dataxapi.com/zh/apis/reddit/subreddits/posts/list/)、[Reddit 趋势搜索词](https://dataxapi.com/zh/apis/reddit/trends/list/)、[Reddit 用户资料](https://dataxapi.com/zh/apis/reddit/users/get/)、[Reddit 用户帖子](https://dataxapi.com/zh/apis/reddit/users/posts/list/)、[Reddit 社区资料](https://dataxapi.com/zh/apis/reddit/subreddits/get/)、[Reddit 用户活跃社区](https://dataxapi.com/zh/apis/reddit/users/subreddits/list/)、[Reddit 视频字幕](https://dataxapi.com/zh/apis/reddit/posts/transcript/get/)、[Reddit 社区内搜索](https://dataxapi.com/zh/apis/reddit/subreddits/posts/search/)、[Reddit 用户评论](https://dataxapi.com/zh/apis/reddit/users/comments/list/)

怎么做和常见问题：[GummySearch 的 Reddit 产品已关停，Reddit 研究现在用什么（2026）](https://dataxapi.com/zh/answers/gummysearch-alternative-reddit/)、[怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？（2026）](https://dataxapi.com/zh/answers/reddit-top-posts-all-time/)

相关：[Reddit的全部接口](https://dataxapi.com/zh/apis/reddit/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[这件事在 2 个平台上的对照](https://dataxapi.com/zh/roles/communities-posts-list/)、[内容对象的字段](https://dataxapi.com/zh/docs/objects/post/)

## 常见问题

### Reddit 社区帖子 API 多少钱？

$0.0020 一次。一次调用（一页）最高扣费 $0.0020。带 limit 一次请求最多翻 4 页、$0.0080。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 25 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 4 页，每翻一页按一次调用收费（$0.002），最多 $0.008。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

分不清“社区不存在”和“社区里没有帖子”：两种情况都返回空结果，不返回 404。

---

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/reddit/subreddits/posts/list/)
