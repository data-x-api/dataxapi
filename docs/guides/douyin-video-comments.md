# How to export Douyin video comments in bulk

3 endpoints do it: Douyin video search → Douyin video comments → Douyin comment replies. The worked example below is 12 calls and costs $0.042 in all; a failed call is not charged.

Search Douyin for videos on a keyword, take the comments under each video page by page, then open the replies of the busiest comments. You end up with one table of comments: text, commenter, likes, replies and time posted.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Douyin for 露营 (camping), get the first page of comments under the 8 videos with the most comments, then the replies under the 3 comments with the most replies, as one table. Search results have no view count, so rank by `metrics.comments`, and a search page can hold fewer than 8 videos: go on with `page.next_cursor`.

## What the recorded calls returned

- One search page: 7 videos, with a next page, published from 2026-01-17 to 2026-09-12; none had a view count.
- Their comments ran from 15 to 18,625 and their likes from 435 to 399,003.
- One page of comments: 20, with a next page; 5 of the 20 had replies.
- One page of replies under a comment: 20, with a next page; 10 of them had no likes.

## Step by step

### Step 1: Douyin video search

Get a page of videos for your search terms. `sort` orders them by newest or most liked, and `published_within` keeps only those of the last day, week or half year. Each item's `id` is the video ID the next step takes; `metrics.comments` is its comment count, so you can start with the busiest. ([Douyin video search](../apis/douyin/videos/search.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.search(query="露营")
print(result["data"]["items"])
```

### Step 2: Douyin video comments

Put the video ID into `id` and get up to 20 comments a page. For the next page, call again with the answer's `page.next_cursor` as `cursor`. Each comment's `id` and `post_id`, with its reply count in `metrics.comments`, go into the next step. ([Douyin video comments](../apis/douyin/videos/comments/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.comments.list(id="7694940173372575014")
print(result["data"]["items"])
```

### Step 3: Douyin comment replies

For a comment with many replies, put its `id` into `id` and its `post_id` into `post_id` to get the replies under it, up to 20 a page, paged the same way as the comments. ([Douyin comment replies](../apis/douyin/comments/replies/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.comments.replies.list(id="7655660369926603557", post_id="7655283400210664719")
print(result["data"]["items"])
```

## What the example costs

One page of search results (8 videos), the first page of comments under each, then the replies under 3 of those comments

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Douyin video search](../apis/douyin/videos/search.md) | 1 | $0.02 | $0.02 |
| [Douyin video comments](../apis/douyin/videos/comments/list.md) | 8 | $0.002 | $0.016 |
| [Douyin comment replies](../apis/douyin/comments/replies/list.md) | 3 | $0.002 | $0.006 |
| Total | 12 |  | $0.042 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- If you have the video links and only need the table, use our open-source command [douyin-comments-export](https://github.com/data-x-api/douyin-comments-export): with uv, `uvx douyin-comments-export VIDEO_LINK` writes the comments to a CSV, `--replies` adds the replies, and it quotes the price first.
- Comments and replies come up to 20 a page. A `page.next_cursor` is good for an hour: use it within that time to go on.
- Search results carry no view count (`metrics.views`) and comments have no link of their own (`url`); `meta.unavailable` lists them. For the commenter's IP location, add `view=full` and read `ext.ip_location`.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin comment replies, $0.002 a call
npx dataxapi call douyin.comments.replies.list 'id=7655660369926603557' 'post_id=7655283400210664719'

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

> Search Douyin for 露营 (camping), get the first page of comments under the top 8 videos, then the replies under the 3 comments with the most replies, as one table.

## Read next

- [How do I export Douyin comments in bulk to find what users want?](../answers/export-douyin-comments-user-needs.md)
- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](../answers/douyin-comment-ip-location-stats.md)
- [Can Douyin's open platform read other people's videos and comments?](../answers/douyin-open-platform-api.md)
- [How do I export Douyin data?](../answers/export-douyin-data.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](../answers/api-response-too-many-tokens.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/douyin-video-comments/
