# How to get Xiaohongshu (RedNote) note comments in bulk

3 endpoints do it: Xiaohongshu note search → Xiaohongshu note comments → Xiaohongshu comment replies. The worked example below is 14 calls and costs $0.28 in all; a failed call is not charged.

Search Xiaohongshu (RedNote) for notes on a keyword, take the top-level comments under each note, then open the replies of the busiest comments. You end up with one table of comments: text, commenter, likes, replies and time posted.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Xiaohongshu for 咖啡 (coffee), get the first page of comments under the 10 notes with the most comments, then the replies under the 3 comments with the most replies, as one table. Comments come about 10 a page and top-level only, and some notes have none, so pick the notes by `metrics.comments` first.

## What the recorded calls returned

- One search page: 15 notes; 4 had no comments, and the most commented had 404.
- One page of comments under a note: 10, with a next page. None of the 10 had replies, and 8 had no likes.
- One page of replies under a comment: 5, with a next page; their likes ran from 1 to 639.
- The whole script, run on 2026-10-29, made 6 calls and wrote 50 rows.

## Step by step

### Step 1: Xiaohongshu note search

Get a page of notes for your search terms; `sort` can put the newest or the most liked first. Each item's `id` is the note ID, passed as it is to the next step; `metrics.comments` is its comment count, so you can start with the busiest. ([Xiaohongshu note search](../apis/xiaohongshu/notes/search.md), $0.02 / a call)

### Step 2: Xiaohongshu note comments

Put the note ID into `id` to get a page of top-level comments, newest first. For the next page, call again with `page.next_cursor` as `cursor`. Each comment's `id`, `post_id` and reply count (`metrics.comments`) go into the next step. ([Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md), $0.02 / a call)

### Step 3: Xiaohongshu comment replies

For a comment with many replies, put its `id` into `id` and its `post_id` into `post_id` to get the replies under it. Each reply's `parent_id` is the comment it answers directly. ([Xiaohongshu comment replies](../apis/xiaohongshu/comments/replies/list.md), $0.02 / a call)

## What the example costs

One page of search results, the first page of comments under 10 of the notes, then the replies under 3 of those comments

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Xiaohongshu note search](../apis/xiaohongshu/notes/search.md) | 1 | $0.02 | $0.02 |
| [Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md) | 10 | $0.02 | $0.20 |
| [Xiaohongshu comment replies](../apis/xiaohongshu/comments/replies/list.md) | 3 | $0.02 | $0.06 |
| Total | 14 |  | $0.28 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- If you have the note's link and only need the tables, use our open-source command [xiaohongshu-search-comments](https://github.com/data-x-api/xiaohongshu-search-comments): with uv, `uvx xiaohongshu-search-comments --url NOTE_LINK` writes the note and its comments to CSV, and it quotes the price first.
- Comments come about 10 a page, 20 at most, top-level only: replies come from the replies endpoint. A `page.next_cursor` is good for an hour.
- A note ID is 24 hexadecimal characters. For an ID that matches no note, the comments endpoint answers not found and charges nothing.
- Comments have no link of their own (`url`). The IP location is there only where the platform shows one: add `view=full` and read `ext.ip_location`.
- For many pages of comments under one note there is no loop to write: send `POST /v1/collect` the `capability` (`xiaohongshu.notes.comments.list`), its `params` (the note's `id`), `items` (how many) and `max_spend` (the most to spend), and the server pages and drops repeats. It stops when it has enough comments, when there are no more, or when another page would pass the spending limit. It also pauses after 20 seconds: if `done` is false, check `next`, then resend the original request with the returned `collection_id`, within an hour of the first one. Each page is charged as usual and the last one comes whole: asked for 20 on 2026-11-29, it read 2 pages and returned 25 for $0.04. Replies still come from the replies endpoint.
- Once `done` is true, request `GET /v1/collections/{collection_id}?format=csv` with your key to download the CSV, one column per field; add `&view=full` for the IP location. It is free and available for 24 hours.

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
NOTES = 5

# 1. A page of notes for the search terms.
notes = run("xiaohongshu.notes.search", {"query": QUERY})["data"]["items"][:NOTES]

# 2. The first page of comments under each note.
rows = []
for note in notes:
    for comment in run("xiaohongshu.notes.comments.list", {"id": note["id"]})["data"]["items"]:
        rows.append([note["id"], comment.get("published_at"), comment["author"].get("name"), comment["metrics"].get("likes"), comment.get("text")])

fetched = len(rows)
with open("xiaohongshu-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["note_id", "published_at", "commenter", "likes", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 6 calls, 50 rows written, $0.12 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu comment replies, $0.02 a call
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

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

> Search Xiaohongshu for 咖啡 (coffee), get the first page of comments under the top 10 notes, then the replies under the 3 comments with the most replies, as one table.

## Read next

- [How do I export Xiaohongshu comments in bulk to find what users complain about?](../answers/export-xiaohongshu-comments-pain-points.md)
- [How do I spot complaints about my brand on Xiaohongshu at low cost?](../answers/spot-xiaohongshu-brand-complaints.md)
- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](../answers/mediacrawler-alternative.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](../answers/xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](../answers/xiaohongshu-dify.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/xiaohongshu-note-comments/
