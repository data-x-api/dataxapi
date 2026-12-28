# 公众号文章有 API 吗？用 Python 批量取历史文章和阅读数

微信官方的公众号接口只管你自己的号，2025 年 7 月起个人号和未认证号连已发表文章列表都取不了，也没有读别人公众号的接口；要读任一公众号的文章和阅读数，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 5 次。用 3 个接口：微信公众号实时查找 → 微信公众号文章列表 → 微信公众号文章互动数据。下面的示例一共 34 次调用，合计 $0.68；失败的调用不收费。

按名字找到公众号，取它最近 3 页文章，再取每篇的阅读、点赞、分享数，写进一张 CSV。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信公众号实时查找

按名字在搜一搜里找公众号，最像的排前面；`id` 是 gh_ 开头的原始编号。（[微信公众号实时查找](../apis/wechat/accounts/search.md)，$0.02 / 一次）

### 第 2 步：微信公众号文章列表

把原始编号放进 `id`，取一页文章，从新到旧；下一页用 `page.next_cursor`。每条的 `url` 是文章链接。（[微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md)，$0.02 / 一次）

### 第 3 步：微信公众号文章互动数据

把文章链接放进 `url`，取这篇此刻的阅读、点赞、推荐、分享、收藏、评论数。要用长链接。（[微信公众号文章互动数据](../apis/wechat_mp/articles/metrics.md)，$0.02 / 一次）

## 示例花多少钱

找号一次，3 页文章列表，再取 30 篇的互动数

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信公众号实时查找](../apis/wechat/accounts/search.md) | 1 | $0.02 | $0.02 |
| [微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) | 3 | $0.02 | $0.06 |
| [微信公众号文章互动数据](../apis/wechat_mp/articles/metrics.md) | 30 | $0.02 | $0.6 |
| 合计 | 34 |  | $0.68 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 不用微信号、不用扫码，也不用认证公众号。
- 正文用 `wechat_mp.articles.get`，精选评论用 `wechat_mp.articles.comments.list`，都按文章链接取。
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

NAME = "人民日报"
PAGES = 3

# 1. The account's original ID (gh_...), the closest match first.
account = run("wechat.accounts.search", {"query": NAME})["data"]["items"][0]["id"]

# 2. Its articles, newest first, page after page.
articles, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_mp.accounts.articles.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    articles += page["data"]["items"]
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

# 3. Each article's reads, likes and shares right now.
rows = []
for article in articles:
    counts = run("wechat_mp.articles.metrics", {"url": article["url"]})["data"]["item"]["metrics"]
    rows.append([article.get("published_at"), article.get("title"), counts.get("views"), counts.get("likes"), counts.get("shares"), article.get("url")])

fetched = len(rows)
with open("wechat-articles-reads.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["published_at", "title", "reads", "likes", "shares", "url"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.accounts.search` 在 2026-11-02 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 原始编号 (id) | 原创文章数 |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 找到“人民日报”公众号，取最近 30 篇文章的标题、发布时间、阅读数和点赞数，整理成一张表。

## 接着看

- [有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享](../answers/wechat-article-read-count-api.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](../answers/wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](../answers/wechat-export-30-articles-cost-test.md)
- [公众号粉丝数能查到吗？怎么拿到估计的活跃粉丝、头条平均阅读和发文频率](../answers/wechat-official-account-follower-count.md)
- [公众号历史文章怎么批量导出](../answers/export-wechat-history-articles.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-official-account-api-python/
