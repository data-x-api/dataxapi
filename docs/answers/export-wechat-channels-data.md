# How do I export WeChat Channels data?

300 videos of a peer's account come to about $0.46: find its ID with wechat_channels.users.search, page through wechat_channels.users.videos.list, and write the result to a table. For your own account, start with the data centre of WeChat's Channels assistant, whose page says it gets and downloads your videos' detailed data. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get the latest counts of a WeChat Channels video by its ID: likes, comments, shares, saves, with its description and account | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 a call |
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Get every public collection of a WeChat Channels account by the account's ID: name, description, cover, number of videos | [`wechat_channels.users.collections.list`](../apis/wechat_channels/users/collections/list.md) | $0.02 a call |
| Get the replays of a WeChat Channels account's live streams by the account's ID, newest first, the first page only (up to 59 seen on one) | [`wechat_channels.users.live_replays.list`](../apis/wechat_channels/users/live_replays/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Your own account, or someone else's

They answer different questions. The assistant is what you log in to as that account; DataXAPI reads what any account shows publicly, with a key.

| Compare | Channels assistant | DataXAPI |
| --- | --- | --- |
| Whose data | The account you log in to | Any account you have the ID or the exact name of |
| What you get | Its page: video, live and follower data, and downloading videos' detailed data | Description, time, likes, comments, forwards, saves of each video |
| Keep in mind | Only the account you are logged in to | Any account, with one key |

## Exporting an account

1. Get the ID, which starts with `v2_` and ends with `@finder`. `wechat_channels.users.search` takes the exact name, at $0.06. The ID starting with `sph` shown in the app does not work here.

2. Export. `dataxapi call wechat_channels.users.videos.list id=ACCOUNT_ID --pages 20 --max-spend 0.4 --out videos.json`: about 15 videos a page, newest first, at $0.02 a page. Or tell your AI: “Get this Channels account's videos as a spreadsheet, one video a row.” 20 pages and the search come to $0.46.

3. For peers, repeat by account: the latest page of 10 accounts is 10 × $0.02, $0.20.

## One account, really exported

On 2026-12-06 we read one tech media account, its ID in hand, in five calls. They took 19.3 seconds in all and came to $0.095:

| What | Endpoint | What came back |
| --- | --- | --- |
| Profile | `wechat_channels.users.get` | Name, bio, and the number of videos: 4,619 |
| Videos | `wechat_channels.users.videos.list` | 15 on the first page, each with likes, comments, forwards and saves |
| One video's counts | `wechat_channels.videos.metrics` | 109 likes, 22 comments, 932 forwards, 422 saves: the same four figures as in the list |
| Collections | `wechat_channels.users.collections.list` | 5 collections, 131 videos |
| Live replays | `wechat_channels.users.live_replays.list` | 59, from 2025-07-08 to 2026-11-17 |

## Two things to check before exporting

Is it the right account? Names can be shared: one search of ours for a well-known media name first gave an unverified account with 2 videos. Check `verified` in the search result, then `metrics.posts` in the profile, before you page.

Do not stop at the first old date. Older videos can sit at the top of the first page, so to export “the last three months”, go by the dates of a whole page, not of one video.

## Seeing how the numbers move

The numbers are as they stand when read, so read again later and compare. For a whole account, paging through the list again gives every video's counts: $0.40 for 20 pages. For a few videos, `wechat_channels.videos.metrics` takes the list's `id`, at $0.015: 10 videos are $0.15.

A count WeChat shows as “10万+” comes as 100002 and is marked a lower bound in `approximate`. DataXAPI reads public data only.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account search, $0.06 a call
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels video stats, $0.015 a call
npx dataxapi call wechat_channels.videos.metrics 'id=14940144898316503592'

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

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [WeChat Channels assistant (视频号助手)](https://channels.weixin.qq.com/)

## Read next

- [How do I export all of a WeChat Channels account's videos?](export-wechat-channels-account-videos.md)
- [Which WeChat Channels account is linked to an Official Account? Watching both together](wechat-official-account-linked-channels.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-wechat-channels-data/
