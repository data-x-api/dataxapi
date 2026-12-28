# 如何批量获取小红书笔记评论

用 3 个接口：小红书笔记搜索 → 小红书笔记评论 → 小红书评论回复。下面的示例一共 14 次调用，合计 $0.28；失败的调用不收费。

按关键词搜出一批小红书笔记，取每篇笔记下的一级评论，再展开回复多的评论。最后得到一张评论表：正文、评论者、点赞数、回复数、发布时间。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按评论编号和它所在的笔记编号取一页回复：正文、回复者、点赞数、发布时间、回复的是哪一条 | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：小红书笔记搜索

按搜索词取一页笔记，`sort` 可以选最新或最热。每条的 `id` 是笔记编号，原样传给下一步；`metrics.comments` 是评论数，可以先挑评论多的。（[小红书笔记搜索](../apis/xiaohongshu/notes/search.md)，$0.02 / 一次）

### 第 2 步：小红书笔记评论

把笔记编号放进 `id`，取一页一级评论，按时间从新到旧。要下一页，就把 `page.next_cursor` 作为 `cursor` 再调一次。每条评论的 `id`、`post_id` 和回复数 `metrics.comments`，下一步用。（[小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md)，$0.02 / 一次）

### 第 3 步：小红书评论回复

挑回复多的评论，把它的 `id` 放进 `id`、`post_id` 放进 `post_id`，取这条评论下的回复。每条回复的 `parent_id` 是它直接回的那一条。（[小红书评论回复](../apis/xiaohongshu/comments/replies/list.md)，$0.02 / 一次）

## 示例花多少钱

一页搜索结果，前 10 篇笔记各取第一页评论，再展开其中 3 条评论的回复

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [小红书笔记搜索](../apis/xiaohongshu/notes/search.md) | 1 | $0.02 | $0.02 |
| [小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md) | 10 | $0.02 | $0.2 |
| [小红书评论回复](../apis/xiaohongshu/comments/replies/list.md) | 3 | $0.02 | $0.06 |
| 合计 | 14 |  | $0.28 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 已经有笔记链接、只要表格的，用我们开源的命令行工具 [xiaohongshu-search-comments](https://github.com/data-x-api/xiaohongshu-search-comments)：装了 uv 的直接 `uvx xiaohongshu-search-comments --url 笔记链接`，正文和评论各存一张 CSV，先报价再取。
- 评论一页通常 10 条、最多 20 条，只有一级评论，回复要用回复接口取。`page.next_cursor` 一小时内有效。
- 笔记编号是 24 位十六进制。编号对不上任何笔记时，评论接口返回“不存在”，不扣费。
- 评论没有单独的链接（`url`）。IP 属地只在平台显示时才有，加 `view=full`，在 `ext.ip_location` 里。
- 一篇笔记要连着取很多页评论时，不用自己写循环：向 `POST /v1/collect` 发 `capability`（`xiaohongshu.notes.comments.list`）、`params`（笔记编号 `id`）、`items`（要几条）和 `max_spend`（最多花多少），服务端会翻页、去重，取够条数、没有更多评论，或再取一页会超过金额上限时停下。一次请求跑满 20 秒也会先停：`done` 是 false 时先看 `next`，再把原来的请求加上返回的 `collection_id` 重发，从第一次请求算起一小时内有效。每页照原价算，最后一页整页返回：2026-11-29 要 20 条，翻 2 页拿到 25 条，$0.04。回复仍用回复接口另取。
- `done` 是 true 后，带上 Key 请求 `GET /v1/collections/{collection_id}?format=csv`，就能下载成 CSV，每个字段一列；要 IP 属地再加 `&view=full`。24 小时内可以下载，不另收费。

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

QUERY = "露营"
NOTES = 5

# 1. A page of notes for the search terms.
notes = run("xiaohongshu.notes.search", {"query": QUERY})["data"]["items"][:NOTES]

# 2. The first page of comments under each note.
rows = []
for note in notes:
    for comment in run("xiaohongshu.notes.comments.list", {"id": note["id"]})["data"]["items"]:
        rows.append([note["id"], comment.get("published_at"), comment["author"].get("name"), comment["metrics"].get("likes"), comment.get("text")])

fetched = len(rows)
with open("xiaohongshu-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["note_id", "published_at", "commenter", "likes", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 6 次，写出 50 行，扣费 $0.12。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书评论回复，$0.02 / 次
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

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

> 在小红书搜“咖啡”，取前 10 篇笔记的第一页评论，再把回复最多的 3 条评论的回复取出来，整理成一张表。

## 接着看

- [小红书笔记评论怎么批量导出，分析用户痛点](../answers/export-xiaohongshu-comments-pain-points.md)
- [怎么低成本发现小红书上关于自己品牌的负面](../answers/spot-xiaohongshu-brand-complaints.md)
- [扣子怎么接小红书数据](../answers/xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](../answers/xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](../answers/xiaohongshu-mcp-300011.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/xiaohongshu-note-comments/
