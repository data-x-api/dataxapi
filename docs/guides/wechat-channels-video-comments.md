# How to get WeChat Channels video comments

2 endpoints do it: WeChat Channels video detail → WeChat Channels video comments. The worked example below is 4 calls and costs $0.08 in all; a failed call is not charged.

You get the comments under a WeChat Channels (视频号) video, page after page: text, commenter's name, likes, time and IP location, with the video's own like, comment, forward and save counts beside them.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: WeChat Channels video detail

Get the video by its ID, a string of digits: the `id` a video list gives, such as the account's own videos or those of one of its collections. `metrics.comments` tells you roughly how many pages of comments there are; the next step takes the same ID. ([WeChat Channels video detail](../apis/wechat_channels/videos/get.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_channels.videos.get(id="14559898883113486609")
print(result["data"]["item"])
```

### Step 2: WeChat Channels video comments

Get the comments by the video's ID. For the next page, send `page.next_cursor` as `cursor`, until `page.has_more` is false. ([WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_channels.videos.comments.list(id="14559898883113486609")
print(result["data"]["items"])
```

## What the example costs

the video's detail, then three pages of its comments

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Channels video detail](../apis/wechat_channels/videos/get.md) | 1 | $0.02 | $0.02 |
| [WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md) | 3 | $0.02 | $0.06 |
| Total | 4 |  | $0.08 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- To get a table with replies as well, use our open-source command [wechat-channels-video-comments](https://github.com/data-x-api/wechat-channels-video-comments): with uv, run `uvx wechat-channels-video-comments` and a video's share link. It writes the comments and replies to CSV, quoting the price first. To get the link, tap Share on the video in WeChat, then Copy Link.
- About 24 comments a page, 30 at most; a cursor works for an hour.
- Only top-level comments are returned, without their reply counts. A commenter has a name and an avatar but no handle: `author.id` is an anonymous ID the platform makes for the comment list and opens no account.
- The video detail has no play count and no link. A count WeChat shows as “10万+” comes as 100002 and is marked a lower bound in `approximate`.
- When the platform does not give a video (one posted the same day can be like this), the call is reported as an error, may be retried once and is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels video detail, $0.02 a call
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# WeChat Channels video comments, $0.02 a call
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# WeChat Channels video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_channels.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 1月1日，星期三。今天是2025年的第一天。曙光初照，晨曦辉映。… |
| Author | 人… |
| Likes | 42,702 |
| Comments | 140 |
| Shares | 576,642 |
| Posted (UTC) | 2024-12-31 20:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to get the first three pages of comments under the WeChat Channels video 14559898883113486609, and tell me what people complain about most.

## Read next

- [Can WeChat Channels comments be exported?](../answers/export-wechat-channels-comments.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](../answers/wechat-channels-play-count.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](../answers/how-to-collect-wechat-channels-data.md)
- [How do I get WeChat Channels data?](../answers/how-to-get-wechat-channels-data.md)
- [How do I export all of a WeChat Channels account's videos?](../answers/export-wechat-channels-account-videos.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/guides/wechat-channels-video-comments/
