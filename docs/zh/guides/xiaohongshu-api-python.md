# 小红书有 API 吗？用 Python 拉取笔记和评论

小红书开放平台只管电商（订单、商品、物流），没有笔记、评论和搜索接口；要用程序读笔记和评论，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 5 次。用 2 个接口：小红书笔记搜索 → 小红书笔记评论。下面的示例一共 11 次调用，合计 $0.22；失败的调用不收费。

按关键词搜出一页笔记，取前 10 篇的评论，写进一张 CSV：笔记标题、点赞数、评论正文、评论点赞数、时间。先 `pip install dataxapi`，Key 放在环境变量 `DATAXAPI_API_KEY`。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：小红书笔记搜索

按搜索词取一页笔记，`sort` 可以选最新或最热。每条的 `id` 是笔记编号，`metrics.likes` 是点赞数。（[小红书笔记搜索](../apis/xiaohongshu/notes/search.md)，$0.02 / 一次）

### 第 2 步：小红书笔记评论

把笔记编号放进 `id`，取一页一级评论。要下一页，把 `page.next_cursor` 作为 `cursor` 再调一次。（[小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md)，$0.02 / 一次）

## 示例花多少钱

一页搜索结果，再取前 10 篇笔记各一页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [小红书笔记搜索](../apis/xiaohongshu/notes/search.md) | 1 | $0.02 | $0.02 |
| [小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md) | 10 | $0.02 | $0.2 |
| 合计 | 11 |  | $0.22 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 评论一页通常 10 条，只有一级评论；回复用 `xiaohongshu.comments.replies.list`。`page.next_cursor` 一小时内有效。
- 笔记编号是 24 位十六进制；只有链接或分享文案时，原样放进 `url`。不用小红书账号和 Cookie。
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

QUERY = "咖啡"
NOTES = 10

# 1. A page of notes for the search terms.
notes = run("xiaohongshu.notes.search", {"query": QUERY})["data"]["items"][:NOTES]

# 2. The first page of comments under each note.
rows = []
for note in notes:
    for comment in run("xiaohongshu.notes.comments.list", {"id": note["id"]})["data"]["items"]:
        rows.append([note.get("title"), note["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("xiaohongshu-notes-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["note_title", "note_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在小红书搜“咖啡”，取前 10 篇笔记的第一页评论，整理成一张表：笔记标题、评论、点赞数。

## 接着看

- [小红书笔记评论怎么批量导出，分析用户痛点](../answers/export-xiaohongshu-comments-pain-points.md)
- [扣子怎么接小红书数据](../answers/xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](../answers/xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](../answers/xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](../answers/xiaohongshu-n8n.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/xiaohongshu-api-python/
