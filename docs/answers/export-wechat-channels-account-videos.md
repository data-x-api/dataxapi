# How do I export all of a WeChat Channels account's videos?

Find the account's ID, then page through wechat_channels.users.videos.list. At about 15 videos a page and $0.02 a page, 300 videos come to $0.40, plus $0.06 for finding the account by name: $0.46 in all. Each row has the description, time, likes, comments, forwards and saves. No WeChat account of yours is used. DataXAPI reads WeChat Channels with 10+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get the latest counts of a WeChat Channels video by its ID: likes, comments, shares, saves, with its description and account | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Getting the account's ID

The ID starts with `v2_` and ends with `@finder`. The ID starting with `sph` shown in the app does not work here. Two ways: `wechat_channels.users.search` with the exact name, at $0.06; or `wechat_channels.videos.get` with the share link of any of its videos, at $0.02, whose `author.id` is the account's ID.

## Exporting

`dataxapi call wechat_channels.users.videos.list id=ACCOUNT_ID --pages 20 --max-spend 0.4 --out videos.json`, or tell your AI: “Get all this Channels account's videos as a spreadsheet.” A page can hold up to 30, so it can come to less. A cursor is good for an hour. A failed call is not charged.

The list has no play counts. To refresh counts later without paging again, read one video's with `wechat_channels.videos.metrics`, at $0.015: 300 videos come to $4.50.

## All of an account's videos: one command

Without writing code, use our open-source [wechat-channels-videos-export](https://github.com/data-x-api/wechat-channels-videos-export): give the name, the account's ID or the share link of one video, and all of its public videos go into a CSV. `--transcripts 10` adds what is said in the first 10, `--media 5` saves 5 video files, `--new-only` takes only what is new each day, and a file of accounts makes one table.

It quotes first and starts once you type y: 

```bash
uvx wechat-channels-videos-export https://weixin.qq.com/sph/AUca9DksoW
```

A real run for the Shanghai Museum's account, December 26, 2026: its page says 539 posts, and all 498 that are listed publicly came back, from September 2022 to that day, for $0.78, in about two and a half minutes. Stopped at 60 videos and run again, it charged nothing twice. The $0.10 of free trial credit is enough to start: tried the same day, it got the newest 45, and the same command goes on from there if you top up within the hour.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels account search, $0.06 a call
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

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

## Read next

- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [Can WeChat Channels comments be exported?](export-wechat-channels-comments.md)
- [How do I export WeChat Channels data?](export-wechat-channels-data.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](wechat-channels-play-count.md)
- [Which WeChat Channels account is linked to an Official Account? Watching both together](wechat-official-account-linked-channels.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-wechat-channels-account-videos/
