# How do I let my AI read Zhihu, Bilibili and Weibo?

1 sentence with your key connects all three: paste it into Claude Code, Cursor or Codex, the agent sets up DataXAPI's MCP server, and then it searches Zhihu, Bilibili and Weibo when you ask, at $0.002 a call, with no account or cookie of yours. DataXAPI reads Zhihu with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Connect by MCP

Paste this into the agent: “Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.”

Or from a terminal: `npx dataxapi setup` writes the entry for these clients and installs the base skill. It does not write your key: put that in the environment variable `DATAXAPI_API_KEY`.

## Or add a Skill

Each platform has a Skill that lists its endpoints, its prices and how to call them: “Install the DataXAPI skill dataxapi-zhihu from https://dataxapi.com/skills/dataxapi-zhihu.zip.” For the others, use `dataxapi-bilibili` and `dataxapi-weibo` in both places. The Skill itself is free, you pay per call, and it needs the connection above and a key.

## What to ask, and what it comes to

Finding an endpoint and reading its parameters are free; only `call` is charged, and the agent can see the price first. Give it its own key with a limit.

| Ask | Calls | Comes to |
| --- | --- | --- |
| “Search Zhihu for 咖啡机推荐, read the answers to 3 of the questions, and tell me where they agree.” | 4 × $0.002 | $0.008 |
| “Find Bilibili's most played videos on 机械键盘, and tell me what the comments under the first 5 complain about.” | 6 × $0.002 | $0.012 |
| “Search Weibo for this brand, 3 pages, read 5 long posts in full, and group what people say.” | 8 × $0.002 | $0.016 |

## Zhihu's own MCP

Zhihu's data platform has its own MCP. Its document, read on 2026-11-04, says that in Codex, WorkBuddy, Claude Code, Cursor and others it searches Zhihu and the wider web, reads the hot list and uses Zhihu's own answer agent, with an Access Secret from your account there. DataXAPI gives whole answers, comments and authors, and Bilibili and Weibo on the same key.

## What it can and cannot read

Zhihu: `zhihu.posts.search` for answers and articles, `zhihu.questions.answers.list` for the first 20 answers to a question, `zhihu.answers.comments.list` for comments. Answers run long, and `view=compact` cuts each text to 500 characters, which helps when the AI is only sifting.

Bilibili: `bilibili.videos.search` gives title, uploader, plays, likes, saves and comment counts, and `bilibili.videos.comments.list` the comments. `view=full` adds the danmaku count, in `ext.danmaku`.

Weibo: `weibo.posts.search` gives posts newest first, with long ones cut short; `weibo.posts.get` has the whole text. On all three it reads public data only and cannot post, like or comment.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu content search, $0.002 a call
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# Zhihu answer comments, $0.002 a call
npx dataxapi call zhihu.answers.comments.list 'id=2509154330'

# Zhihu content search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `zhihu.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Zhihu data platform: home page](https://developer.zhihu.com/)
- [Zhihu data platform: Zhihu MCP](https://developer.zhihu.com/docs?key=unified_mcp)

## Read next

- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](social-listening-api-china.md)
- [Zhihu API: questions, answers and comments](zhihu-data-apis.md)
- [China social media data API: one key for Xiaohongshu, Douyin, WeChat](one-key-china-social-data-api.md)
- [My Zhihu scraper stopped working: what now?](zhihu-scraper-not-working.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/ai-read-zhihu-bilibili-weibo/
