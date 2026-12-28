# Douyin, WeChat and Xiaohongshu data in Claude Code and Codex

Connect DataXAPI's MCP server: paste one sentence with your key into Claude Code or Codex and it sets itself up; then ask in plain words, with 500+ endpoints on one key. A page of Douyin video search is $0.02, a page of an Official Account's articles $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Set it up

Paste this into Claude Code or Codex: “Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.”

Or run `npx dataxapi setup` in a terminal: it writes the entry and installs the base skill. It does not write your key: put that in the environment variable `DATAXAPI_API_KEY`.

| Client | Where the entry goes |
| --- | --- |
| Claude Code | `~/.claude.json` |
| Codex | `~/.codex/config.toml` |

## What to ask

Say what you want; it finds the endpoint and its price, then calls it.

| You say | What it calls |
| --- | --- |
| Search Douyin for 露营 videos from the last week and write the 20 most liked to a CSV | `douyin.videos.search` |
| The titles and reads of this Official Account's last 30 articles, as a table | `wechat_mp.accounts.articles.list`, `wechat_mp.articles.metrics` |
| What the comments under the top 5 Xiaohongshu sunscreen reviews complain about | `xiaohongshu.notes.search`, `xiaohongshu.notes.comments.list` |
| Write a script that saves these 10 Douyin accounts' new videos to a database every day | `douyin.users.videos.list` |

## Why does it not fill the context?

A coding agent's context is what it can least spare. what an AI reads through DataXAPI takes 95% fewer tokens than the platform's raw JSON: a page of 7 Douyin results is 1,622 tokens, against 187k raw. Every platform uses the same field names, so the parsing code it writes works on the next platform too.

## How do I keep spending in hand?

Finding an endpoint and reading its parameters and price are free; only `call` is charged, and a failed call is not. Give the agent its own key with a limit; in a script, `X-Max-Price` caps what one call may cost, and the same `Idempotency-Key` within 24 hours is never charged twice.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- [Which social media data MCP can an AI agent use? One that WorkBuddy, Doubao, QwenWork, Coze and Dify all take](social-media-data-mcp-for-ai-agents.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/claude-code-codex-china-social-data/
