# Where do you see WeChat Channels plays? What can be had of someone else's Channels videos

4 figures can be had, plays cannot: Channels does not show plays to viewers, and an author sees their own in the Channels assistant. For anyone's video, wechat_channels.videos.metrics gives likes, comments, shares and saves by video ID, at $0.015 a call; the video list and detail add the time and length. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the latest counts of a WeChat Channels video by its ID: likes, comments, shares, saves, with its description and account | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which figures can be had?

Above 100,000 saves the platform shows “100k+”, and the figure here is that floor.

| What | Which endpoint |
| --- | --- |
| One video's likes, comments, shares, saves | `wechat_channels.videos.metrics` (cheaper; the figures may be hours old, as `ext.counted_at` says) or `wechat_channels.videos.get` |
| Every video of an account | `wechat_channels.users.videos.list`: a page newest first, each with the four figures and the length |
| The account | `wechat_channels.users.get`: name, bio, IP location, video count |
| The comments themselves | `wechat_channels.videos.comments.list` |

## What cannot be had?

Plays and completion are shown only to the author, and no endpoint gives them. To compare which videos did better, rank by likes, shares and saves, or see who comes first for a term in WeChat Search (`wechat_channels.videos.search` with `sort=popular`).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels video stats, $0.015 a call
npx dataxapi call wechat_channels.videos.metrics 'id=14940144898316503592'

# WeChat Channels video detail, $0.02 a call
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels account videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_channels.videos.metrics` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Author | 新… |
| Likes | 3,745 |
| Comments | 7 |
| Shares | 1,316 |
| Favorites | 5,999 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get the last 30 videos of this Channels account (ID), rank them by likes and shares, and list the top 10's caption, length and time

## Read next

- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- [How do I export all of a WeChat Channels account's videos?](export-wechat-channels-account-videos.md)
- [Can WeChat Channels comments be exported?](export-wechat-channels-comments.md)
- [How do I export WeChat Channels data?](export-wechat-channels-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-channels-play-count/
