# Does Xiaohongshu (RedNote) have an API? Get notes and comments with Python

Xiaohongshu's open platform covers e-commerce only (orders, products, logistics), with no endpoint for notes, comments or search; to read notes and comments from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 5 calls at the first endpoint’s price. 2 endpoints do it: Xiaohongshu note search → Xiaohongshu note comments. The worked example below is 11 calls and costs $0.22 in all; a failed call is not charged.

Search for a page of notes on a keyword, take the comments under the first 10, and write one CSV: note title, likes, comment text, comment likes, time. First `pip install dataxapi`, with your key in the `DATAXAPI_API_KEY` environment variable.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Xiaohongshu for 咖啡 (coffee), get the first page of comments under the first 10 notes, and make one table: note title, comment, likes. Skip notes whose `metrics.comments` is 0 to save calls, and get replies separately, as the comment list is top-level only.

## What the recorded calls returned

- One search page: 15 notes, with a next page; 4 of the 15 had no comments.
- None of the 15 search results carried hashtags or the author's follower count.
- One page of comments: 10, with a next page, written between 2026-09-21 and 2026-10-11; their likes ran from 0 to 2.

## Step by step

### Step 1: Xiaohongshu note search

A page of notes for the search terms; `sort` can be newest or most popular. Each item's `id` is the note ID and `metrics.likes` its likes. ([Xiaohongshu note search](../apis/xiaohongshu/notes/search.md), $0.02 / a call)

### Step 2: Xiaohongshu note comments

Put the note ID into `id` for a page of top-level comments. For the next page, call again with `page.next_cursor` as `cursor`. ([Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md), $0.02 / a call)

## What the example costs

One page of search results, then a page of comments under each of the first 10 notes

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Xiaohongshu note search](../apis/xiaohongshu/notes/search.md) | 1 | $0.02 | $0.02 |
| [Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md) | 10 | $0.02 | $0.20 |
| Total | 11 |  | $0.22 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Comments come about 10 a page, top-level only; replies come from `xiaohongshu.comments.replies.list`. A `page.next_cursor` is good for an hour.
- A note ID is 24 hexadecimal characters; with only a link or share text, put it into `url` as it is. No Xiaohongshu account or cookie.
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

QUERY = "咖啡"
NOTES = 10

# 1. A page of notes for the search terms.
notes = run("xiaohongshu.notes.search", {"query": QUERY})["data"]["items"][:NOTES]

# 2. The first page of comments under each note.
rows = []
for note in notes:
    for comment in run("xiaohongshu.notes.comments.list", {"id": note["id"]})["data"]["items"]:
        rows.append([note.get("title"), note["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("xiaohongshu-notes-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["note_title", "note_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Xiaohongshu for 咖啡 (coffee), get the first page of comments under the first 10 notes, and make one table: note title, comment, likes.

## Read next

- [How do I export Xiaohongshu comments in bulk to find what users complain about?](../answers/export-xiaohongshu-comments-pain-points.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](../answers/xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](../answers/xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](../answers/xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](../answers/xiaohongshu-n8n.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/xiaohongshu-api-python/
