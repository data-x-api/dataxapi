# China social media data API: one key for Xiaohongshu, Douyin, WeChat

Four things decide an aggregated API: whether it covers the platforms, whether its responses share one shape, how it charges, and whether an AI can use it. DataXAPI puts Xiaohongshu, Douyin, WeChat Official Accounts, Channels and Search, Bilibili, Kuaishou, Weibo, Zhihu and global platforms on one key, 500+ endpoints in one response shape, paid per call, usable from Claude, Cursor and ChatGPT. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why one key?

Joining each platform apart means separate sign-ups, top-ups, field names and errors, and a new parser for every platform. With one key and one shape, a new platform is one word in the path: the author is always in `author`, counts in `metrics`, and the next page always comes from `page.next_cursor`.

## What to check

Where DataXAPI stands on each, to set against any other service.

| Check | Why it matters | DataXAPI |
| --- | --- | --- |
| Chinese platforms covered | Official Accounts, Channels, WeChat Search, PGY and Xingtu are the hardest to find | All of them: 10+ Official Account, 10+ Channels, 40+ Xiaohongshu and 50+ Douyin endpoints |
| Response shape | One shape means fewer mistakes for code and AI | One envelope and one set of objects everywhere |
| Charging | Whether failures cost money, and whether there is a subscription | Per call, no subscription, a failed call is not charged; $0.10 in trial credit at the listed prices |
| AI access | So the AI finds and calls endpoints itself | A remote MCP server for Claude, Cursor and ChatGPT; Skills and a command line too |
| Platform accounts | Your own accounts get restricted | None; public data only |

## One job on three platforms

Look up 防晒霜 (sunscreen): a page of Xiaohongshu search $0.02, Douyin $0.02 and WeChat Search $0.02, 3 calls, $0.06, each returning the same kind of post object, ready to go into one table.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# WeChat Search articles and videos, $0.02 a call
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](social-listening-api-china.md)
- [How many tokens does a social media API response take in an AI? Every endpoint measured](social-media-api-token-benchmark.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/one-key-china-social-data-api/
