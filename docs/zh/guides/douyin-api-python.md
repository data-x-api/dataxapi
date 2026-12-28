# 抖音有 API 吗？用 Python 拉取视频和评论

抖音开放平台读的是授权用户自己的数据，按关键词搜别人的视频目前不开放；要用程序搜视频、读评论，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 5 次。用 2 个接口：抖音视频搜索 → 抖音视频评论。下面的示例一共 11 次调用，合计 $0.04；失败的调用不收费。

按关键词搜一页抖音视频，取点赞最多的 5 条的评论，每条两页，写进一张 CSV：视频文案、点赞数、评论正文、评论点赞数、时间。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：抖音视频搜索

按搜索词取一页视频，`sort` 可选最新或最多点赞，`published_within` 可只要最近一天、一周或半年。每条的 `id` 是视频编号。（[抖音视频搜索](../apis/douyin/videos/search.md)，$0.02 / 一次）

### 第 2 步：抖音视频评论

把视频编号放进 `id`，取一页评论，约 20 条；下一页用 `page.next_cursor`。只有链接或分享口令时，原样放进 `url`。（[抖音视频评论](../apis/douyin/videos/comments/list.md)，$0.002 / 一次）

## 示例花多少钱

一页搜索结果，再取 5 条视频各两页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [抖音视频搜索](../apis/douyin/videos/search.md) | 1 | $0.02 | $0.02 |
| [抖音视频评论](../apis/douyin/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| 合计 | 11 |  | $0.04 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 不用抖音账号和 Cookie，也不用处理 `a_bogus`、`msToken` 这些签名。
- 评论的回复用 `douyin.comments.replies.list`，要评论编号和视频编号。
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

QUERY = "露营"
VIDEOS, PAGES = 5, 2

# 1. A page of videos for the search terms; the most liked first.
videos = run("douyin.videos.search", {"query": QUERY})["data"]["items"]
videos = sorted(videos, key=lambda each: -(each["metrics"].get("likes") or 0))[:VIDEOS]

# 2. Two pages of comments under each video.
rows = []
for video in videos:
    cursor = None
    for _ in range(PAGES):
        page = run("douyin.videos.comments.list", {"id": video["id"], **({"cursor": cursor} if cursor else {})})
        for comment in page["data"]["items"]:
            rows.append([video.get("text"), video["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])
        cursor = page["page"]["next_cursor"]
        if not page["page"]["has_more"]:
            break

fetched = len(rows)
with open("douyin-videos-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "video_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在抖音搜最近一周的“露营”视频，挑点赞最多的 5 条，各取两页评论，整理成一张表。

## 接着看

- [抖音开放平台能查别人的视频和评论吗](../answers/douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](../answers/export-douyin-comments-user-needs.md)
- [抖音数据怎么导出？](../answers/export-douyin-data.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](../answers/api-response-too-many-tokens.md)
- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](../answers/bettafish-data-source.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/douyin-api-python/
