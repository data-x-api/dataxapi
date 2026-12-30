# How do I add WeChat Official Accounts and Xiaohongshu to TrendRadar?

Through its RSS sources. TrendRadar's default hot lists have no Official Accounts or Xiaohongshu, but rss.feeds in config.yaml takes any feed address. So read them with DataXAPI on a schedule, write a feed file and add its address. 20 accounts and 10 keywords checked once a day come to $0.60 a day. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three steps

1. Read. Official Accounts: `wechat_mp.accounts.articles.list` by original ID. Xiaohongshu: `xiaohongshu.notes.search` by keyword with `sort=latest`, whose results carry a link that opens. An account's notes from `xiaohongshu.users.notes.list` come without a link: `xiaohongshu.notes.get` has one, at $0.02 a note.

2. Write a feed. `title`, `url`, `published_at`, `text` and `id` go to RSS's `title`, `link`, `pubDate`, `description` and `guid`. Put the file at an address TrendRadar can fetch.

3. Add it to `rss.feeds`, with `id`, `name` and `url`. Its README says RSS goes through the same `frequency_words.txt` as the hot lists, so include your words there or an item may be filtered out. Its config also filters by age through `max_age_days`, which can be set for each feed. It then pushes as usual, to Feishu among others.

## What it comes to

20 accounts at $0.02 and 10 keywords at $0.02, once a day: 30 calls, $0.60 a day, $18 for 30 days. A failed call is not charged. Your schedule for this runs apart from TrendRadar's, so run it just before.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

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

- TrendRadar's README
- TrendRadar's default config

## Read next

- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [How do I export Xiaohongshu (RedNote) data?](export-xiaohongshu-data.md)
- [How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs](how-to-collect-xiaohongshu-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/trendradar-wechat-xiaohongshu/
