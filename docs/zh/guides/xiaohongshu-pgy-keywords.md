# 如何查小红书蒲公英关键词的搜索指数和关联词

用 2 个接口：小红书蒲公英关联词 → 小红书蒲公英关键词逐日搜索指数。下面的示例一共 3 次调用，合计 $0.12；失败的调用不收费。

从一个词出发，先取它在蒲公英上的关联词，每个带排名和搜索指数；再取原词和挑出的词逐日的搜索指数、笔记数、曝光、阅读和互动。最后得到一张按天排的表，看这几个词在小红书上的热度怎么走。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题 | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 / 次 |
| 按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数 | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：小红书蒲公英关联词

按一个词取它在蒲公英上的关联词，一次调用全部返回，不用翻页。每条的 `keyword` 是关联词，`rank` 是排名，`search_index` 是这个词的搜索指数，`relation` 说明是怎么关联上的。挑出要看的词，取它们的 `keyword`，下一步用。（[小红书蒲公英关联词](../apis/xiaohongshu/pgy/keywords/related.md)，$0.04 / 一次）

### 第 2 步：小红书蒲公英关键词逐日搜索指数

一次一个词：把词放进 `keyword`，返回一条，`points` 里是逐日的 `search_index`、`notes`（笔记数）、`impressions`（曝光）、`views`（阅读）和 `engagements`（互动）。要看几个词就调几次。（[小红书蒲公英关键词逐日搜索指数](../apis/xiaohongshu/pgy/keywords/history.md)，$0.04 / 一次）

## 示例花多少钱

取一个词的关联词，再取这个词和排名第一的关联词逐日的数，一共两个词

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [小红书蒲公英关联词](../apis/xiaohongshu/pgy/keywords/related.md) | 1 | $0.04 | $0.04 |
| [小红书蒲公英关键词逐日搜索指数](../apis/xiaohongshu/pgy/keywords/history.md) | 2 | $0.04 | $0.08 |
| 合计 | 3 |  | $0.12 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 搜索指数是蒲公英自己给出的指数，不是搜索次数。适合拿一个词和它自己的过去比，或者和小红书上的另一个词比。
- 日期是中国时间（UTC+8）的自然日。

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

KEYWORD = "防晒"
MORE = 1

# 1. The keyword's related keywords on PGY, each with its search index.
related = run("xiaohongshu.pgy.keywords.related", {"keyword": KEYWORD})["data"]["items"]
words = [KEYWORD] + [each["keyword"] for each in sorted(related, key=lambda each: each.get("rank", 0))[:MORE]]

# 2. Each word's daily search index, notes, impressions, views and engagements.
rows = []
for word in words:
    item = run("xiaohongshu.pgy.keywords.history", {"keyword": word})["data"]["item"]
    if item:
        for point in item["points"]:
            rows.append([item["keyword"], point["date"], point.get("search_index"), point.get("notes"), point.get("impressions"), point.get("views"), point.get("engagements")])

fetched = len(rows)
with open("pgy-keywords.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["keyword", "date", "search_index", "notes", "impressions", "views", "engagements"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 3 次，写出 182 行，扣费 $0.12。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英关联词，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

# 小红书蒲公英关键词逐日搜索指数，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用小红书蒲公英查“防晒”的关联词，挑排名第一的那个，和“防晒”一起取每天的搜索指数、笔记数和互动，整理成一张表。

## 接着看

- [小红书关键词搜索指数怎么查？能批量查吗](../answers/xiaohongshu-keyword-search-index.md)
- [投放前怎么看抖音、小红书的关键词热度](../answers/douyin-xiaohongshu-keyword-heat.md)
- [小红书爆款选题怎么批量找](../answers/xiaohongshu-hit-topic-ideas.md)
- [抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？](../answers/douyin-xiaohongshu-search-suggestions-api.md)
- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](../answers/chinese-social-media-alternative-data.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/xiaohongshu-pgy-keywords/
