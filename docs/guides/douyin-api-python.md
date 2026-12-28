# Does Douyin have an API? Get videos and comments with Python

Douyin Open Platform reads the authorising user's own data, and keyword search of other people's videos is not open at present; to search videos and read comments from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 5 calls at the first endpoint’s price. 2 endpoints do it: Douyin video search → Douyin video comments. The worked example below is 11 calls and costs $0.04 in all; a failed call is not charged.

Search a page of Douyin videos on a keyword, take two pages of comments under the 5 most liked, and write one CSV: caption, likes, comment text, comment likes, time.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Douyin for 露营 (camping) videos from the last week (`published_within` `week`), take the 5 most liked, get two pages of comments under each, and put them in one table. Search results carry no view count, so rank by `metrics.likes`; replies under a comment come from the replies endpoint.

## What the recorded calls returned

- One search page in the default order, with no period set: 7 videos, with a next page, published from 2026-01-17 to 2026-09-12.
- Likes ran from 435 to 399,003; the 3 most liked had 96,505 or more.
- One page of comments: 20, with a next page. The most liked comment had 11,209 likes, and 15 of the 20 had no replies.

## Step by step

### Step 1: Douyin video search

A page of videos for the search terms; `sort` can be newest or most liked, and `published_within` keeps the last day, week or half year. Each item's `id` is the video ID. ([Douyin video search](../apis/douyin/videos/search.md), $0.02 / a call)

### Step 2: Douyin video comments

Put the video ID into `id` for a page of about 20 comments; the next page comes from `page.next_cursor`. With only a link or share text, put it into `url` as it is. ([Douyin video comments](../apis/douyin/videos/comments/list.md), $0.002 / a call)

## What the example costs

One page of search results, then two pages of comments under 5 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Douyin video search](../apis/douyin/videos/search.md) | 1 | $0.02 | $0.02 |
| [Douyin video comments](../apis/douyin/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| Total | 11 |  | $0.04 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- No Douyin account or cookie, and no signatures such as `a_bogus` or `msToken` to produce.
- Replies come from `douyin.comments.replies.list`, with the comment ID and the video ID.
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

QUERY = "露营"
VIDEOS, PAGES = 5, 2

# 1. A page of videos for the search terms; the most liked first.
videos = run("douyin.videos.search", {"query": QUERY})["data"]["items"]
videos = sorted(videos, key=lambda each: -(each["metrics"].get("likes") or 0))[:VIDEOS]

# 2. Two pages of comments under each video.
rows = []
for video in videos:
    cursor = None
    for _ in range(PAGES):
        page = run("douyin.videos.comments.list", {"id": video["id"], **({"cursor": cursor} if cursor else {})})
        for comment in page["data"]["items"]:
            rows.append([video.get("text"), video["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])
        cursor = page["page"]["next_cursor"]
        if not page["page"]["has_more"]:
            break

fetched = len(rows)
with open("douyin-videos-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "video_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Douyin for 露营 (camping) videos from the last week, take the 5 most liked, get two pages of comments under each, as one table.

## Read next

- [Can Douyin's open platform read other people's videos and comments?](../answers/douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](../answers/export-douyin-comments-user-needs.md)
- [How do I export Douyin data?](../answers/export-douyin-data.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](../answers/api-response-too-many-tokens.md)
- [BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?](../answers/bettafish-data-source.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/douyin-api-python/
