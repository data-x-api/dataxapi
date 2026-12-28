# Can WeChat Channels comments be exported?

Yes: 3 pages of comments under each of 10 videos come to about $0.68, for about 720 comments, through wechat_channels.videos.comments.list at $0.02 a page. Each comment has its text, commenter's name, likes, time and IP location. We found no comment export in the Channels assistant's own description. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |
| Get a page of the replies under a comment on a WeChat Channels video, by the comment's and the video's IDs: text, replier, likes | [`wechat_channels.comments.replies.list`](../apis/wechat_channels/comments/replies/list.md) | $0.015 a call |
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What WeChat's own tools say

The Channels assistant's page describes comments under interaction management: browsing them, managing them and replying. Its download wording is under the data centre, for videos' detailed data. The list of the assistant's API covers live records, shop windows, lead forms, live dashboards and a sales compass, with no endpoint for a video's comments. That is what the two pages say; we could not log in to look further.

## How to export them

1. Get the videos. `wechat_channels.users.search` finds the account by its exact name, at $0.06, and `wechat_channels.users.videos.list` gives about 15 videos a page, at $0.02. `metrics.comments` shows which videos are worth reading.

2. Only have a share link? `wechat_channels.videos.get` takes it, at $0.02, and its `id` is the video's ID.

3. Export. `dataxapi call wechat_channels.videos.comments.list id=VIDEO_ID --pages 3 --max-spend 0.06 --out comments.json`, about 24 comments a page. It is JSON, which a few lines of code or your AI turn into a CSV or an Excel file. Or tell your AI: “Take 3 pages of comments under these videos and make a spreadsheet, without the commenters' names.” `view=full` adds the IP location.

| Job | Calls | Comes to |
| --- | --- | --- |
| Find the account, one page of its videos | 1 × $0.06 + 1 × $0.02 | $0.08 |
| 3 pages of comments under 10 videos | 30 × $0.02 | $0.60 |
| Replies under 20 comments, one page each | 20 × $0.015 | $0.30 |

## Good to know

The list holds top-level comments, without a count of each one's replies. Replies are a separate call, `wechat_channels.comments.replies.list`, about 10 a page, with the comment's `id` and its `post_id`. A commenter has a name and an avatar, and `author.id` is an anonymous ID that opens no account. DataXAPI reads public data only. Leave names out of what you analyse and share.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels video comments, $0.02 a call
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# WeChat Channels comment replies, $0.015 a call
npx dataxapi call wechat_channels.comments.replies.list 'id=14462557903411284138' 'post_id=14462543356698040491'

# WeChat Channels account search, $0.06 a call
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# WeChat Channels video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_channels.videos.comments.list` returned, recorded on 2026-10-13. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 岁序更替 万象更新 你好 2025… | 薯… | 132 | 2024-12-31 23:22 |
| 刚刚睡醒，谁懂啊… | 芷… | 41 | 2024-12-31 20:36 |
| 岁序更替，万象更新 心怀暖阳，梦想… | 林… | 10 | 2025-01-01 00:21 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [WeChat Channels assistant (视频号助手)](https://channels.weixin.qq.com/)
- [WeChat docs: the Channels assistant's API](https://developers.weixin.qq.com/doc/channels/api/channels/)

## Read next

- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [How do I export all of a WeChat Channels account's videos?](export-wechat-channels-account-videos.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- [Which WeChat Channels account is linked to an Official Account? Watching both together](wechat-official-account-linked-channels.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-wechat-channels-comments/
