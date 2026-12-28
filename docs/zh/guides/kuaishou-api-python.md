# 快手有 API 吗？用 Python 拉取视频和评论

快手开放平台读的是授权用户自己的视频，文档里没有评论和搜索接口；要用程序搜视频、读评论，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 5 次。用 2 个接口：快手视频搜索 → 快手作品评论。下面的示例一共 11 次调用，合计 $0.04；失败的调用不收费。

按关键词搜一页快手视频，取前 10 条的评论，写进一张 CSV：视频文案、播放数、评论正文、评论点赞数、时间。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：快手视频搜索

按搜索词取一页视频；每条的 `id` 是作品编号（3x 开头），`metrics.views` 是播放数。（[快手视频搜索](../apis/kuaishou/videos/search.md)，$0.02 / 一次）

### 第 2 步：快手作品评论

把作品编号放进 `id`，取一页一级评论，带 IP 属地；下一页用 `page.next_cursor`。（[快手作品评论](../apis/kuaishou/videos/comments/list.md)，$0.002 / 一次）

## 示例花多少钱

一页搜索结果，再取 10 条视频各一页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [快手视频搜索](../apis/kuaishou/videos/search.md) | 1 | $0.02 | $0.02 |
| [快手作品评论](../apis/kuaishou/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| 合计 | 11 |  | $0.04 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 不用快手账号、Cookie 和设备标识。
- 只有分享文字时，整段放进作品详情 `kuaishou.videos.get` 的 `url`，返回里有作品编号。
- 不写代码也行：把 DataXAPI 接进 Claude 或 ChatGPT，用文末“让 AI 替你做”里的那句话。

## 完整脚本

上面这件事写成一个能直接跑的脚本：Python，用 SDK，Key 从 DATAXAPI_API_KEY 读。它写出一个 CSV 文件，最后打印调了几次、取到几条、扣了多少。

```python
# pip install dataxapi
# export DATAXAPI_API_KEY=dx_...   (your key)
import csv
from decimal import Decimal
from dataxapi import DataXAPI

dx = DataXAPI()
calls, fetched, charged = 0, 0, Decimal("0")

def run(capability, params):
    """One call; counts it and what it was charged."""
    global calls, charged
    result = dx.call(capability, params)
    calls += 1
    charged += Decimal(str(result["meta"]["billing"]["amount"]))
    return result

def safe(value):
    """Text a spreadsheet would run as a formula gets a ' in front and shows as text."""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

QUERY = "露营装备"
VIDEOS = 10

# 1. A page of videos for the search terms.
videos = run("kuaishou.videos.search", {"query": QUERY})["data"]["items"][:VIDEOS]

# 2. The first page of comments under each.
rows = []
for video in videos:
    for comment in run("kuaishou.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video.get("text"), video["metrics"].get("views"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("kuaishou-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "plays", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手作品评论，$0.002 / 次
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# 快手视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`kuaishou.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 顺… | 0 | 0 | 0 | 4 | 2026-10-10 23:04 |
| 顺… | 0 | 0 | 0 | 23 | 2026-10-09 22:45 |
| 顺… | 0 | 0 | 0 | 48 | 2026-10-10 03:01 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在快手搜“露营装备”，取前 10 条视频的评论，整理成一张表：视频、评论、点赞数、IP 属地。

## 接着看

- [快手 MCP：在 Claude、Cursor 里查快手数据](../answers/kuaishou-mcp.md)
- [快手数据接口有哪些？视频、用户、评论怎么取](../answers/kuaishou-data-apis.md)
- [快手作品是视频还是图集，接口怎么区分？](../answers/kuaishou-photo-set-vs-video.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](../answers/social-listening-api-china.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](../answers/one-key-china-social-data-api.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/kuaishou-api-python/
