# 微信公众号十万加爆款文章榜 API

取一个类目一天的十万加文章，最多 50 篇，含摘要、账号、点赞、在看、转发和原文入口，10w+ 表示阅读下限。每日 18:30 更新昨日榜单（北京时间），每次 $0.0120 起，失败不扣费。

- 地址：`GET https://api.dataxapi.com/v1/wechat_mp/articles/top_reads/list`
- 编号：`wechat_mp.articles.top_reads.list`
- 也叫：微信公众号十万加爆款文章榜 API
- 价格：$0.0120 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 50 条, 一次给全，不翻页
- 返回十万加文章，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=wechat_mp.articles.top_reads.list&params=%7B%22date%22%3A%222026-12-28%22%2C%22category%22%3A%22%E6%80%BB%E6%8E%92%E5%90%8D%22%7D)
- 英文名：[WeChat Official Account 100k+ article ranking API](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/)

## 能拿到什么

2026-12-29 18:49 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| rank | 1 |
| published_at | 2026-12-28 01:16 UTC |
| likes | 591 |
| shares | 4579 |
| comments | 83 |
| reads | 10w+ |
| watch | 170 |
| original | true |

## 十万加只给阅读下限

12 月 28 日总排名取回 50 篇。第一篇阅读标记为 10w+，点赞 591、在看 170、转发 4579。按转发数选传播型选题，用原文入口核对文章。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `date` | 文本 | 是 | 已收录的历史榜日，按中国时间填写 YYYY-MM-DD，最晚昨天。示例：`2026-12-28`。 |
| `category` | 文本 | 是 | 榜单类目，请填写以下原词之一：总排名、人文资讯、知识百科、健康养生、时尚潮流、美食餐饮、乐活生活、旅游出行、搞笑幽默、情感心理、体育娱乐、美容美体、文摘精选、财富理财、科技数码、创投商业、汽车交通、房产楼市、职场发展、教育考试、学术研究、企业品牌。示例：`总排名`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

从昨日榜单到正文和评论

北京时间每天 18:30 更新昨日十万加榜。填昨天的 date 和 category=总排名。保留文章和账号编号，向正文和精选评论传原文 url。次日同类目按文章号比对，10w+ 只表示阅读下限。

滚动热门内容筛选 · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

微信公众号十万加爆款文章榜 (wechat_mp.articles.top_reads.list) · 每天类目数 × 天数 · $0.012/次 · 空页预算 $0 · 单次上限 $0.012

微信公众号文章详情 (wechat_mp.articles.get) · 每天精读篇数 × 天数 · $0.02/次 · 查无预算 $0.02 · 单次上限 $0.02

微信公众号文章评论 (wechat_mp.articles.comments.list) · 每天精读篇数 × 每篇评论页数 × 天数 · $0.02/页 · 空页预算 $0.02 · 查无预算 $0.02 · 单次上限 $0.02

按默认数量，整单估算 $0.052，预算上限 $0.052。列表每次只取一页，游标结束就停。空页和查无仅按各步列出的情形替换本次取数价，实扣看回执。只在本地估算，不发请求或安排定时任务。

## 返回字段

`data.items` 是十万加文章对象的列表。预览：结构可能调整，改之前会公告。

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
| `id` | 文本 | 榜单文章编号。 | `compact` | 有 |
| `account_id` | 文本 | 公众号原始编号。 | `compact` | 有 |
| `summary` | 文本 | 文章摘要。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `reads` | 文本 | 阅读下限标识。 | `compact` | 有 |
| `watch` | 文本 | 在看展示值。 | `compact` | 有 |
| `original` | 是否 | 原创标记。 | `compact` | 有 |
| `url` | 链接 | 原文入口。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 982 B、`standard` 982 B、`full` 982 B（按 2026-12-29 18:49 UTC 录下的那次返回量的）。

## 翻页

每页 50 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0120，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0120 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
curl -G "https://api.dataxapi.com/v1/wechat_mp/articles/top_reads/list" \
  --data-urlencode "date=2026-12-28" \
  --data-urlencode "category=总排名" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.top_reads.list(date="2026-12-28", category="总排名")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.wechat_mp.articles.top_reads.list({ date: "2026-12-28", category: "总排名" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call wechat_mp.articles.top_reads.list date=2026-12-28 'category=总排名'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `wechat_mp.articles.top_reads.list`。

## 返回

### 200

取自 2026-12-29 18:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 48.4 KB（精简 48.4 KB，完整 48.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "77b75c09-3031-4d59-a2db-901a466aaca7",
  "data": {
    "items": [
      {
        "date": "2026-12-28",
        "category": "总排名",
        "rank": 1,
        "title": "周末露营装备清单，新手照着买就行",
        "author": "认真生活的阿雅",
        "published_at": "2026-12-28T01:16:00.000Z",
        "cover": "https://mp.weixin.qq.com/s/Sb4Zi7M9O4hejHjp9YN8z5",
        "likes": "591",
        "shares": "4579",
        "comments": "83",
        "id": "2666382688_1",
        "account_id": "gh_99465ce24fea",
        "summary": "周末露营这件事，越简单越好",
        "reads": "10w+",
        "watch": "170",
        "original": true,
        "url": "https://mp.weixin.qq.com/s/az1GaoJkG6mPqkEbs2rS1m"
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
    "capability": "wechat_mp.articles.top_reads.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:29.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    }
  }
}
```

### 200 · 另一份示例

取自 2026-12-29 18:49 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 416 B（精简 416 B，完整 416 B）。

```jsonc
{
  "code": "ok",
  "request_id": "4c2bd709-ee06-474d-b100-f2bfdf13cb0e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.articles.top_reads.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:29.000Z",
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
  "request_id": "d20a2255-e2f8-446d-85a2-5c57edae5345",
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
  "request_id": "2335bc00-b488-46b5-a396-3601b3e92f6f",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.012). Top up at top_up_url: $10 at least, about 833 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.012）。到 top_up_url 充值：最低 $10，按这次的价格约够 833 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "f9f6a8a6-1675-4f3e-b0c2-699e4aa96507",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `wechat_mp.articles.top_reads.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list.md，然后帮我用 DataXAPI 的接口 wechat_mp.articles.top_reads.list（微信公众号十万加爆款文章榜）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fwechat_mp%2Farticles%2Ftop_reads%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20wechat_mp.articles.top_reads.list%EF%BC%88%E5%BE%AE%E4%BF%A1%E5%85%AC%E4%BC%97%E5%8F%B7%E5%8D%81%E4%B8%87%E5%8A%A0%E7%88%86%E6%AC%BE%E6%96%87%E7%AB%A0%E6%A6%9C%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fwechat_mp%2Farticles%2Ftop_reads%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20wechat_mp.articles.top_reads.list%EF%BC%88%E5%BE%AE%E4%BF%A1%E5%85%AC%E4%BC%97%E5%8F%B7%E5%8D%81%E4%B8%87%E5%8A%A0%E7%88%86%E6%AC%BE%E6%96%87%E7%AB%A0%E6%A6%9C%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的社交媒体数据：[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[B站评论回复](https://dataxapi.com/zh/apis/bilibili/comments/replies/list/)、[B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list/)、[B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get/)、[B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list/)、[B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/)、[B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get/)、[B站视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/bilibili/videos/transcript/get/)、[B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/)、[B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/)、[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)、[抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/)、[抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/)、[抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/)、[抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)、[抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/)

微信公众号的接口：[微信公众号文章列表](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/)、[微信公众号资料](https://dataxapi.com/zh/apis/wechat_mp/accounts/get/)、[微信公众号文章评论](https://dataxapi.com/zh/apis/wechat_mp/articles/comments/list/)、[微信公众号文章详情](https://dataxapi.com/zh/apis/wechat_mp/articles/get/)、[微信公众号文章详情和互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/full/get/)、[微信公众号低粉爆文榜](https://dataxapi.com/zh/apis/wechat_mp/articles/trending/)、[微信公众号文章互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/metrics/)、[微信公众号评论回复](https://dataxapi.com/zh/apis/wechat_mp/comments/replies/list/)、[微信公众号账号搜索](https://dataxapi.com/zh/apis/wechat_mp/accounts/search/)、[微信公众号主体信息](https://dataxapi.com/zh/apis/wechat_mp/accounts/owner/get/)、[微信公众号十万加爆款文章榜](https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list/)

相关：[微信公众号的全部接口](https://dataxapi.com/zh/apis/wechat_mp/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[十万加文章对象的字段](https://dataxapi.com/zh/docs/objects/popular_article/)

## 常见问题

### 微信公众号十万加爆款文章榜 API 多少钱？

$0.0120 一次。单次最高扣费 $0.0120。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 50 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list/)
