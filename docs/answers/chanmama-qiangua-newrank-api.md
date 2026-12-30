# Do Chanmama, Qiangua and Newrank have APIs? What if I want the raw data?

Each differs. Chanmama has an API key gateway, with data rights tied to your membership. Newrank lists custom APIs among its added services. On Qiangua's site we found no public API documents. All three mainly give worked-out rankings and analysis. To read the platforms' own content from code on a schedule, use a per-call data API, such as Xiaohongshu search at $0.02 a page. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What we found, one by one

Read on the date below, from what each one publishes.

| Who | API | Public price for it |
| --- | --- | --- |
| Chanmama (蝉妈妈) | Its `cmm-api` skill says to call `ai-api.chanmama.com` with an API key from the personal centre of 蝉妈妈 AI. An ordinary member is told to buy a membership for data rights. The modules are products, creators, shops, brands, live streams, videos and categories | Not found. Its membership page asked us to register first |
| Newrank (新榜) | Its home page lists custom APIs among its added services. `open.newrank.cn` sent us to a login by WeCom scan, so we could not read its documents | Not found |
| Qiangua (千瓜) | No API entry on its home page or menus, and no public documents found. The site points to a business adviser | Not found |

## What did one search for 瑞幸咖啡 (Luckin Coffee) on each platform return?

On Dec 26, 2026, we used DataXAPI to fetch one page per platform for the preceding week, newest first. After deduplicating by platform and post ID, **26 results cost $0.04**. Each example shows the post with the most likes and comments combined on its page.

The script combines platform, publication time, likes, comments and original URL. Neither search supplies sales revenue, orders or creator rates. One page cannot measure total brand mentions.

| Platform | Distinct | Charged | Example time (UTC) | Likes / comments |
| --- | --- | --- | --- | --- |
| Douyin | 6 videos | $0.02 | Dec 25, 08:22 | 532 / 53 |
| Xiaohongshu | 20 posts | $0.02 | Dec 26, 01:52 | 9 / 8 |

Preview the budget for free with Git and Python 3.9+: 

```bash
git clone --depth 1 https://github.com/data-x-api/douyin-api.git && python3 douyin-api/examples/brand_week.py "瑞幸咖啡"
```

Set `DATAXAPI_API_KEY` and append `--yes` to the Python command to run both searches for up to $0.04. Results vary by query and date.

## Which you want

For the content and numbers themselves, in your own code or AI, on your own schedule, DataXAPI reads notes, videos, comments and creators on one key. 20 Xiaohongshu accounts checked once a week come to 20 × 4 = 80 calls at $0.02, $1.60 a month. You work out the rankings yourself.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu user notes, $0.02 a call
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- Chanmama's cmm-api skill, as listed on skills.sh
- 蝉妈妈 AI
- Newrank's home page
- Newrank's open platform
- Qiangua's home page

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](will-data-api-get-my-account-banned.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/chanmama-qiangua-newrank-api/
