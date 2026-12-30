# I don't write code: how do I get my AI to fetch Official Account, Xiaohongshu and Douyin data?

It depends on 1 thing: whether your AI can add a tool. If it can (Claude Code, Cursor, Codex and the like), paste one sentence and it connects itself. If it only chats, have it write a short script you run. A call starts at $0.002, and a failed call is not charged. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## If your AI can add tools

Sign up, copy your key, and paste this: “Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.” Replace dx_… with your own key.

## If your AI only chats

It cannot call the data itself, but it can write the script. Paste this, with no key in it: “I want to use DataXAPI to export ____ into a table. Its instructions are at https://dataxapi.com/agents.md. You cannot call it directly, so write a short Python script for my computer. Read the key from the environment variable DATAXAPI_API_KEY, save the result as CSV, and tell me how to run it and the most it can cost.”

Do not paste your key into a chat. The script reads it from your computer.

## Things to ask for

Adding “tell me how many calls and what it costs before you start” keeps the spending in your hands.

| What you want | Say this | Each call |
| --- | --- | --- |
| An account's past articles | “Export the title, link and date of this Official Account's latest 100 articles into a table: ____” | $0.02 |
| What competitors posted | “List what these 5 Official Accounts published this week, with reads: ____” | $0.02 |
| What users complain about | “Read the comments on these Xiaohongshu notes and sort the complaints by how often they come up: ____” | $0.02 |
| Whether a word is rising | “Show how this word's Douyin index moved over the last 30 days: ____” | $0.006 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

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

## Read next

- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- [Which social media data MCP can an AI agent use? One that WorkBuddy, Doubao, QwenWork, Coze and Dify all take](social-media-data-mcp-for-ai-agents.md)
- [Douyin, WeChat and Xiaohongshu data in Claude Code and Codex](claude-code-codex-china-social-data.md)
- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](skill-feishu-cli-write-base.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/get-social-data-with-ai-no-code/
