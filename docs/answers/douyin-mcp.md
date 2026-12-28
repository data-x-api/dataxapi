# Douyin MCP server for Claude and Cursor

DataXAPI's MCP server has 50+ Douyin endpoints: video search, video details, comments and replies, accounts' videos, hot lists, Ocean Engine indexes and Xingtu creators. In Claude, Cursor or ChatGPT you ask in a sentence, with no Douyin account of yours; a page of video search is $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can I ask about Douyin?

A link or a keyword will do; the AI passes share text and short links to the endpoint as they are.

| You say | What it calls | Price |
| --- | --- | --- |
| Search the last week's videos on 低卡零食 and take the 10 most liked | `douyin.videos.search` | $0.02 a page |
| Sort this video's comments by likes and sum up the questions | `douyin.videos.comments.list` | $0.002 a page |
| Likes and dates of this creator's last 30 videos | `douyin.users.videos.list` | $0.002 a page |
| The Douyin index of 露营 over 90 days | `douyin.index.keywords.history` | $0.006 |
| Food creators on Xingtu, with their rates | `douyin.xingtu.creators.search`, `douyin.xingtu.creators.rates.get` | $0.04 a creator |

## Good to know

It reads public data only and cannot post, like or comment. Finding endpoints and reading prices is free; data is charged per call, and a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I export Douyin data?](export-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I add a Xiaohongshu or Douyin Skill to my AI?](xiaohongshu-douyin-skill.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-mcp/
