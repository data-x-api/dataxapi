# Weibo API in Python: search posts and get comments

Weibo Open Platform's read endpoints centre on the authorising user, its comment endpoint returns that user's comments only, and an unreviewed app can authorise 15 test accounts; to search public posts and read comments from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 50 calls at the first endpoint’s price. 2 endpoints do it: Weibo realtime search → Weibo post comments. The worked example below is 12 calls and costs $0.024 in all; a failed call is not charged.

Search two pages of Weibo posts on a keyword, take the comments under the 10 with the most comments, into one CSV: post text, reposts and comments, comment text, comment likes.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Weibo for 新能源汽车 (new-energy cars), get the comments under the 10 posts with the most comments as one table, and sum up what people argue about. Many posts have no comments and no view count, so go through a few pages and rank by `metrics.comments`.

## What the recorded calls returned

- One search page: 9 posts, all from the same day, 2026-10-12, with a next page.
- 4 of the 9 had no comments; the most had 35. Only 1 of the 9 had a view count (`metrics.views` is null on the rest).
- One page of comments: 20, with a next page; 6 of them had replies, the most 24.

## Step by step

### Step 1: Weibo realtime search

A page of posts for the search terms, newest first; `metrics.comments` is the comment count and `id` the post ID. Long posts are cut short here. ([Weibo realtime search](../apis/weibo/posts/search.md), $0.002 / a call)

### Step 2: Weibo post comments

Put the post ID into `id` for a page of about 20 comments with IP location; the next page comes from `page.next_cursor`. ([Weibo post comments](../apis/weibo/posts/comments/list.md), $0.002 / a call)

## What the example costs

Two pages of search results, then a page of comments under 10 posts

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Weibo realtime search](../apis/weibo/posts/search.md) | 2 | $0.002 | $0.004 |
| [Weibo post comments](../apis/weibo/posts/comments/list.md) | 10 | $0.002 | $0.02 |
| Total | 12 |  | $0.024 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- For a long post in full, use `weibo.posts.get`. No Weibo account or cookie.
- The hot search list is `weibo.trends.list`, 50 terms.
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

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Weibo post comments, $0.002 a call
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# Weibo realtime search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `weibo.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Weibo for 新能源汽车 (new-energy cars), get the comments under the 10 posts with the most comments as one table, and sum up what people argue about.

## Read next

- [Weibo MCP server for Claude and Cursor](../answers/weibo-mcp.md)
- [My Weibo scraper got blocked: what now?](../answers/weibo-scraper-blocked.md)
- [Weibo data API: posts, comments and trending](../answers/weibo-data-apis.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](../answers/chinese-social-media-brand-monitoring.md)
- [Weibo video plays by API](../answers/weibo-video-play-count.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/weibo-api-python/
