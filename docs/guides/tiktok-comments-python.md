# How to get TikTok comments with Python

2 endpoints do it: TikTok video search → TikTok video comments. The worked example below is 11 calls and costs $0.022 in all; a failed call is not charged.

You get the comments under the TikTok videos on a topic: text, commenter, likes, reply count and time, 50 to a page. Every step below has its Python beside cURL, TypeScript and the command line.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search TikTok for “space station”, take the 5 videos with the most comments, and get two pages of comments under each (50 a page) into one table with each comment's likes and reply count. Replies are not in that list (a comment's `metrics.comments` only counts them), and a video with no comments comes back as an empty page, not an error.

## What the recorded calls returned

- One page of the video search: 30 videos, with a next page. Their comment counts ran from 0 to 10,625 and their views from 272 to 5,986,629, so rank by `metrics.comments` before fetching comments.
- One page of comments under a video: 50, with a next page. 26 of the 50 had replies of their own; their likes ran from 0 to 2,724.
- None of the 50 comments came with a link of its own (`url`).

## Step by step

### Step 1: TikTok video search

Search TikTok videos for your keyword. Each result has its `id` and its comment count in `metrics.comments`; the next step takes the `id`. Already have the video's link? Skip this step: the next one takes a link as `url` too. ([TikTok video search](../apis/tiktok/videos/search.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.search(query="space station")
print(result["data"]["items"])
```

### Step 2: TikTok video comments

Get the comments of each video by its `id`. In Python, loop: pass `page.next_cursor` as `cursor` until `page.has_more` is false, and add `data.items` to your table on each pass. ([TikTok video comments](../apis/tiktok/videos/comments/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.comments.list(id="7665840565958872333")
print(result["data"]["items"])
```

## What the example costs

one page of search results, then two pages of comments under each of the first 5 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [TikTok video search](../apis/tiktok/videos/search.md) | 1 | $0.002 | $0.002 |
| [TikTok video comments](../apis/tiktok/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| Total | 11 |  | $0.022 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Comments come 50 a page and the search 30 a page; a cursor works for an hour.
- Replies to a comment are not in this list. A comment's `metrics.comments` is its reply count, and the comment replies endpoint gets the replies by the comment's ID and its video's ID.
- A comment has no link of its own: `url` is not returned.
- What 1,000 videos and comments come to here and at other services: [TikTok data API alternatives: price per 1,000 videos and comments](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md).
- A video that does not exist cannot be told from a video without comments: both come back as an empty page.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok video comments, $0.002 a call
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `tiktok.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to search TikTok for “space station”, get two pages of comments under each of the top 5 videos, and put them in one table.

## Read next

- [Can ChatGPT read TikTok?](../answers/can-chatgpt-read-tiktok.md)
- [How do I export TikTok comments to CSV?](../answers/export-tiktok-comments-csv.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](../answers/api-response-too-many-tokens.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](../answers/social-media-data-api-price-per-1000-posts.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/tiktok-comments-python/
