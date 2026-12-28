# Kuaishou API in Python: videos and comments

Kuaishou Open Platform reads the authorising user's own videos, and its documents list no comment or search endpoint; to search videos and read comments from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 5 calls at the first endpoint’s price. 2 endpoints do it: Kuaishou video search → Kuaishou video comments. The worked example below is 11 calls and costs $0.04 in all; a failed call is not charged.

Search a page of Kuaishou videos on a keyword, take the comments under the first 10, into one CSV: caption, plays, comment text, comment likes, time.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Kuaishou video search

A page of videos for the search terms; each item's `id` is the video ID (starting 3x) and `metrics.views` its plays. ([Kuaishou video search](../apis/kuaishou/videos/search.md), $0.02 / a call)

### Step 2: Kuaishou video comments

Put the video ID into `id` for a page of top-level comments with IP location; the next page comes from `page.next_cursor`. ([Kuaishou video comments](../apis/kuaishou/videos/comments/list.md), $0.002 / a call)

## What the example costs

One page of search results, then a page of comments under 10 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Kuaishou video search](../apis/kuaishou/videos/search.md) | 1 | $0.02 | $0.02 |
| [Kuaishou video comments](../apis/kuaishou/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| Total | 11 |  | $0.04 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- No Kuaishou account, cookie or device identity.
- With only share text, put the whole of it into `url` of `kuaishou.videos.get`; the answer has the video ID.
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

QUERY = "露营装备"
VIDEOS = 10

# 1. A page of videos for the search terms.
videos = run("kuaishou.videos.search", {"query": QUERY})["data"]["items"][:VIDEOS]

# 2. The first page of comments under each.
rows = []
for video in videos:
    for comment in run("kuaishou.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video.get("text"), video["metrics"].get("views"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("kuaishou-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "plays", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Kuaishou video comments, $0.002 a call
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# Kuaishou video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `kuaishou.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 顺… | 0 | 0 | 0 | 4 | 2026-10-10 23:04 |
| 顺… | 0 | 0 | 0 | 23 | 2026-10-09 22:45 |
| 顺… | 0 | 0 | 0 | 48 | 2026-10-10 03:01 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Kuaishou for 露营装备 (camping gear), get the comments under the first 10 videos, as one table: video, comment, likes, IP location.

## Read next

- [Kuaishou MCP server for Claude and Cursor](../answers/kuaishou-mcp.md)
- [Kuaishou data API: videos, users and comments](../answers/kuaishou-data-apis.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](../answers/kuaishou-photo-set-vs-video.md)
- [How to find Kuaishou video and user ids](../answers/kuaishou-video-user-id.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](../answers/social-listening-api-china.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/kuaishou-api-python/
