# What is a WeChat Channels account ID (…@finder), and what is an export ID?

A WeChat Channels (视频号) account has an ID that starts with v2_ and ends in @finder, which DataXAPI's account endpoints take; it is not the sph… ID the app shows. An export ID (export/…) is the encrypted ID WeChat Search gives a video. Pass it as export_id to get video details before it expires. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The IDs WeChat documents

WeChat's mini program interface `wx.openChannelsActivity` takes `finderUserName`, described as the Channels ID starting with sph, found in Channels Assistant (视频号助手), and `feedId`, the video's feed ID, which WeChat's guide says to copy from the post management page of Channels Assistant. They are for opening a video from a mini program.

## The IDs DataXAPI uses

The account ID `v2_…@finder` is not a format WeChat documents. A public open-source project shows account user names in this form, and every account DataXAPI has recorded has it: `v2_`, a run of hexadecimal characters, `@finder`.

As public open-source tools describe it, a WeChat Search result card names a Channels video by an encrypted ID in a field called `exportId`. DataXAPI gives it as the video's `id` in search results; it is not the numeric ID the video endpoints take, and the same video is not promised the same export ID in a later search.

| ID | Looks like (made up) | In DataXAPI |
| --- | --- | --- |
| Channels ID the app shows | `sph` and letters | Not taken |
| Account ID | `v2_0123456789abcdef0123456789abcdef@finder` | `id` of `wechat_channels.users.get` and `wechat_channels.users.videos.list`; a video's `author.id` |
| Video ID | Digits, up to 20, kept as text | `id` of `wechat_channels.videos.get` and `wechat_channels.videos.comments.list`; `id` in an account's video list |
| Export ID | `export/` and letters | `id` in `wechat_channels.videos.search` → `export_id` in `wechat_channels.videos.get` |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account profile, $0.02 a call
npx dataxapi call wechat_channels.users.get 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels video detail, $0.02 a call
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# WeChat Channels account videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_channels.users.videos.list` returned, recorded on 2026-10-17. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 《时空回响：云上的印加帝国》第8集·卡哈马卡的陷阱 仅仅一百六十… | 上… | 4 | 0 | 8 | 2026-10-17 04:01 |
| 《时空回响：云上的印加帝国》第7集·兄弟相残 瓦斯卡尔与阿塔瓦尔… | 上… | 17 | 0 | 20 | 2026-10-16 03:57 |
| 《时空回响：云上的印加帝国》第6集·神的惩罚 预言中长胡须的白人… | 上… | 20 | 0 | 22 | 2026-10-15 03:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [WeChat developer documents: wx.openChannelsActivity](https://developers.weixin.qq.com/miniprogram/dev/api/open-api/channels/wx.openChannelsActivity.html)
- [WeChat developer documents: opening Channels videos](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/channels-activity.html)
- wx_channel (open-source project): comment capture notes
- wx_channels_download (open-source project): search card fields

## Read next

- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [How do I export all of a WeChat Channels account's videos?](export-wechat-channels-account-videos.md)
- [Can WeChat Channels comments be exported?](export-wechat-channels-comments.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/answers/wechat-channels-finder-id/
