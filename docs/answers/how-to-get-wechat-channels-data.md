# How do I get WeChat Channels data?

Call DataXAPI's WeChat Channels (视频号) endpoints with a video's or an account's ID: a video's likes, comments, forwards and saves, the comments under it, an account's profile and videos, the videos in its collections, and a keyword search of Channels videos through WeChat Search. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get every public collection of a WeChat Channels account by the account's ID: name, description, cover, number of videos | [`wechat_channels.users.collections.list`](../apis/wechat_channels/users/collections/list.md) | $0.02 a call |
| Get a page of the videos in a WeChat Channels collection by the collection's ID, in the collection's own order (oldest first), 20 a page | [`wechat_channels.collections.videos.list`](../apis/wechat_channels/collections/videos/list.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What there is

By a video's ID, a string of digits: its description, author, time, and like, comment, forward and save counts, and its top-level comments with the commenter's name, likes, time and IP location. By an account's ID (`v2_…@finder`): its name, signature, avatar, IP location and number of videos, its videos newest first, 15 a page, and all its public collections. By a collection's ID: the videos in it, 20 a page. By search terms, through WeChat Search: videos with their description, the account's name, likes and saves, length and cover.

A video found by search comes with the search result's encrypted ID and its account's name only: that ID is not one the video detail and comments take, and may differ in a later search.

## Where the IDs come from

A video's `author.id` is the account's ID. A WeChat Official Account (公众号) profile names its linked Channels account in `ext.channels_id`, so an Official Account's original ID leads to its Channels account.

From the account, its video list gives the video IDs that the video detail and the comments take; so does a collection's video list, whose IDs come from the collection list.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels video detail, $0.02 a call
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# WeChat Channels video comments, $0.02 a call
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# WeChat Channels account profile, $0.02 a call
npx dataxapi call wechat_channels.users.get 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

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

## Read next

- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [Can WeChat Channels comments be exported?](export-wechat-channels-comments.md)
- [How do I export WeChat Channels data?](export-wechat-channels-data.md)
- [What WeChat data APIs are there? Official Accounts, Channels and WeChat Search](wechat-data-apis.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/how-to-get-wechat-channels-data/
