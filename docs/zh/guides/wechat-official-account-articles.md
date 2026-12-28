# 如何获取公众号历史文章列表

用 2 个接口：微信公众号文章详情 → 微信公众号文章列表。下面的示例一共 4 次调用，合计 $0.08；失败的调用不收费。

拿到一个公众号发过的文章，从新到旧：标题、摘要、链接、发布时间，一页一页往前翻。起点只要这个号的任意一篇文章链接。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信公众号文章详情

先用这个号的任意一篇文章链接取文章详情。返回里除了标题和正文，还有公众号的信息：`author.id` 就是它的原始编号（`gh_` 开头），下一步要用。已经有 `gh_` 编号的，这一步可以跳过。（[微信公众号文章详情](../apis/wechat_mp/articles/get.md)，$0.02 / 一次）

### 第 2 步：微信公众号文章列表

用这个 `gh_` 编号取文章列表，从新到旧。要往前翻，把这一页返回的 `page.next_cursor` 作为下一次调用的 `cursor`，直到 `page.has_more` 为 false。（[微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md)，$0.02 / 一次）

## 示例花多少钱

取一篇文章详情找到公众号，再翻三页文章列表

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信公众号文章详情](../apis/wechat_mp/articles/get.md) | 1 | $0.02 | $0.02 |
| [微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) | 3 | $0.02 | $0.06 |
| 合计 | 4 |  | $0.08 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 只要一篇文章的正文？把文章链接交给文章详情接口（上面第 1 步），一次调用就拿到标题、正文全文和公众号信息，不用先取列表。
- 只读自己挑的文章，见[公众号选稿周报](../apis/wechat_mp/articles/get.md)。两个号各一页，再取两篇正文，每轮最多 $0.08。
- 一页大约是 10 次推送的文章：每次只发一篇的号约 10 篇，一次发 8 篇的号可到 80 篇。游标一小时内有效，过期了从第一页重新翻。
- 也有更多的时候：一页是若干次推送里的全部文章，实测有过一页 63 篇。
- 列表里的 `text` 是摘要，不是全文，也没有阅读、点赞这些数。全文用文章详情接口取，互动数用文章互动数据接口取，都按文章的 `url` 调。
- 文章的 `id` 由长链接里的 `__biz`、`mid`、`idx` 拼成；取单篇文章的接口要传 `url`，不能传这个 `id`。
- 没有这个 `gh_` 编号的公众号会返回 `not_found`，不计费。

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

ARTICLE_URL = "https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc"
PAGES = 3

# 1. One article of the account: its author.id is the account's original ID (gh_...).
article = run("wechat_mp.articles.get", {"url": ARTICLE_URL})["data"]["item"]
account = article["author"]["id"]

# 2. The account's articles, newest first, page after page.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_mp.accounts.articles.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    for item in page["data"]["items"]:
        rows.append([item.get("published_at"), item.get("title"), item.get("url")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("articles.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["published_at", "title", "url"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 4 次，写出 30 行，扣费 $0.08。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.get` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 周先旺，一审获刑14年… |
| 作者 | 人… |
| 发布时间 (UTC) | 2026-10-10 09:13 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 这是一篇公众号文章的链接。用 DataXAPI 找到发这篇文章的公众号，列出它最近 30 篇文章的标题、发布时间和链接。

## 接着看

- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](../answers/skill-feishu-cli-write-base.md)
- [监控几十个公众号，有更新推到飞书，怎么做](../answers/monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](../answers/we-mp-rss-mining-alternative.md)
- [公众号文章是头条还是次条，怎么用接口区分？](../answers/wechat-article-headline-position.md)
- [公众号文章怎么自动存进 Obsidian](../answers/wechat-articles-to-obsidian.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-official-account-articles/
