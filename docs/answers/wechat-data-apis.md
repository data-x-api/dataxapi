# What WeChat data APIs are there? Official Accounts, Channels and WeChat Search

DataXAPI has 29 WeChat endpoints on one key: 8 for Official Accounts, 15 for Channels and 6 for WeChat Search. WeChat's own interface only manages an account you run, and most social data APIs have no WeChat at all, or only a few endpoints. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 a call |
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |
| Find WeChat Official Accounts by name or keyword, closest first: original ID, WeChat ID, name, avatar, owner | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 an item, at least $0.06 a call |
| Get who a WeChat Official Account is registered to, by its original ID: the owner's name, type, registration number, country | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.10 a call |
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |

Errors and timeouts are not charged. Twelve of them are listed here. Each ID opens its parameters and fields.

## Official Accounts: from finding an account to its comments

Each step takes what the step before it gives, so one link or one account name is enough to begin.

| You want | Endpoint |
| --- | --- |
| An account's original ID, from its name | `wechat_mp.accounts.search`, `wechat.accounts.search` |
| Who it is and who is behind it | `wechat_mp.accounts.get`, `wechat_mp.accounts.owner.get` |
| Its past articles | `wechat_mp.accounts.articles.list` |
| An article's full text | `wechat_mp.articles.get` |
| Reads, likes, shares | `wechat_mp.articles.metrics` |
| Featured comments and their replies | `wechat_mp.articles.comments.list`, `wechat_mp.comments.replies.list` |

## Channels: accounts, videos, comments, collections, replays

Find an account by name or videos by keyword; then an account's videos, a video's details, numbers and comments, an account's collections and live replays, and a share link that opens in WeChat. Three of the 15 are backup versions: the same parameters and result, priced on their own.

## WeChat Search: articles, videos, index, suggestions, mini programs

Search articles and videos across WeChat by keyword, find accounts, read a keyword’s [WeChat Index](../apis/wechat/index/keywords/history.md) for the last 30 days ([lookup in Chinese](https://dataxapi.com/zh/tools/wechat-index/)), get the suggestions under a keyword, and find mini programs. One of the 6 is a backup version.

## What it takes

A key. No WeChat account, login or cookie of yours is used, there is no app to register, and what is read is what anyone can see in public. Paste one sentence to your AI, or call it from your own code.

## Since then: a Channels video's file

`wechat_channels.videos.media.get` gives a Channels video's file address, its cover, and the key and the method that decrypt it (only the file's first 131072 bytes are encrypted). It is not among the endpoints counted above.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.accounts.articles.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Article link (masked) | Author | Posted (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [WeChat's documentation for Official Accounts](https://developers.weixin.qq.com/doc/subscription/guide/)

## Read next

- [WeChat MCP server: Official Accounts and Channels in Claude and Cursor](wechat-mcp.md)
- [Which APIs get WeChat Official Account data: past articles, full text, reads, comments?](wechat-official-account-data-apis.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](how-to-collect-wechat-channels-data.md)
- [How do I get WeChat Channels data?](how-to-get-wechat-channels-data.md)
- [Every figure on a WeChat Official Account article and profile: can an API get it? Field by field](wechat-official-account-page-fields.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-data-apis/
