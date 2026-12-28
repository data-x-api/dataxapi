# 微信指数 API

按关键词取它最近 30 天的微信指数，一天一个数。微信指数是微信综合搜索、文章、朋友圈等算出的热度分，不是搜索次数，不能和抖音、小红书的指数比；日期是中国时间（UTC+8）的自然日。每次最多 1 条；$0.1 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/wechat/index/keywords/history`
- 编号：`wechat.index.keywords.history`
- 也叫：微信指数、微信指数查询、微信热度指数、关键词微信热度、微信关键词指数、微信指数趋势
- 价格：$0.1 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 1 条, 一次给全，不翻页
- 返回关键词指数历史，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=wechat.index.keywords.history&params=%7B%22keyword%22%3A%22%E5%92%96%E5%95%A1%22%7D)
- 英文名：[WeChat Index API](https://dataxapi.com/apis/wechat/index/keywords/history/)

## 能拿到什么

2026-10-29 09:49 UTC 录下的真实返回（露营），这里是前 7 行。

| date | composite_index |
| --- | --- |
| 2026-09-29 | 38,626,358 |
| 2026-09-30 | 35,843,833 |
| 2026-10-01 | 38,536,619 |
| 2026-10-02 | 43,998,859 |
| 2026-10-03 | 51,530,144 |
| 2026-10-04 | 47,706,506 |
| 2026-10-05 | 52,354,075 |

## 实测：微信指数多大才算大

单看一个数没感觉，拿熟悉的词比一比就清楚。下面是 2026 年 11 月 26 日到 12 月 13 日查的，都是各自 30 天的日均：

| 词 | 30 天日均 | 30 天里最低到最高 |
| --- | --- | --- |
| 咖啡 | 1.00 亿 | 8,588 万到 1.39 亿 |
| 新能源 | 9,020 万 | 8,106 万到 9,995 万 |
| 人工智能 | 8,357 万 | 6,967 万到 9,692 万 |
| 露营 | 4,065 万 | 3,196 万到 5,606 万 |
| 考研 | 3,804 万 | 3,081 万到 5,866 万 |
| 智能体 | 1,280 万 | 1,056 万到 1,860 万 |
| AI搜索 | 165 万 | 58 万到 478 万 |
| GEO优化 | 61 万 | 34 万到 82 万 |
| 竞品分析 | 9.7 万 | 4.6 万到 20.3 万 |

大众消费词在几千万到上亿，行业词几十万到一千多万，专业岗位的词不到十万。拿你的词和同一级的比，别和“咖啡”比。

看波动比看大小有用。“考研”平时三四千万，12 月 7 日，也就是考试前 12 天，一天就到了 5,866 万：要做这个选题，那之前就得发。

历史数不会变：同一个词隔两天查两次，重叠的 28 天每天都一样。所以每月查一次、存下来接着拼，就有一条长线。10 个词每月一次，合计 $1.00。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | 文本 | 是 | 一个关键词。示例：`咖啡`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是关键词指数历史对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `keyword` | 文本 | 关键词。 | `compact` | 有 |
| `points` | 对象列表 | 逐日的数，一天一项，从早到晚。 | `compact` | 有 |
| `points[].date` | 时间 | 日期：中国时间（UTC+8）的一个自然日，写成这个日期的 UTC 零点（北京时间当天 8 点）；原样传给 since、until 取的就是这一天。 | `compact` | 有 |
| `points[].search_index` | 整数 | 这一天的搜索指数：平台按搜索热度算出的指数，不是搜索次数。 | `compact` | 平台没有 |
| `points[].composite_index` | 整数 | 这一天的综合指数：平台把这个词相关内容的热度合起来算出的指数，不是次数。在这个平台上：这一天的微信指数。 | `compact` | 有 |
| `points[].notes` | 整数 | 这一天和这个词有关的内容数。 | `standard` | 平台没有 |
| `points[].impressions` | 整数 | 这些内容这一天的曝光数。 | `standard` | 平台没有 |
| `points[].views` | 整数 | 这些内容这一天的阅读数。 | `standard` | 平台没有 |
| `points[].engagements` | 整数 | 这些内容这一天的互动数。 | `standard` | 平台没有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 1.9 KB、`standard` 1.9 KB、`full` 1.9 KB（按 2026-10-29 09:49 UTC 录下的那次返回量的）。

## 翻页

每页 1 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.1，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.1 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-28 06:19 UTC，按价目版本 190，2026-12-28 04:57 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

微信指数没收录的词返回空结果，不报“不存在”。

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
curl -G "https://api.dataxapi.com/v1/wechat/index/keywords/history" \
  --data-urlencode "keyword=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat.index.keywords.history(keyword="咖啡")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.wechat.index.keywords.history({ keyword: "咖啡" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call wechat.index.keywords.history 'keyword=咖啡'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `wechat.index.keywords.history`。

## 返回

### 200

取自 2026-10-29 09:49 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 2.4 KB（精简 2.4 KB，完整 2.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "678d6757-f6b6-4e9d-9159-8f112fd77386",
  "data": {
    "items": [
      {
        "keyword": "露营",
        "points": [
          {
            "date": "2026-09-29T00:00:00.000Z",
            "composite_index": 38626358
          },
          {
            "date": "2026-09-30T00:00:00.000Z",
            "composite_index": 35843833
          },
          {
            "date": "2026-10-01T00:00:00.000Z",
            "composite_index": 38536619
          },
          {
            "date": "2026-10-02T00:00:00.000Z",
            "composite_index": 43998859
          },
          {
            "date": "2026-10-03T00:00:00.000Z",
            "composite_index": 51530144
          },
          {
            "date": "2026-10-04T00:00:00.000Z",
            "composite_index": 47706506
          },
          {
            "date": "2026-10-05T00:00:00.000Z",
            "composite_index": 52354075
          },
          // … 另有 23 条
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "wechat.index.keywords.history",
    "result_status": "complete",
    "fetched_at": "2026-10-29T09:49:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "points.search_index": "platform",
      "points.notes": "platform",
      "points.impressions": "platform",
      "points.views": "platform",
      "points.engagements": "platform"
    },
    "billing": {
      "amount": "0.1",
      "currency": "USD",
      "balance_after": "9.9"
    }
  }
}
```

### 空结果

取自 2026-10-29 09:49 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 560 B（精简 560 B，完整 560 B）。

```jsonc
{
  "code": "ok",
  "request_id": "75bac3e2-3fa9-447e-a0b8-96bd48ded2b4",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "wechat.index.keywords.history",
    "result_status": "empty",
    "fetched_at": "2026-10-29T09:49:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "points.search_index": "platform",
      "points.notes": "platform",
      "points.impressions": "platform",
      "points.views": "platform",
      "points.engagements": "platform"
    },
    "billing": {
      "amount": "0.1",
      "currency": "USD",
      "balance_after": "9.9"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "334b2f98-2767-4fc9-a18c-47a1b54edc0b",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "b54558cd-7df5-484f-8f7f-77b3a06d89bc",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.1",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.1). Top up at top_up_url: $10 at least, about 100 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.1）。到 top_up_url 充值：最低 $10，按这次的价格约够 100 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "0eea64b3-7f73-4fa4-8725-cccfe381c0c1",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/wechat/index/keywords/history.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `wechat.index.keywords.history`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/wechat/index/keywords/history.md，然后帮我用 DataXAPI 的接口 wechat.index.keywords.history（微信指数）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fwechat%2Findex%2Fkeywords%2Fhistory.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20wechat.index.keywords.history%EF%BC%88%E5%BE%AE%E4%BF%A1%E6%8C%87%E6%95%B0%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fwechat%2Findex%2Fkeywords%2Fhistory.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20wechat.index.keywords.history%EF%BC%88%E5%BE%AE%E4%BF%A1%E6%8C%87%E6%95%B0%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的社交媒体数据：[抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/)、[小红书蒲公英关键词逐日搜索指数](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/history/)、[抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/)、[抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/)、[B站评论回复](https://dataxapi.com/zh/apis/bilibili/comments/replies/list/)、[B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list/)、[B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get/)、[B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list/)、[B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/)、[B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get/)、[B站视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/bilibili/videos/transcript/get/)、[B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/)、[B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/)、[抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/)、[抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/)、[抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/)、[抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/)、[抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/)、[抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/)、[抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/)、[抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/)、[抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/)、[抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/)、[抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/)

微信搜一搜的接口：[微信搜一搜综合搜索](https://dataxapi.com/zh/apis/wechat/posts/search/)、[微信搜一搜综合搜索（备用版）](https://dataxapi.com/zh/apis/wechat/backup/posts/search/)、[微信公众号实时查找](https://dataxapi.com/zh/apis/wechat/accounts/search/)、[微信指数](https://dataxapi.com/zh/apis/wechat/index/keywords/history/)、[微信搜一搜推荐词](https://dataxapi.com/zh/apis/wechat/keywords/related/)、[微信小程序搜索](https://dataxapi.com/zh/apis/wechat/miniprograms/search/)、[微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get/)

怎么做和常见问题：[微信数据接口有哪些？公众号、视频号、搜一搜能取什么（2026）](https://dataxapi.com/zh/answers/wechat-data-apis/)、[微信指数怎么查趋势，能批量取吗（2026）](https://dataxapi.com/zh/answers/wechat-index-keyword-trends/)、[中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口（2026）](https://dataxapi.com/zh/answers/chinese-social-media-marketing-data-tools/)、[用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取（2026）](https://dataxapi.com/zh/answers/chinese-social-media-alternative-data/)、[微信搜一搜联想词（下拉词）怎么批量取？（2026）](https://dataxapi.com/zh/answers/wechat-search-suggestions-api/)

相关：[微信搜一搜的全部接口](https://dataxapi.com/zh/apis/wechat/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[关键词指数历史对象的字段](https://dataxapi.com/zh/docs/objects/keyword_history/)

## 常见问题

### 微信指数 API 多少钱？

$0.1 一次。单次最高扣费 $0.1。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 1 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

### 对象不存在会怎样？

微信指数没收录的词返回空结果，不报“不存在”。

---

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/wechat/index/keywords/history/)
