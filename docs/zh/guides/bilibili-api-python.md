# B站有 API 吗？用 Python 拉取视频和评论

B 站开放平台给 UP 主管理自己的频道，权限里没有搜索；网页上的接口要 wbi 签名，频率一高就返回 412。要用程序搜视频、读评论，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 50 次。用 2 个接口：B站视频搜索 → B站视频评论。下面的示例一共 11 次调用，合计 $0.022；失败的调用不收费。

按关键词搜一页 B 站视频，取播放最多的 10 个的热门评论，写进一张 CSV：BV 号、标题、播放数、评论正文、评论点赞数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：B站视频搜索

按搜索词取一页视频，`sort` 可按最新或播放最多。每条的 `id` 是 BV 号，`metrics.views` 是播放数。（[B站视频搜索](../apis/bilibili/videos/search.md)，$0.002 / 一次）

### 第 2 步：B站视频评论

把 BV 号放进 `id`，取一页评论，热门的在前，约 20 条；下一页用 `page.next_cursor`。（[B站视频评论](../apis/bilibili/videos/comments/list.md)，$0.002 / 一次）

## 示例花多少钱

一页搜索结果，再取 10 个视频各一页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [B站视频搜索](../apis/bilibili/videos/search.md) | 1 | $0.002 | $0.002 |
| [B站视频评论](../apis/bilibili/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| 合计 | 11 |  | $0.022 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 不用 B 站账号和 Cookie，也不用处理 wbi 签名。
- UP 主的投稿用 `bilibili.users.videos.list`，传 mid（空间链接里的数字）。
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

QUERY = "机械键盘"
VIDEOS = 10

# 1. A page of videos for the search terms; the most played first.
videos = run("bilibili.videos.search", {"query": QUERY})["data"]["items"]
videos = sorted(videos, key=lambda each: -(each["metrics"].get("views") or 0))[:VIDEOS]

# 2. The first page of comments under each, the most popular first.
rows = []
for video in videos:
    for comment in run("bilibili.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video["id"], video.get("title"), video["metrics"].get("views"), comment.get("text"), comment["metrics"].get("likes")])

fetched = len(rows)
with open("bilibili-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["bvid", "title", "plays", "comment", "comment_likes"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`bilibili.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在 B 站搜“机械键盘”，挑播放最多的 10 个视频，把它们的热门评论整理成一张表。

## 接着看

- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](../answers/bilibili-mcp.md)
- [B 站评论怎么批量导出](../answers/export-bilibili-comments.md)
- [怎么让 AI 读知乎、B 站、微博](../answers/ai-read-zhihu-bilibili-weibo.md)
- [B站 API 有哪些？视频、评论、UP 主数据怎么取](../answers/bilibili-data-apis.md)
- [B 站视频评论怎么按最新时间取？](../answers/bilibili-comments-newest-first.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/bilibili-api-python/
