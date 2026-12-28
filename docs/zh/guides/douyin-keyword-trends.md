# 如何批量获取抖音关键词热度趋势

用 2 个接口：抖音巨量算数关联词 → 抖音巨量算数关键词热度趋势。下面的示例一共 5 次调用，合计 $0.026；失败的调用不收费。

从一个词出发，先用巨量算数的关联词扩成一组词，再每次 5 个词取逐日的搜索指数和综合指数。最后得到一张按天排的热度表，哪个词在涨、哪天到顶，一眼能看出来。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：抖音巨量算数关联词

按一个词和一个日期取那一周的关联词，一次调用全部返回，不用翻页。每条的 `keyword` 是关联词，`relation` 说明是搜索里一起出现（`query`）还是内容里一起出现（`posts`），`relevance` 越大越相关。挑出要比的词，取它们的 `keyword`，下一步用。（[抖音巨量算数关联词](../apis/douyin/index/keywords/related.md)，$0.002 / 一次）

### 第 2 步：抖音巨量算数关键词热度趋势

把原词和挑出的关联词放进 `keywords`，一次最多 5 个，再写上 `since` 和 `until`。每个有数的词返回一条，`points` 里是逐日的 `search_index` 和 `composite_index`。词多就分批调，每批 5 个。（[抖音巨量算数关键词热度趋势](../apis/douyin/index/keywords/history.md)，$0.006 / 一次）

## 示例花多少钱

取一个词一周的关联词，再分 4 次取 20 个词 30 天的逐日指数，每次 5 个词

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [抖音巨量算数关联词](../apis/douyin/index/keywords/related.md) | 1 | $0.002 | $0.002 |
| [抖音巨量算数关键词热度趋势](../apis/douyin/index/keywords/history.md) | 4 | $0.006 | $0.024 |
| 合计 | 5 |  | $0.026 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 指数是平台算出的热度分，不是搜索次数。适合拿一个词和它自己的过去比，或者和抖音上的另一个词比。
- 日期按中国时间（UTC+8）的自然日算。平台每天的数通常晚一到两天出，还没出数的日子指数是 `null`；关联词按周（周一到周日）出，最新一周通常要到下周初才有。
- 平台没收录的词不在返回里。
- 返回的词按平台的写法，英文一律小写：查 CityWalk，返回的是 citywalk。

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

KEYWORD = "露营"
WEEK = "2026-10-19T00:00:00Z"
SINCE, UNTIL = "2026-09-01T00:00:00Z", "2026-09-30T00:00:00Z"

# 1. The keyword's related keywords in that week, the most relevant first.
related = run("douyin.index.keywords.related", {"keyword": KEYWORD, "until": WEEK})["data"]["items"]
words = [KEYWORD] + [each["keyword"] for each in sorted(related, key=lambda each: -each.get("relevance", 0))[:19]]

# 2. The daily index of every word, five at a time.
rows = []
for start in range(0, len(words), 5):
    for item in run("douyin.index.keywords.history", {"keywords": words[start:start + 5], "since": SINCE, "until": UNTIL})["data"]["items"]:
        for point in item["points"]:
            rows.append([item["keyword"], point["date"], point.get("search_index"), point.get("composite_index")])

fetched = len(rows)
with open("douyin-keywords.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["keyword", "date", "search_index", "composite_index"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 5 次，写出 600 行，扣费 $0.026。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关联词，$0.002 / 次
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用巨量算数查“露营”最近一周的关联词，挑相关度最高的 4 个，和“露营”一起取 2026 年 9 月每天的搜索指数和综合指数，整理成一张表。

## 接着看

- [抖音搜索指数等于搜索次数吗？](../answers/douyin-search-index-vs-search-count.md)
- [投放前怎么看抖音、小红书的关键词热度](../answers/douyin-xiaohongshu-keyword-heat.md)
- [不写代码，怎么让 AI 帮你取公众号、小红书、抖音数据（可复制的话）](../answers/get-social-data-with-ai-no-code.md)
- [抖音数据怎么导出？](../answers/export-douyin-data.md)
- [抖音热点数据怎么用程序拉](../answers/douyin-hot-topics-by-program.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/douyin-keyword-trends/
