# How to search and export Xiaohongshu (RedNote) notes by keyword

2 endpoints do it: Xiaohongshu note search → Xiaohongshu note detail. The worked example below is 13 calls and costs $0.26 in all; a failed call is not charged.

Search Xiaohongshu (RedNote) notes on a keyword page by page, then get each note's full text and hashtags by ID. You end up with one table of notes: title, text, author, likes, favorites, comments, shares and images.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Xiaohongshu (RedNote) for 咖啡 (coffee), go through 3 pages, then get the full text and hashtags of the 10 most liked notes by their `id`, as one table. Search results carry only an excerpt, no hashtags and no view count, and the default order mixes in notes up to a year old: add `sort` `latest` for recent ones.

## What the recorded calls returned

- One search page: 15 notes (the platform's ads are dropped), with a next page, published from 2025-10-21 to 2026-10-04.
- Likes ran from 4 to 1,648, and 4 of the 15 notes had no comments.
- One note in full: 5 hashtags and 9 images, with 927 likes, 122 comments and 256 shares.

## Step by step

### Step 1: Xiaohongshu note search

Get a page of notes for your search terms, with `sort` set to relevance, newest or most liked. For more, pass `page.next_cursor` as `cursor` and go on. The `text` here is only the excerpt on the result card, and titles lose their emoji: take each item's `id` to the next step for the whole note. ([Xiaohongshu note search](../apis/xiaohongshu/notes/search.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.search(query="咖啡")
print(result["data"]["items"])
```

### Step 2: Xiaohongshu note detail

Put the note ID into `id` (or the note's long web link into `url`) to get the whole text, its hashtags (`hashtags`), the accounts it mentions (`mentions`) and its images (`images`). ([Xiaohongshu note detail](../apis/xiaohongshu/notes/get.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.get(id="6ac76250000000000a021233")
print(result["data"]["item"])
```

## What the example costs

Three pages of search results, then the whole of 10 of the notes

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Xiaohongshu note search](../apis/xiaohongshu/notes/search.md) | 3 | $0.02 | $0.06 |
| [Xiaohongshu note detail](../apis/xiaohongshu/notes/get.md) | 10 | $0.02 | $0.20 |
| Total | 13 |  | $0.26 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Search returns up to 20 a page. The ads the platform mixes into results are not notes and are dropped, so a page may hold fewer than 20. A `page.next_cursor` is good for an hour.
- Search results carry no author follower count and no hashtags, and neither endpoint has a view count (`metrics.views`); `meta.unavailable` lists such fields.
- For note detail, pass the note ID as `id`. Use `url` for a full link, an xhslink.com short link or share text containing the link.
- The command line is the quickest way to export: `dataxapi call` with `--pages` walks several pages (each charged on its own, with `--max-spend` as the cap), and `--out` writes the result to a JSON file.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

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

> Search Xiaohongshu for 咖啡 (coffee), go through 3 pages, then get the full text and hashtags of the top 10 notes, as one table.

## Read next

- [How do I check Xiaohongshu note search rankings in bulk?](../answers/xiaohongshu-search-rank-tracking.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](../answers/xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](../answers/xiaohongshu-dify.md)
- [How do I sync Xiaohongshu note data to a Feishu Base?](../answers/xiaohongshu-feishu-base.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](../answers/xiaohongshu-mcp-300011.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/guides/xiaohongshu-search-export-notes/
