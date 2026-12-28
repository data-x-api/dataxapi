# Bilibili API in Python: videos and comments

Bilibili's open platform is for uploaders managing their own channel, with no search among its scopes; the web pages' endpoints need a wbi signature and answer 412 once requests come fast. To search videos and read comments from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 50 calls at the first endpoint’s price. 2 endpoints do it: Bilibili video search → Bilibili video comments. The worked example below is 11 calls and costs $0.022 in all; a failed call is not charged.

Search a page of Bilibili videos on a keyword, take the top comments under the 10 most played, into one CSV: BV id, title, plays, comment text, comment likes.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Bilibili video search

A page of videos for the search terms; `sort` can be newest or most played. Each item's `id` is its BV id and `metrics.views` its plays. ([Bilibili video search](../apis/bilibili/videos/search.md), $0.002 / a call)

### Step 2: Bilibili video comments

Put the BV id into `id` for a page of about 20 comments, most popular first; the next page comes from `page.next_cursor`. ([Bilibili video comments](../apis/bilibili/videos/comments/list.md), $0.002 / a call)

## What the example costs

One page of search results, then a page of comments under 10 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Bilibili video search](../apis/bilibili/videos/search.md) | 1 | $0.002 | $0.002 |
| [Bilibili video comments](../apis/bilibili/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| Total | 11 |  | $0.022 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- No Bilibili account or cookie, and no wbi signature.
- An uploader's videos come from `bilibili.users.videos.list`, by mid (the digits in their space link).
- Without code: connect DataXAPI to Claude or ChatGPT and say the sentence under “In your AI”.

## The whole script

The task above as one script that runs as it is: Python, the SDK, your key from DATAXAPI_API_KEY. It writes a CSV file and ends by printing what it called, fetched and was charged.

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

QUERY = "机械键盘"
VIDEOS = 10

# 1. A page of videos for the search terms; the most played first.
videos = run("bilibili.videos.search", {"query": QUERY})["data"]["items"]
videos = sorted(videos, key=lambda each: -(each["metrics"].get("views") or 0))[:VIDEOS]

# 2. The first page of comments under each, the most popular first.
rows = []
for video in videos:
    for comment in run("bilibili.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video["id"], video.get("title"), video["metrics"].get("views"), comment.get("text"), comment["metrics"].get("likes")])

fetched = len(rows)
with open("bilibili-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["bvid", "title", "plays", "comment", "comment_likes"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video search, $0.002 a call
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# Bilibili video comments, $0.002 a call
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# Bilibili video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `bilibili.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Bilibili for 机械键盘 (mechanical keyboard), take the 10 most played videos and list their top comments as one table.

## Read next

- [Bilibili MCP server for Claude and Cursor](../answers/bilibili-mcp.md)
- [How do I export Bilibili comments in bulk?](../answers/export-bilibili-comments.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](../answers/ai-read-zhihu-bilibili-weibo.md)
- [Bilibili API: videos, comments and uploader data](../answers/bilibili-data-apis.md)
- [Bilibili video comments, newest first, by API](../answers/bilibili-comments-newest-first.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/bilibili-api-python/
