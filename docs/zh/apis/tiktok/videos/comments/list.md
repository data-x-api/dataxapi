# TikTok 视频评论 API

按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数、发布时间。每次最多 50 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/tiktok/videos/comments/list`
- 编号：`tiktok.videos.comments.list`
- 也叫：TikTok 评论区、TikTok 评论列表
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 50 条, 一页，带翻下一页的游标
- 返回标准的评论结构，各平台相同
- 没有视频编号？[TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/) → `id` · 两步各调一次共 $0.0040
- `id` 就在链接里：`tiktok.com/@nasa/video/<id>`。也可以把整条链接传给 `url`。
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=tiktok.videos.comments.list&params=%7B%22id%22%3A%227665840565958872333%22%7D)
- 英文名：[TikTok video comments API](https://dataxapi.com/apis/tiktok/videos/comments/list/)

## 能拿到什么

2026-10-12 18:45 UTC 录制的样例，不随输入变化。名称已脱敏，— 表示样例中没有该值。

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| Let's go to Andromeda lol.😅… | D… | 1,430 | 37 | 2026-10-08 14:20 |
| but sure lets say that space is… | l… | 297 | 13 | 2026-10-08 18:38 |
| Can’t believe this stuff is maki… | T… | 875 | 4 | 2026-10-08 13:28 |

## 把 40 条 TikTok 视频的热评和回复导出为 CSV

给 DataXAPI TikTok 视频长链接，把高赞主评、回复和视频原链放在同一张表里。

2026-10-12 UTC 存档回放。同一串主评和回复各取一页，按现价共 $0.0040。编号仅显示末 8 位。

| 主评 | 本条 | 回复对象 | 赞 |
| --- | --- | --- | --- |
| 58878750 | 58878750 |  | 1430 |
| 58878750 | 69817874 | 58878750 | 12 |
| 58878750 | 04964374 | 69817874 | 58 |
| 58878750 | 06885650 | 04964374 | 3 |

`tiktok.videos.comments.list` 取主评 → 把视频编号 `post_id` 和主评 `id` 传给 `tiktok.comments.replies.list`。

主评每页 $0.0020，回复每页 $0.0020。默认 1 条视频最多 2 页主评加 6 页回复，共 $0.0160。

[获取 API Key](https://dataxapi.com/zh/console/keys/)，设为环境变量 `DATAXAPI_API_KEY`。保存为 `recipe.py`，运行 `python3 recipe.py > threads.csv`。

```python
import csv, json, os, re, sys, time
from decimal import Decimal
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

key = os.environ["DATAXAPI_API_KEY"]
spent = Decimal(0)

def get(path, **params):
    global spent
    url = "https://api.dataxapi.com/v1/" + path + "?" + urlencode(params)
    req = Request(url, headers={"Authorization": "Bearer " + key,
                                "X-Max-Price": "0.002"})
    time.sleep(1.1)
    try:
        with urlopen(req, timeout=150) as response:
            body = json.load(response)
    except HTTPError as e:
        body = json.load(e)
        spent += Decimal(str(body.get("amount") or 0))
        print(path, body.get("code"), body.get("why"), file=sys.stderr)
        e.why = body.get("why")
        raise
    spent += Decimal(str(body["meta"]["billing"]["amount"]))
    return body

def safe(value):
    if isinstance(value, str) and re.match(r"\s*[=+@＝＋－＠-]", value):
        return "'" + value
    return value

def pages(path, limit, **params):
    for _ in range(limit):
        body = get(path, **params)
        yield body["data"]["items"]
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            return
        params["cursor"] = cursor
    print("Page cap:", path, file=sys.stderr)

links = sys.argv[1:] or ["https://www.tiktok.com/@nasa/video/7665840565958872333"]
videos = {}
for link in links:
    match = re.search(r"/video/([0-9]+)", link)
    if not match:
        sys.exit("Use full video URLs: " + link)
    videos[match[1]] = link
if len(videos) > 40:
    sys.exit("Supply up to 40 videos")

def export(vid, link, main, replies):
    def write(out, c, root):
        out.writerow([safe(link), vid, root, c["id"], c.get("parent_id"),
                      (c.get("metrics") or {}).get("likes"), safe(c.get("text"))])

    top = {}
    for batch in pages("tiktok/videos/comments/list", 2, id=vid):
        top.update((c["id"], c) for c in batch)
    def likes(c):
        return (c.get("metrics") or {}).get("likes") or 0
    roots = sorted(top.values(), key=likes, reverse=True)[:3]
    seen = set()
    for c in roots:
        write(main, c, c["id"])
        if (c.get("metrics") or {}).get("comments") == 0:
            continue
        for batch in pages("tiktok/comments/replies/list", 2,
                           post_id=vid, id=c["id"]):
            for r in batch:
                if r["id"] not in seen:
                    write(replies, r, c["id"])
                    seen.add(r["id"])

header = ["url", "video", "root", "id", "parent", "likes", "text"]
out = csv.writer(sys.stdout)
out.writerow(header)
for vid, link in videos.items():
    export(vid, link, out, out)
print("USD", spent, file=sys.stderr)
```

```bash
curl -sS -G 'https://api.dataxapi.com/v1/tiktok/videos/comments/list' \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'url=https://www.tiktok.com/@nasa/video/7665840565958872333'
```

在 `recipe.py` 后传最多 40 个加引号的链接，共不超过 $0.64。按 `/video/` 后的编号去重。每条视频读前 2 页，按评论编号去重后按赞取前 3 条。这份抽样不适合全视频排名。

回复数为零就跳过，其他每串最多 2 页。表里 `root` 等于 `id` 的是主评。下次从头查，只追加旧表没有的 (video, id)，保留旧主评下的新回复。热评变动会让旧串掉出样本。

翻页时保留原参数，把 `page.next_cursor` 作为 `cursor` 传回。没有下一页或达到上限就停。导入表格时把编号列设为文本。

用 Python 3.9 或以上版本在本机运行，无需登录内容平台。无参数时使用示例输入。curl 只演示首个请求，单独运行另计。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | `id`、`url` 里给且只给一个 | 视频编号，一串数字。示例：`7665840565958872333`。 |
| `url` | 文本 | `id`、`url` 里给且只给一个 | 视频链接，原样粘贴即可：网页链接 https://www.tiktok.com/@账号/video/…、App 复制出来的 www.tiktok.com/t/… 或 vm.tiktok.com 短链接，或含这些链接的整段分享文字。短链接由我们打开一次，看它跳到哪条视频。示例：`https://www.tiktok.com/@nasa/video/7665840565958872333`。长链接：`https://www.tiktok.com/@nasa/video/7665840565958872333`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 50 向上取整翻页，最多 2 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是评论对象的列表。稳定：字段只增不改。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号。 | `compact` | 有 |
| `url` | 链接 | 能直接打开的链接。 | `compact` | 平台没有 |
| `text` | 文本 | 正文。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `published_at` | 时间 | 发布时间。 | `compact` | 有 |
| `author` | 对象 | 评论者。 | `compact` | 有 |
| `author.id` | 文本 | 评论者的账号编号。 | `compact` | 有 |
| `author.username` | 文本 | 评论者的账号名。 | `compact` | 有 |
| `author.name` | 文本 | 评论者的显示名。 | `compact` | 有 |
| `author.avatar_url` | 链接 | 评论者头像。 | `standard` | 有 |
| `metrics` | 对象 | 互动数。 | `compact` | 有 |
| `metrics.likes` | 整数 | 点赞数。 | `compact` | 有 |
| `metrics.comments` | 整数 | 回复数。 | `compact` | 有 |
| `post_id` | 文本 | 所属内容的编号。 | `compact` | 有 |
| `parent_id` | 文本 | 它直接回复的那条评论的编号；一级评论为 null。 | `compact` | 有 |
| `root_id` | 文本 | 所在回复串的一级评论编号；一级评论为 null。 | `compact` | 有 |
| `ext.region` | 文本 | 平台给评论者账号记的国家或地区，两个字母的代码。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 314 B、`standard` 632 B、`full` 654 B（按 2026-10-12 18:45 UTC 录下的那次返回量的）。

## 翻页

每页 50 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.002），最多 $0.004。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 2 页：一次请求最多 $0.0040；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2026-12-27 06:22 UTC，按价目版本 184，2026-12-27 06:20 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

分不清“视频不存在”和“视频下没有评论”：两种情况都返回空结果，不返回 404。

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
curl -G "https://api.dataxapi.com/v1/tiktok/videos/comments/list" \
  --data-urlencode "id=7665840565958872333" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.comments.list(id="7665840565958872333")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.videos.comments.list({ id: "7665840565958872333" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call tiktok.videos.comments.list id=7665840565958872333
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `tiktok.videos.comments.list`。

## 返回

### 200

取自 2026-10-12 18:45 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 31.3 KB（精简 15.8 KB，完整 32.4 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "49a9388e-860b-401b-9189-91392b4dbe4c",
  "data": {
    "items": [
      {
        "id": "7249404573671997643",
        "text": "Finally someone explains it properly.",
        "published_at": "2026-10-08T14:20:19.000Z",
        "author": {
          "id": "6405221235864634600",
          "username": "northside_coffee",
          "name": "Leo Park",
          "avatar_url": "https://p16-sign-va.tiktokcdn.com/tos-maliva-avt-0068/b53b29284ec746c5795e~c5_100x100.jpeg"
        },
        "metrics": { "likes": 1430, "comments": 37 },
        "post_id": "7314577132464284710",
        "parent_id": null,
        "root_id": null
      },
      // … 另有 49 条
    ]
  },
  "page": {
    "next_cursor": "c1.ILIjF_oJ0LYoN_N-5Pz5rAlsEbq5IITvnA7EL4Hr",
    "cursor_expires_at": "2026-10-12T19:45:47.000Z",
    "has_more": true,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.videos.comments.list",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:45:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "platform" },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 空结果

取自 2026-10-12 18:45 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 426 B（精简 426 B，完整 426 B）。

```jsonc
{
  "code": "ok",
  "request_id": "265f53b4-1def-41f1-8395-9f54052fa614",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.videos.comments.list",
    "result_status": "empty",
    "fetched_at": "2026-10-12T18:45:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "platform" },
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
  "request_id": "cc01e878-32c9-43a8-9bd6-93a79068f854",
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
  "request_id": "d085a2ef-0e83-41a8-9937-869728b9abb9",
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
  "request_id": "a4b4377f-9b17-45db-a90f-243425b53ee2",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

这份录制的返回：平台原始 JSON 8.9 万 token，DataXAPI 的 JSON 1.2 万 token，AI 通过 DataXAPI 的 MCP 读到 5,335 token，少 94%（2026-11-06 统计）。

[这份示例的 JSON 文件](https://dataxapi.com/apis/tiktok/videos/comments/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `tiktok.videos.comments.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/tiktok/videos/comments/list.md，然后帮我用 DataXAPI 的接口 tiktok.videos.comments.list（TikTok 视频评论）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fvideos%2Fcomments%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.videos.comments.list%EF%BC%88TikTok%20%E8%A7%86%E9%A2%91%E8%AF%84%E8%AE%BA%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fvideos%2Fcomments%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.videos.comments.list%EF%BC%88TikTok%20%E8%A7%86%E9%A2%91%E8%AF%84%E8%AE%BA%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/)、[抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/)、[快手作品评论](https://dataxapi.com/zh/apis/kuaishou/videos/comments/list/)、[Facebook 帖子评论](https://dataxapi.com/zh/apis/facebook/posts/comments/list/)、[Instagram 帖子评论](https://dataxapi.com/zh/apis/instagram/posts/comments/list/)、[微博评论](https://dataxapi.com/zh/apis/weibo/posts/comments/list/)、[X 帖子回复列表](https://dataxapi.com/zh/apis/x/posts/replies/list/)、[小红书笔记评论](https://dataxapi.com/zh/apis/xiaohongshu/notes/comments/list/)、[YouTube 视频评论](https://dataxapi.com/zh/apis/youtube/videos/comments/list/)、[微信视频号作品评论](https://dataxapi.com/zh/apis/wechat_channels/videos/comments/list/)、[Reddit 帖子评论](https://dataxapi.com/zh/apis/reddit/posts/comments/list/)、[知乎回答评论](https://dataxapi.com/zh/apis/zhihu/answers/comments/list/)

TikTok的接口：[TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search/)、[TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search/)、[TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get/)、[TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list/)、[TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list/)、[TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/)、[TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search/)、[TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list/)、[TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)、[TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get/)、[TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/)、[TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/)、[TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list/)、[TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list/)、[TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list/)、[TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending/)、[TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get/)、[TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list/)、[TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get/)、[TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics/)、[TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get/)、[TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list/)

TikTok 创意中心的接口：[TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get/)、[TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics/)、[TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get/)、[TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/)、[TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)、[TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search/)

TikTok Shop的接口：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/)、[TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/)、[TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/)、[TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/)、[TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/)、[TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/)、[TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/)

怎么做和常见问题：[如何用 Python 批量获取 TikTok 评论](https://dataxapi.com/zh/guides/tiktok-comments-python/)、[ChatGPT 能读 TikTok 吗？](https://dataxapi.com/zh/answers/can-chatgpt-read-tiktok/)、[TikTok 评论怎么导出 CSV（2026）](https://dataxapi.com/zh/answers/export-tiktok-comments-csv/)、[给 AI 和 agent 用的TikTok数据接口：返回省 token、Claude 和 Cursor 直接调（2026）](https://dataxapi.com/zh/answers/tiktok-api-for-ai-agents/)

用到这个接口的 Skills：[评论与口碑](https://dataxapi.com/zh/skills/comments/)

相关：[TikTok的全部接口](https://dataxapi.com/zh/apis/tiktok/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[这件事在 13 个平台上的对照](https://dataxapi.com/zh/roles/posts-comments-list/)、[评论对象的字段](https://dataxapi.com/zh/docs/objects/comment/)

## 常见问题

### TikTok 视频评论 API 多少钱？

$0.0020 一次。一次调用（一页）最高扣费 $0.0020。带 limit 一次请求最多翻 2 页、$0.0040。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 50 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.002），最多 $0.004。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

分不清“视频不存在”和“视频下没有评论”：两种情况都返回空结果，不返回 404。

---

最后核对于 2026-12-27 06:22 UTC。目录修订号 974cce55a7e1570e。 [网页版](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)
