# 微博用户资料 API

按用户编号取微博用户资料：昵称、简介、头像、是否认证和认证说明、粉丝数、关注数、微博数，主页上的转评赞总数、获赞总数，性别和地区。每次取一个对象；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/weibo/users/get`
- 编号：`weibo.users.get`
- 也叫：微博博主资料、微博账号信息、微博作者主页
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个账号对象
- 返回标准的账号结构，各平台相同
- 没有用户编号？[微博用户搜索](https://dataxapi.com/zh/apis/weibo/users/search/) → `id` · 两步各调一次共 $0.0040
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=weibo.users.get&params=%7B%22id%22%3A%222803301701%22%7D)
- 英文名：[Weibo user profile API](https://dataxapi.com/apis/weibo/users/get/)

## 能拿到什么

2026-10-12 18:59 UTC 录制的样例，不随输入变化。名称已脱敏，— 表示样例中没有该值。

| 字段 | 结果 |
| --- | --- |
| 名称 | 小… |
| 粉丝 | 28,474,088 |
| 作品 | 29,919 |
| 关注 | 597 |

## 实测：隔几天查两次，看出一个号的真实互动

一次查询只有总数，查两次相减才看得出最近怎么样。同一个中央媒体号，2026-11-29 和 12-02 各查一次，中间约 3.2 天，加 `view=full`：

| 看什么 | 11-29 | 12-02 | 增加 |
| --- | --- | --- | --- |
| 粉丝 `metrics.followers` | 158,273,336 | 158,283,787 | 10,451 |
| 微博数 `metrics.posts` | 155,931 | 156,085 | 154 |
| 转评赞总数 `ext.interactions` | 4,014,276,034 | 4,015,826,440 | 1,550,406 |
| 其中转发 `ext.reposts_received` | 1,199,536,382 | 1,200,384,990 | 848,608 |
| 其中评论 `ext.comments_received` | 277,987,452 | 278,073,987 | 86,535 |

这样算下来，它一天发约 48 条，三天多涨了 155 万次互动，一半以上是转发。粉丝有 1.58 亿，这几天净增 1 万出头：挑合作账号时，近期互动比粉丝总数更能说明问题。

给一批账号做周报，每个号每周查一次就够。100 个号一个月查 4 次，合计 $0.80。每次把取数时间一起存，相减时才知道隔了几天。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 用户编号（uid），一串数字，就是主页链接 weibo.com/u/ 后面的数字。示例：`2803301701`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个账号对象。稳定：字段只增不改。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号。 | `compact` | 有 |
| `username` | 文本 | 账号名。 | `compact` | 平台没有 |
| `name` | 文本 | 显示名。 | `compact` | 有 |
| `url` | 链接 | 主页链接。 | `compact` | 有 |
| `bio` | 文本 | 简介。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `avatar_url` | 链接 | 头像。 | `standard` | 有 |
| `verified` | 是否 | 是否认证。 | `standard` | 有 |
| `created_at` | 时间 | 账号创建时间。 | `standard` | 这个接口不提供 |
| `metrics` | 对象 | 账号的数字。 | `compact` | 有 |
| `metrics.followers` | 整数 | 粉丝数。 | `compact` | 有 |
| `metrics.following` | 整数 | 关注数。 | `compact` | 有 |
| `metrics.posts` | 整数 | 发布的内容数。 | `compact` | 有 |
| `ext.interactions` | 整数 | 转评赞总数：主页上显示的那个数，是下面转发、评论、获赞三个数之和。 | `full` | 有 |
| `ext.likes` | 整数 | 获赞总数，主页上显示的那个数：微博得到的赞，加上评论得到的赞。 | `full` | 有 |
| `ext.comments_received` | 整数 | 全部微博收到的评论总数。 | `full` | 有 |
| `ext.reposts_received` | 整数 | 全部微博被转发的总次数。 | `full` | 有 |
| `ext.verified_type` | 文本 | 认证类型：person 个人认证（橙 V、金 V），organization 机构认证（蓝 V：企业、媒体、政府等）；未认证为 null。取值：`person`、`organization`。 | `full` | 有 |
| `ext.verified_reason` | 文本 | 认证说明，平台的原话（如某品牌的“官方微博”、个人的“数码博主”）；没有则为 null。 | `full` | 有 |
| `ext.gender` | 文本 | 资料里填的性别：female 女、male 男。取值：`female`、`male`。 | `full` | 有 |
| `ext.location` | 文本 | 资料里自己填的地区（如“北京”“广东 深圳”；没填时平台写“其他”），不是 IP 属地。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 178 B、`standard` 347 B、`full` 566 B（按 2026-10-12 18:59 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

返回 404 `not_found`。报错里的 `charged` 和 `amount` 写明这次扣了多少。`reason` 写明是哪一种：`not_found`（不存在）或 `private_or_deleted`（私密或已删除）。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 以返回里的 charged 字段为准 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
| 401 | `unauthorized` | 没有带凭证，或凭证无效、已停用、已过期 | 未扣费 | 不能 |
| 402 | `insufficient_balance` | 余额不足 | 未扣费 | 改了再试 |
| 402 | `key_budget_exceeded` | 超出这把 Key 的金额上限 | 未扣费 | 改了再试 |
| 402 | `run_budget_exceeded` | 超出这一轮任务的金额或次数上限 | 未扣费 | 不能 |
| 403 | `account_suspended` | 账户已停用 | 未扣费 | 不能 |
| 403 | `forbidden` | 这个凭证不能带这个选项 | 未扣费 | 不能 |
| 403 | `key_scope_denied` | 这把 Key 不能调用这个接口 | 未扣费 | 不能 |
| 404 | `not_found` | 对象不存在、私密或已删除 | 以返回里的 charged 字段为准 | 不能 |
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
curl -G "https://api.dataxapi.com/v1/weibo/users/get" \
  --data-urlencode "id=2803301701" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.weibo.users.get(id="2803301701")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.weibo.users.get({ id: "2803301701" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call weibo.users.get id=2803301701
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `weibo.users.get`。

## 返回

### 200

取自 2026-10-12 18:59 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 707 B（精简 538 B，完整 926 B）。

```jsonc
{
  "code": "ok",
  "request_id": "8f2a4510-c507-46b5-a942-48906e205e8f",
  "data": {
    "item": {
      "id": "7797308903",
      "name": "阿杰爱折腾",
      "url": "https://weibo.com/u/7797308903",
      "bio": "在上海，周末都在山里",
      "avatar_url": "https://tvax1.sinaimg.cn/crop.0.0.512.512.180/1y4HJf7TTSnLAcWHpwLmytSZ.jpg",
      "verified": true,
      "metrics": { "followers": 28474088, "following": 597, "posts": 29919 }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.users.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:59:37.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "username": "platform", "created_at": "capability" },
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
  "request_id": "be93a405-c5b8-4a06-ab44-ba552abce1eb",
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
  "request_id": "91a3d825-6384-46ce-9eca-28ae1a448954",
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

### 404

按规范写的示例，不是录下的返回。

```json
{
  "code": "not_found",
  "request_id": "d2f1ae2c-2730-4b03-93ae-208b280923e4",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.002",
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
  "request_id": "acfa7036-01d0-4e2c-bbfd-abd0fed87bd0",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

这份录制的返回：平台原始 JSON 908 token，DataXAPI 的 JSON 243 token，AI 通过 DataXAPI 的 MCP 读到 108 token，少 88%（2026-11-06 统计）。

[这份示例的 JSON 文件](https://dataxapi.com/apis/weibo/users/get.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `weibo.users.get`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/weibo/users/get.md，然后帮我用 DataXAPI 的接口 weibo.users.get（微博用户资料）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweibo%2Fusers%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20weibo.users.get%EF%BC%88%E5%BE%AE%E5%8D%9A%E7%94%A8%E6%88%B7%E8%B5%84%E6%96%99%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fweibo%2Fusers%2Fget.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20weibo.users.get%EF%BC%88%E5%BE%AE%E5%8D%9A%E7%94%A8%E6%88%B7%E8%B5%84%E6%96%99%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get/)、[抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/)、[快手用户资料](https://dataxapi.com/zh/apis/kuaishou/users/get/)、[Telegram 频道资料](https://dataxapi.com/zh/apis/telegram/channels/get/)、[Facebook 主页资料](https://dataxapi.com/zh/apis/facebook/pages/get/)、[LinkedIn 公司主页](https://dataxapi.com/zh/apis/linkedin/companies/get/)、[Threads 用户资料](https://dataxapi.com/zh/apis/threads/users/get/)、[Instagram 用户资料](https://dataxapi.com/zh/apis/instagram/users/get/)、[TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/)、[X 用户资料](https://dataxapi.com/zh/apis/x/users/get/)、[小红书用户资料](https://dataxapi.com/zh/apis/xiaohongshu/users/get/)、[YouTube 频道资料](https://dataxapi.com/zh/apis/youtube/channels/get/)、[微信视频号账号资料](https://dataxapi.com/zh/apis/wechat_channels/users/get/)、[微信公众号资料](https://dataxapi.com/zh/apis/wechat_mp/accounts/get/)、[微信视频号账号资料（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/users/get/)、[Reddit 用户资料](https://dataxapi.com/zh/apis/reddit/users/get/)、[知乎用户资料](https://dataxapi.com/zh/apis/zhihu/users/get/)、[LinkedIn 个人主页](https://dataxapi.com/zh/apis/linkedin/users/get/)

微博的接口：[微博评论回复](https://dataxapi.com/zh/apis/weibo/comments/replies/list/)、[微博评论](https://dataxapi.com/zh/apis/weibo/posts/comments/list/)、[微博详情](https://dataxapi.com/zh/apis/weibo/posts/get/)、[微博视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/weibo/posts/transcript/get/)、[微博点赞用户](https://dataxapi.com/zh/apis/weibo/posts/likers/list/)、[微博实时搜索](https://dataxapi.com/zh/apis/weibo/posts/search/)、[微博热搜榜](https://dataxapi.com/zh/apis/weibo/trends/list/)、[微博用户粉丝列表](https://dataxapi.com/zh/apis/weibo/users/followers/list/)、[微博用户资料](https://dataxapi.com/zh/apis/weibo/users/get/)、[微博用户微博](https://dataxapi.com/zh/apis/weibo/users/posts/list/)、[微博用户搜索](https://dataxapi.com/zh/apis/weibo/users/search/)、[微博话题搜索](https://dataxapi.com/zh/apis/weibo/topics/search/)、[微博转发列表](https://dataxapi.com/zh/apis/weibo/posts/reposts/list/)、[微博按时间搜索](https://dataxapi.com/zh/apis/weibo/posts/timerange/search/)、[微博视频和图片下载地址](https://dataxapi.com/zh/apis/weibo/posts/media/get/)、[微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get/)、[微博热搜历史快照](https://dataxapi.com/zh/apis/weibo/trends/snapshot/list/)、[微博每日热搜明细](https://dataxapi.com/zh/apis/weibo/trends/daily/list/)、[微博热搜榜（备用版）](https://dataxapi.com/zh/apis/weibo/backup/trends/list/)

怎么做和常见问题：[微博 432 错误是什么意思（2026）](https://dataxapi.com/zh/answers/weibo-432-client-error/)、[微博数据接口哪里有？帖子、评论、热搜怎么取（2026）](https://dataxapi.com/zh/answers/weibo-data-apis/)、[微博 MCP：在 Claude、Cursor 里查微博和热搜（2026）](https://dataxapi.com/zh/answers/weibo-mcp/)、[微博 mid、uid、bid 是什么？怎么从链接里拿（2026）](https://dataxapi.com/zh/answers/weibo-mid-uid-bid/)、[微博视频的播放量怎么用 API 取？（2026）](https://dataxapi.com/zh/answers/weibo-video-play-count/)

用到这个接口的 Skills：[账号体检](https://dataxapi.com/zh/skills/account-audit/)

相关：[微博的全部接口](https://dataxapi.com/zh/apis/weibo/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[这件事在 17 个平台上的对照](https://dataxapi.com/zh/roles/accounts-get/)、[账号对象的字段](https://dataxapi.com/zh/docs/objects/account/)

## 常见问题

### 微博用户资料 API 多少钱？

$0.0020 一次。单次最高扣费 $0.0020。

### 什么情况下不收费？

出错和超时不收费。

### 对象不存在会怎样？

返回 404 not_found。报错里的 charged 和 amount 写明这次扣了多少。reason 写明是哪一种：not_found（不存在）或 private_or_deleted（私密或已删除）。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/weibo/users/get/)
