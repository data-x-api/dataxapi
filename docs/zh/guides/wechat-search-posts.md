# 如何用接口查微信搜一搜的结果

要把微信搜一搜的公众号和文章分别导出来，用 DataXAPI 搜两次，第一次找账号，第二次只搜文章。两边各取第一页，合计 $0.04，搜“上海博物馆”这次拿到 10 个候选账号和 15 篇文章。账号表用原始编号认号，文章表保留标题和原链，两路分别翻页存成 CSV，文章可能来自不同账号。

## 分开导出账号和文章

用 [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) 找号，用 [`wechat.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md) 加 `type=article` 找文章，每页各 $0.02。2027-01-01 通过 DataXAPI 的 MCP 工具各取了第一页。接好工具后，可以把这段话交给能写本地文件的助手。

> 用 DataXAPI 调用 `wechat.accounts.search` 和 `wechat.posts.search`，两次都用 `query=上海博物馆`，第二次加 `type=article`。每路只取一页，总计最多 $0.04。把账号和文章分别写到 `accounts.jsonl` 和 `articles.jsonl`，每行只保存一个结果对象，保留原字段名，跳过说明和账单。某一路报错就停下，保留另一路的文件。

接下来在文件所在的目录运行这段 Python 3。它只在本地转表，重复运行不会再调接口。

```python
import csv, json
from pathlib import Path

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

for name, fields in [("accounts", ["name", "id"]), ("articles", ["title", "url"])]:
    lines = Path(name + ".jsonl").read_text(encoding="utf-8").splitlines()
    rows = [json.loads(line) for line in lines if line.strip()]
    with open(name + ".csv", "w", encoding="utf-8-sig", newline="") as f:
        out = csv.writer(f)
        out.writerow(fields)
        for row in rows:
            out.writerow([cell(row[key]) for key in fields])
```

用 REST 接口继续导出时，两路分别将上次响应的 `page.next_cursor` 传给同一路的 `cursor`，看到 `page.has_more` 为 false 就停。想查某一个号发过什么，用账号表里的原始编号查[这个号的文章列表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md)，不要拿关键词命中当作归属证明。

## 也要视频号作品时，怎么混合搜

去掉 `type=article`，只用微信搜一搜综合搜索。下面改用同一个接口连取两页，合计 $0.04，失败的调用不收费。

拿到微信搜一搜里一个词的搜索结果，一页一页往下翻：公众号文章和视频号作品混在一起，每条有标题或文案、来源账号名称和发布时间；文章带链接，视频带点赞和收藏数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信搜一搜综合搜索

按 `query` 搜。每条的 `type` 说明是文章还是视频。`sort` 可以按相关、最新或最热排，`published_within` 只要最近一段时间的。翻下一页时把 `page.next_cursor` 作为 `cursor` 传进去，直到 `page.has_more` 为 false。（[微信搜一搜综合搜索](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md)，$0.02 / 一次）

## 示例花多少钱

一个词的两页搜索结果

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信搜一搜综合搜索](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md) | 2 | $0.02 | $0.04 |
| 合计 | 2 |  | $0.04 |

价格按示例所用接口逐页计算。失败的调用不收费。

## 要知道的

- 搜一搜不给账号编号，只给账号名称。要看这个号的其他文章，用文章详情接口打开其中一篇的链接，返回里的 `author.id` 就是它的原始编号。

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

def cell(value):
    """Text a spreadsheet would run as a formula gets a ' in front and shows as text."""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

QUERY = "咖啡店开业"
PAGES = 2

# WeChat Search results, articles and Channels videos mixed: type says which.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat.posts.search", {"query": QUERY, **({"cursor": cursor} if cursor else {})})
    for item in page["data"]["items"]:
        rows.append([item.get("type"), item.get("published_at"), item["author"].get("name"), item.get("title"), item.get("url")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("wechat-search.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["type", "published_at", "account", "title", "url"], *(map(cell, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 2 次，写出 40 行，扣费 $0.04。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 微信搜一搜综合搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.posts.search` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 在微信搜一搜里搜“咖啡店开业”，取两页，列出每条的类型、来源账号、标题和日期。

## 接着看

- [微信指数怎么查趋势，能批量取吗](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/wechat-index-keyword-trends.md)
- [微信搜一搜怎么只搜公众号文章，不要视频号？](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/wechat-search-articles-only.md)
- [怎么让 AI 每周从公众号里收集一类信息（优惠活动、招聘、招标）？](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/wechat-weekly-keyword-collection.md)
- [如何查看某个行业的公众号爆款文章](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/wechat-official-account-hit-articles-by-industry.md)
- [微信搜一搜联想词（下拉词）怎么批量取？](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/wechat-search-suggestions-api.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-search-posts/
