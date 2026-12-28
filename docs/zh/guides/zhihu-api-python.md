# 知乎有 API 吗？用 Python 取问题和回答

有，知乎数据开放平台有搜索和问题回答，但搜索一次不超过 10 条、回答给的是摘要；要回答全文、评论和翻页搜索，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 50 次。用 2 个接口：知乎内容搜索 → 知乎问题回答。下面的示例一共 6 次调用，合计 $0.012；失败的调用不收费。

按关键词搜回答，取赞同最多的 5 个回答所在问题的第一页回答全文（一页最多 20 条），写进一张 CSV：问题、回答作者、赞同数、正文。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：知乎内容搜索

按搜索词取一页回答和文章，`type` 选只要回答，`sort` 选最多赞同。回答的 `parent_id` 是它所在问题的编号。（[知乎内容搜索](../apis/zhihu/posts/search.md)，$0.002 / 一次）

### 第 2 步：知乎问题回答

把问题编号放进 `id`，取第一页回答，最多 20 条，带正文、作者、赞同、评论和收藏数。要下一页，把 `page.next_cursor` 作为 `cursor` 再调一次。（[知乎问题回答](../apis/zhihu/questions/answers/list.md)，$0.002 / 一次）

## 示例花多少钱

一页搜索结果，再取 5 个问题的回答

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [知乎内容搜索](../apis/zhihu/posts/search.md) | 1 | $0.002 | $0.002 |
| [知乎问题回答](../apis/zhihu/questions/answers/list.md) | 5 | $0.002 | $0.01 |
| 合计 | 6 |  | $0.012 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 赞同数在 `metrics.likes`。不用知乎账号和 Cookie，也不用处理 `x-zse-96` 签名。
- 回答下的评论用 `zhihu.answers.comments.list`，按回答编号取。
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

QUERY = "咖啡机推荐"
QUESTIONS = 5

# 1. A page of answers for the search terms; parent_id is each answer's question.
answers = run("zhihu.posts.search", {"query": QUERY, "type": "answer", "sort": "popular"})["data"]["items"]
answers = sorted(answers, key=lambda each: -(each["metrics"].get("likes") or 0))
questions = list(dict.fromkeys(each["parent_id"] for each in answers if each.get("parent_id")))[:QUESTIONS]

# 2. The first page of answers to each of those questions, in full.
rows = []
for question in questions:
    for answer in run("zhihu.questions.answers.list", {"id": question})["data"]["items"]:
        rows.append([answer.get("title"), answer["author"].get("name"), answer["metrics"].get("likes"), answer.get("text")])

fetched = len(rows)
with open("zhihu-answers.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["question", "author", "upvotes", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 把知乎文章存成 Markdown

装好 Python 包 `dataxapi`，设置环境变量 `DATAXAPI_API_KEY`。把示例编号换成文章网址中 `/p/` 后的数字，运行后在当前目录打开同名的 .md 文件。`zhihu.articles.get` 的 `text` 是纯文本。下面把换行分成段落，不含原文图片和排版。

```python
from pathlib import Path
from dataxapi import DataXAPI

article_id = "521711978"
article = DataXAPI().call("zhihu.articles.get", {"id": article_id})["data"]["item"]
parts = [f"# {article['title']}", article["author"]["name"],
         article["published_at"], f"<{article['url']}>", *article["text"].splitlines()]
Path(f"{article_id}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎内容搜索，$0.002 / 次
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' 'type=answer' 'sort=popular'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎内容搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' 'type=answer' 'sort=popular' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`zhihu.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在知乎搜“咖啡机推荐”，找赞同最多的 5 个回答所在的问题，取每个问题的第一页回答，总结大家推荐了哪些型号。

## 接着看

- [知乎 MCP：在 Claude、Cursor 里查知乎问答](../answers/zhihu-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](../answers/ai-read-zhihu-bilibili-weibo.md)
- [知乎数据接口有哪些？问题、回答、评论怎么取](../answers/zhihu-data-apis.md)
- [知乎爬虫爬不了了怎么办](../answers/zhihu-scraper-not-working.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](../answers/social-listening-api-china.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/zhihu-api-python/
