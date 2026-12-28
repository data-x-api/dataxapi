# How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs

4 ways: your own account's numbers are in the Channels assistant; other people's videos you watch in WeChat or find in WeChat Search; collecting them yourself means imitating the WeChat client, a high bar; in quantity or on a schedule, use a data API. With DataXAPI a page of about 15 of an account's videos is $0.02, and a video's likes, comments, shares and saves $0.015, with no WeChat account of yours. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get the latest counts of a WeChat Channels video by its ID: likes, comments, shares, saves, with its description and account | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 a call |
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |
| Get a page of the replies under a comment on a WeChat Channels video, by the comment's and the video's IDs: text, replier, likes | [`wechat_channels.comments.replies.list`](../apis/wechat_channels/comments/replies/list.md) | $0.015 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Channels shows viewers no play count, so no way gets the plays of someone else's video; an author sees their own in the Channels assistant.

| Way | What you get | What it takes | For |
| --- | --- | --- | --- |
| The Channels assistant | Your own videos' plays, interactions and followers | Your own WeChat, by QR code | Reviewing your own account |
| Watching in WeChat, WeChat Search | What the app shows: caption, likes, comments | One at a time, by hand | A few dozen |
| Collecting it yourself | Whatever you can keep working | Imitating the WeChat client; accounts get limited | A dedicated developer |
| A data API (DataXAPI) | Accounts and their videos, a video's detail and file, comments, WeChat Search's videos | A key, paid per call | Much data, on a schedule, or for an AI |

## Which way?

To review your own account: the Channels assistant, plays included. To look at a few dozen of other people's videos now and then: watch them in WeChat, find them in WeChat Search. For other people's videos, comments and accounts in bulk or on a schedule, or fed to a spreadsheet, BI or an AI: a data API, with no WeChat account to keep and no client imitation to maintain.

## Does WeChat Channels have an official API?

Yes, but only for a Channels account that authorises you, and only for live streams and selling. WeChat's Channels assistant API has 6 groups: live records and bookings, showcase products, lead forms, lead forms' live data, the live dashboard (e-commerce live rooms only) and the creator compass (e-commerce overview, products, buyers). You turn the open capabilities on in the Channels assistant and set an AppSecret and an IP allowlist, or authorise a third-party platform to call for you.

Its list has no short videos, no likes, comments or plays, and no search, and it cannot read other accounts. For other people's videos, comments and accounts, use the data API below. Sources: WeChat's developer documents, [the Channels assistant API list](https://developers.weixin.qq.com/doc/channels/api/channels) and [the Channels assistant's open capabilities](https://developers.weixin.qq.com/doc/oplatform/developers/product/channel/channel_management.html), checked 2026-12-02.

## Cost, upkeep and risk

Prices are DataXAPI's current ones; a failed call is not charged.

| Way | Cost | Upkeep | Risk |
| --- | --- | --- | --- |
| The Channels assistant | Free | None | Your own account only |
| Watching in WeChat, WeChat Search | Free, but it is hand work | None | Too slow once there is much |
| Collecting it yourself | A developer's time, and WeChat accounts | Changes after each WeChat client update | Accounts get limited |
| A data API (DataXAPI) | Per call: $0.02 a page of videos, $0.015 a video's counts | None | No WeChat account of yours, so none is at risk |

## What does an API get, at what price?

An account's 300 videos: 20 pages × $0.02, $0.40. A failed call is not charged. An account's ID begins `v2_` and ends `@finder`; finding one by name needs the exact name.

| You want | Endpoint | Price |
| --- | --- | --- |
| An account by name | `wechat_channels.users.search` | $0.06 a call |
| All of an account's videos | `wechat_channels.users.videos.list` | $0.02 for about 15 |
| A video's detail and file | `wechat_channels.videos.get` | $0.02 a video |
| A video's latest likes, comments, shares, saves | `wechat_channels.videos.metrics` | $0.015 a video |
| A video's comments, with IP location | `wechat_channels.videos.comments.list` | $0.02 for about 24 |
| Videos for a keyword (WeChat Search) | `wechat_channels.videos.search` | $0.02 for about 10 |

## What does a real call look like?

The request that takes an account's videos with `wechat_channels.users.videos.list` is under “Run it”, and a response recorded for real under “What comes back”. Each video's ID is in `id`, and likes, comments, shares and saves in `metrics`; for the next page pass `page.next_cursor` back as `cursor`. The code reads the key from the environment variable `DATAXAPI_API_KEY`.

## Will a scheduled job keep running?

When Channels changes its pages or its requests, a script of your own needs fixing. With a data API that is ours to follow: your request and the fields you read stay the same, stable fields only grow, and a change you must act on is in the changelog first. When a call fails it is retried within the same call, and switched to a backup route where the endpoint has one; if it still gets nothing, you get an error that says why, nothing is charged, and it tells you how long to wait.

Whether each Channels endpoint is live right now is public on the [status page](https://dataxapi.com/status/?ref=gh-answers).

## Can I get the plays of someone else's video?

No. Channels shows viewers no play count, so no way gets it; an author sees their own in the Channels assistant. For anyone's video you can have likes, comments, shares and saves, with `wechat_channels.videos.metrics` at $0.015 a video.

## Can a video's comments be exported in bulk?

Yes. `wechat_channels.videos.comments.list` takes a video's comments, about 24 a page with IP location, at $0.02 a page; replies under a comment come from `wechat_channels.comments.replies.list`. A page of comments under each of 30 videos comes to $0.60.

## Where does an account's ID come from?

An account's ID begins `v2_` and ends `@finder`. With only a name, find it with `wechat_channels.users.search`, by the exact name; the `id` it returns is what the other endpoints take.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own WeChat, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels video stats, $0.015 a call
npx dataxapi call wechat_channels.videos.metrics 'id=14940144898316503592'

# WeChat Channels account search, $0.06 a call
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# WeChat Channels account videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/wechat_channels/users/videos/list" \
  --data-urlencode "id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

For example:

> find the Channels account ‘…’ and take its latest 50 videos as a table: caption, time, likes, comments, shares, saves

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-15.

- [WeChat Channels assistant](https://channels.weixin.qq.com/)

## Read next

- [Can WeChat Channels comments be exported?](export-wechat-channels-comments.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [How do I export all of a WeChat Channels account's videos?](export-wechat-channels-account-videos.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- [How do I export WeChat Channels data?](export-wechat-channels-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/how-to-collect-wechat-channels-data/
