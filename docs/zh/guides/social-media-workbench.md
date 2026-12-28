# 怎么让 AI 搭一个自媒体数据工作台？抖音、小红书、公众号一起更新

把要看的账号和下面这份脚本交给 AI 就行：脚本取每个账号最新的作品，按编号去重存进本地数据库，再生成一个网页和一张表格。用 3 个接口：抖音用户视频 → 小红书用户笔记 → 微信公众号文章列表。下面的示例一共 3 次调用，合计 $0.042；失败的调用不收费。

最后得到三个文件：`workbench.db`（存下来的全部作品）、`workbench.html`（浏览器直接打开的工作台，这次刚发现的作品标 NEW）和 `posts.csv`（Excel 能打开）。再跑一次就是刷新。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：抖音用户视频

取一个抖音账号最新的一页作品。`id` 填账号编号（MS4w 开头的那一串）；手里只有主页链接，就把链接放进 `url`。每条作品的编号在 `id`，互动数在 `metrics`。（[抖音用户视频](../apis/douyin/users/videos/list.md)，$0.002 / 一次）

### 第 2 步：小红书用户笔记

取一个小红书账号最新的一页笔记，`id` 是 24 位用户编号，也可以把主页链接放进 `url`。脚本要用的字段和上一步同名（这里没有 `url`），所以同一段代码就能存。（[小红书用户笔记](../apis/xiaohongshu/users/notes/list.md)，$0.02 / 一次）

### 第 3 步：微信公众号文章列表

取一个公众号最新的一页文章，`id` 填公众号的原始编号（大多以 gh_ 开头）。只知道名字时，先用 `wechat.accounts.search` 查编号，查一次就够，记进账号清单。（[微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md)，$0.02 / 一次）

## 示例花多少钱

三个平台各一个账号，各取最新一页，也就是刷新一次。每多一个账号，就加一次那个平台的单价

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [抖音用户视频](../apis/douyin/users/videos/list.md) | 1 | $0.002 | $0.002 |
| [小红书用户笔记](../apis/xiaohongshu/users/notes/list.md) | 1 | $0.02 | $0.02 |
| [微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) | 1 | $0.02 | $0.02 |
| 合计 | 3 |  | $0.042 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 要用能在你电脑上运行代码的 AI，比如 Claude Code、Codex。想自己跑，就把脚本存成 `workbench.py`，装好 SDK、设好 Key，运行 `python3 workbench.py`，再打开 `workbench.html`。
- 换成你的账号：只改脚本开头的 `ACCOUNTS`，一行一个。账号名字随便起；第一列的平台名定好就别再改，去重要用。要加视频号，就加一行 `wechat_channels.users.videos.list`，`id` 填以 `@finder` 结尾的账号编号。
- 同一条作品只存一次，按平台加编号认；再次取到时只更新点赞和评论数。某个账号取不到时会跳过它并打印原因，其他账号照常保存。2026-11-29 连着跑了两遍：第一遍 89 条都标 NEW，第二遍 0 条。
- 公众号的文章列表不带互动数，所以公众号文章的 `likes` 和 `comments` 两列是空的。要看阅读、点赞和评论数，再用 `wechat_mp.articles.metrics` 逐篇取，按次另计费，只取新文章就不会多花。
- 小红书的笔记列表不带链接，所以 `url` 一列是空的。要打开某一篇，把最后一列的 `id` 传给 `xiaohongshu.notes.get`，返回里有链接，按次另计费。
- 每天自动更新：让电脑或服务器定时跑这份脚本，Mac 和 Linux 用 cron，Windows 用“任务计划程序”。定时任务读不到你在终端里设的 Key，要另外给它：cron 可以写成 `0 8 * * * DATAXAPI_API_KEY=dx_... /python3的完整路径 /脚本的完整路径`，也就是每天 8 点跑（Python 的完整路径用 `which python3` 查）；Windows 把 Key 加到用户环境变量里。刷新一次每个账号各取一页，一天刷新几次就按几次算。
- Key 只放在跑脚本的那台机器的环境变量里。生成的网页里没有 Key，可以发给同事看；要是让 AI 改成在线网站，Key 也要留在服务端，不要写进网页代码。

## 完整脚本

上面这件事写成一个能直接跑的脚本：Python，用 SDK，Key 从 DATAXAPI_API_KEY 读。它写出 workbench.db、workbench.html 和 posts.csv 三个文件，最后打印调了几次、取到几条、扣了多少。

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

import html
import os
import sqlite3
from datetime import datetime, timezone
from dataxapi import APIConnectionError, DataXAPIError

# The files are kept beside this script, wherever it is started from.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 1. The accounts to follow: platform, any name you like, endpoint, account. Put your own here; each is one call a refresh.
ACCOUNTS = [
    ("Douyin", "Account A", "douyin.users.videos.list", {"id": "MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8"}),
    ("Xiaohongshu", "Account B", "xiaohongshu.users.notes.list", {"id": "63bed214000000002702b862"}),
    ("WeChat", "Account C", "wechat_mp.accounts.articles.list", {"id": "gh_13c97ab93ce8"}),
]

# 2. Keep every post once, by platform and ID, with its latest counts. An account that fails is skipped; what the
#    others gave is kept.
db = sqlite3.connect("workbench.db")
db.execute("""create table if not exists posts (platform text, id text, account text, title text, url text,
    published_at text, likes integer, comments integer, first_seen text, primary key (platform, id))""")
now = datetime.now(timezone.utc).isoformat(timespec="seconds")
for platform, account, capability, params in ACCOUNTS:
    try:
        posts = run(capability, params)["data"]["items"]
    except (DataXAPIError, APIConnectionError) as error:
        print(f"skipped {account}: {error}")
        continue
    for post in posts:
        metrics = post.get("metrics") or {}
        db.execute("""insert into posts values (?, ?, ?, ?, ?, ?, ?, ?, ?) on conflict (platform, id) do update set
            likes = excluded.likes, comments = excluded.comments""",
            (platform, str(post.get("id") or post.get("url")), account, (post.get("title") or post.get("text") or "")[:80],
             post.get("url"), post.get("published_at"), metrics.get("likes"), metrics.get("comments"), now))
        fetched += 1
    db.commit()

# 3. A page for the browser and a CSV, newest first; the posts found for the first time are marked NEW.
COLUMNS = ["new", "platform", "account", "title", "url", "published_at", "likes", "comments", "id"]
rows = db.execute("""select case when first_seen = ? then 'NEW' else '' end, platform, account, title, url, published_at,
    likes, comments, id from posts order by published_at desc""", (now,)).fetchall()

with open("posts.csv", "w", newline="", encoding="utf-8-sig") as file:
    csv.writer(file).writerows([COLUMNS, *(map(safe, row) for row in rows)])

def cell(name, value):
    text = html.escape("" if value is None else str(value))
    is_link = name == "url" and text.startswith(("https://", "http://"))
    return f'<td><a href="{text}">open</a></td>' if is_link else f"<td>{text}</td>"

table = "".join("<tr>" + "".join(cell(name, value) for name, value in zip(COLUMNS, row)) + "</tr>" for row in rows)
with open("workbench.html", "w", encoding="utf-8") as file:
    file.write('<!doctype html><meta charset="utf-8"><title>Workbench</title>'
               "<style>body{font:14px system-ui;margin:24px}td,th{padding:6px 10px;border-bottom:1px solid #ddd;text-align:left}</style>"
               f"<h1>Workbench</h1><p>Refreshed {now}: {sum(row[0] == 'NEW' for row in rows)} new of {len(rows)}</p>"
               "<table><tr>" + "".join(f"<th>{name}</th>" for name in COLUMNS) + f"</tr>{table}</table>")

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-11-29 真实跑过一次：调用 3 次，写出 89 行，扣费 $0.042。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 小红书用户笔记，$0.02 / 次
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 抖音用户视频连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.users.videos.list` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁能拒绝深夜失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 9,137 | 822 | 2,501 | 2026-10-28 13:00 |
| 在如此极寒的天气下，居住在这样的庇护所中生存一晚，你愿意… | 荒… | 21,391 | 3,387 | 3,403 | 2026-10-26 13:30 |
| 谁能拒绝晚上失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 15,242 | 5,902 | 3,202 | 2026-10-25 13:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 帮我搭一个数据工作台：读取我给你的抖音、小红书、公众号账号最新的作品，按编号去重存进 SQLite，生成一个按发布时间排序的网页和一张 CSV，新作品标出来。Key 从环境变量 DATAXAPI_API_KEY 读，先告诉我刷新一次要花多少钱。

## 接着看

- [不开年费，怎么让 AI 每周盯同行的公众号、小红书和抖音](../answers/track-competitors-with-ai-pay-per-lookup.md)
- [TrendRadar 怎么加公众号、小红书数据](../answers/trendradar-wechat-xiaohongshu.md)
- [怎么用 AI 给账号做诊断和复盘](../answers/ai-account-audit-and-review.md)
- [在 Claude Code、Codex 里怎么取抖音、公众号、小红书数据？](../answers/claude-code-codex-china-social-data.md)
- [小红书 Skill、抖音 Skill 怎么接](../answers/xiaohongshu-douyin-skill.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/social-media-workbench/
