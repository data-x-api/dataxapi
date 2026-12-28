# Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more

Use DataXAPI's Keyword search and mentions: give a brand or keyword and it searches Weibo, Douyin, Xiaohongshu, Bilibili, Kuaishou, Zhihu, WeChat Channels and more at once, in one response shape, for an AI to judge positive or negative. Weibo, Douyin and Bilibili together are 3 calls, at most $0.024; each platform's search endpoint can also be called on its own. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I search several platforms for one word?

Two ways. Use the ready-made Skill, Keyword search and mentions: give it the keyword and the platforms, and it runs one search a platform and says the most the run can cost. Or call each platform's search yourself, such as `weibo.posts.search`, `douyin.videos.search` and `xiaohongshu.notes.search`. Both return the same post object, with the same field names for author, text, counts and time posted.

Hand your team a [Douyin and RedNote shortlist](../apis/douyin/videos/search.md) with deduplicated links for review.

| Platform | Search endpoint | A call |
| --- | --- | --- |
| Weibo | `weibo.posts.search` (newest first) | $0.002 |
| Douyin | `douyin.videos.search` | $0.02 |
| Xiaohongshu | `xiaohongshu.notes.search` | $0.02 |
| Bilibili | `bilibili.videos.search` | $0.002 |
| Zhihu | `zhihu.posts.search` | $0.002 |
| Kuaishou | `kuaishou.videos.search` | $0.02 |
| WeChat Search | `wechat.posts.search` (articles and Channels videos) | $0.02 |

## How do I tell positive from negative?

Hand the posts and comments to an AI: it judges better than a fixed word list and can say where the complaints gather. Connected to Claude or ChatGPT, say: “Find this week's posts about my brand on Weibo, Douyin and Xiaohongshu, take the 20 with the most engagement, judge each positive or negative, and quote the negative ones.”

## What does a daily check cost?

10 words a day, one page each on Weibo, Douyin and Bilibili, are 900 calls a month: Weibo and Bilibili 600 × $0.002 = $1.20, Douyin 300 × $0.02 = $6, $7.20 in all. A failed call is not charged, and there is no subscription.

## How do I watch WeChat Channels, Bilibili, Kuaishou and Weibo daily without code?

Use the open-source tool social-media-monitor: write keywords, accounts and single posts in one text list and run it once a day. It reports only what is new since the last check, what is growing fast and whose title changed, in Chinese or English, and posts it to a group chat. Xiaohongshu, Douyin and WeChat articles go in the same list.

Get it on GitHub: [social-media-monitor](https://github.com/data-x-api/social-media-monitor). Kuaishou's search is not in order of time and cannot tell what is new, so there you watch accounts, not keywords. A hot word on Weibo gets many posts a day: on the evening of December 24, 2026, 3 pages of results for the tea brand 霸王茶姬 went back less than half an hour. Brand plus product name costs less and is closer to what you want. When the last check is not reached, the report says how far back it read and about how many pages it would take.

| Platform | Keyword, a page | Account, a page | Numbers of a single post |
| --- | --- | --- | --- |
| WeChat Channels | $0.02 | $0.02 | Likes, comments, shares, saves, $0.02 |
| Bilibili | $0.002 | $0.002 | Views, likes, comments, saves, shares, $0.002 |
| Kuaishou | Not watched | $0.02 | Views, likes, comments, saves, shares, $0.002 |
| Weibo | $0.002 | $0.002 | Likes, comments, reposts, and views of a video, $0.002 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Weibo realtime search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `weibo.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [China social media data API: one key for Xiaohongshu, Douyin, WeChat](one-key-china-social-data-api.md)
- [How many tokens does a social media API response take in an AI? Every endpoint measured](social-media-api-token-benchmark.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/social-listening-api-china/
