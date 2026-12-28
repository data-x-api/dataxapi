# 微博有 API 吗？用 Python 搜微博、取评论

微博开放平台的读取接口围绕授权用户，评论接口只返回授权用户的评论，未审核应用只能授权 15 个测试账号；要用程序搜公开微博、读评论，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 50 次。用 2 个接口：微博实时搜索 → 微博评论。下面的示例一共 12 次调用，合计 $0.024；失败的调用不收费。

按关键词搜两页微博，取评论最多的 10 条的评论，写进一张 CSV：微博正文、转发和评论数、评论正文、评论点赞数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微博实时搜索

按搜索词取一页微博，新发的在前；`metrics.comments` 是评论数，`id` 是微博编号。长微博在这里是截短的。（[微博实时搜索](../apis/weibo/posts/search.md)，$0.002 / 一次）

### 第 2 步：微博评论

把微博编号放进 `id`，取一页评论，约 20 条，带 IP 属地；下一页用 `page.next_cursor`。（[微博评论](../apis/weibo/posts/comments/list.md)，$0.002 / 一次）

## 示例花多少钱

两页搜索结果，再取 10 条微博各一页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微博实时搜索](../apis/weibo/posts/search.md) | 2 | $0.002 | $0.004 |
| [微博评论](../apis/weibo/posts/comments/list.md) | 10 | $0.002 | $0.02 |
| 合计 | 12 |  | $0.024 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 要长微博全文，用 `weibo.posts.get`。不用微博账号和 Cookie。
- 热搜榜用 `weibo.trends.list`，50 个词。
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

QUERY = "新能源汽车"
PAGES, POSTS = 2, 10

# 1. Two pages of posts for the search terms, newest first.
posts, cursor = [], None
for _ in range(PAGES):
    page = run("weibo.posts.search", {"query": QUERY, **({"cursor": cursor} if cursor else {})})
    posts += page["data"]["items"]
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

# 2. A page of comments under the posts with the most comments.
rows = []
for post in sorted(posts, key=lambda each: -(each["metrics"].get("comments") or 0))[:POSTS]:
    for comment in run("weibo.posts.comments.list", {"id": post["id"]})["data"]["items"]:
        rows.append([post.get("text"), post["metrics"].get("reposts"), post["metrics"].get("comments"), comment.get("text"), comment["metrics"].get("likes")])

fetched = len(rows)
with open("weibo-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["post", "reposts", "comments", "comment", "comment_likes"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`weibo.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在微博搜“新能源汽车”，取评论最多的 10 条微博的评论，整理成一张表，再总结大家在吵什么。

## 接着看

- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](../answers/social-media-data-for-thesis-research.md)
- [微博 MCP：在 Claude、Cursor 里查微博和热搜](../answers/weibo-mcp.md)
- [微博爬虫被封之后怎么办](../answers/weibo-scraper-blocked.md)
- [微博数据接口哪里有？帖子、评论、热搜怎么取](../answers/weibo-data-apis.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](../answers/chinese-social-media-brand-monitoring.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/weibo-api-python/
