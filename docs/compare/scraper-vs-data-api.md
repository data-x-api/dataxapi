# Your own scraper or a data API? Cost, upkeep and account risk

It depends on how much and who will keep it running: for a little now and then, with someone to maintain it, write a scraper; on a schedule, in quantity, across platforms, or for an AI, use a data API. A scraper means keeping accounts, handling signatures and risk controls and repairing it after each change on the platform; a data API takes one key and is paid by the call. With DataXAPI a page of Xiaohongshu note search is $0.02, with no account of yours. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do they differ?

Side by side on what each gets, the account it needs, cost, upkeep and risk.

| Aspect | Your own scraper | A data API (DataXAPI) |
| --- | --- | --- |
| What you get | What the site and app show, as far as you can keep it working | The fields each endpoint's page lists, each with a recorded real response |
| Account and sign-in | Mostly platform accounts and cookies, and proxies for much | A key; no platform account |
| Cost | A developer's time to build and keep it, and accounts and proxies | Per call, each endpoint's price on its page; a failed call is not charged |
| Upkeep | Repairs whenever a platform changes its signatures or endpoints, and a parser for each platform | None on your side; one shape for every platform, so another needs no new parser |
| Risk | Going fast gets limited, at worst banned | No account of yours, so none is at risk |

## What does each platform put in a scraper's way?

The table is from open-source projects' code and issue reports, not from the platforms; how to get past them is not covered here.

| Platform | What you handle | What stops you | DataXAPI's endpoint |
| --- | --- | --- | --- |
| Xiaohongshu | The signing headers `X-S`, `X-T`, `x-S-Common`, an account's cookie | HTTP 461, code 300011 (abnormal account detected) | `xiaohongshu.notes.search`, $0.02 a page |
| Douyin | The `a_bogus` signature, cookies and parameters such as `msToken` and `ttwid` | No data without the right signature and parameters | `douyin.videos.search`, $0.02 a page |
| Bilibili | The wbi signature, the session and the IP | -352, and HTTP 412 somewhat faster | `bilibili.users.videos.list`, $0.002 a page |
| Weibo | The mobile site's endpoints at `m.weibo.cn`, cookies | `432 Client Error`, usually a limit for a while | `weibo.users.posts.list`, $0.002 a page |
| Official Accounts | Exporting through your own account's back end | The open-source wechat-article-exporter stopped on 2026-07-30, saying the WeChat interface it relied on was closed | `wechat_mp.accounts.articles.list`, $0.02 a page |

## Which one?

A little, once, with someone on the team to keep it running, and something no endpoint has: write your own. On a schedule, in quantity, across platforms, or into a spreadsheet, BI or an AI, without putting your own accounts at risk: a data API; check its fields on the free trial before you decide.

## What a schedule comes to

10 words searched 5 pages deep on Xiaohongshu every day are 1,500 calls a month, $30.00. 100 Bilibili uploaders checked weekly come to about 400 calls a month, $0.80. 10 words searched 5 pages deep on Weibo every day, $3.00 a month.

## What does a real call look like?

The request of `xiaohongshu.notes.search` is under “Run it”, and a response recorded for real under “What comes back”. Each note's ID is in `id`, the author in `author`, and likes, comments, shares and saves in `metrics`; for the next page pass `page.next_cursor` back as `cursor`. A scraper's search, paging and parsing are one call here. The code reads the key from the environment variable `DATAXAPI_API_KEY`; with your own key it runs as it is.

## Will a data API get my account banned?

It does not use your account: a call carries only DataXAPI's key, with no platform account, cookie or proxy of yours.

## Can scraper code be switched to the API?

Mostly one to one: search, details, comments and an account's posts are an endpoint each; for the next page pass `page.next_cursor` back as `cursor`; the author is always in `author` and counts in `metrics`, so another platform needs no new parser.

## Is the data current?

Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`, the time the data was read.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own platform account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Bilibili user videos, $0.002 a call
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" \
  --data-urlencode "query=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- MediaCrawler: Xiaohongshu client
- MediaCrawler issue 757: 461 and 300011
- f2 (open-source project): Douyin utilities
- yutto issue 876: -352 and 412
- weibo-crawler issue 565: what 432 is
- wechat-article-exporter's README

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](../answers/dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](../answers/deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](../answers/doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](../answers/is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](../answers/will-data-api-get-my-account-banned.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/scraper-vs-data-api/
