# Which social media data MCP can an AI agent use? One that WorkBuddy, Doubao, QwenWork, Coze and Dify all take

1 remote address connects it: DataXAPI's MCP server is https://api.dataxapi.com/mcp with your key in a header, with nothing to deploy and no platform account to sign in to; connected, an AI reads public data from Douyin, Xiaohongshu, WeChat Official Accounts and Channels, Weibo, Bilibili, Zhihu and platforms abroad, paid per call, a Xiaohongshu search at $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where do the clients used in China take it?

Every client takes the same address and header; only where differs. Below is where each one's documents put it; each has a page of steps under “Connect your AI”.

| Client | Where |
| --- | --- |
| WorkBuddy | Plugins → MCP servers → Configure MCP, or edit `~/.workbuddy/mcp.json` |
| Doubao desktop app | 插件·技能·伙伴 on the left (技能·连接器·伙伴 in some versions) → + at the top right → new custom plugin |
| QwenWork | 扩展 → 连接器 on the left → + 添加 → 手动填写配置 |
| Coze (coze.cn, now TRAE 轻量版) | TRAE 编程轻量版, 回到旧版 → Library → +Resource → Plugin of the type MCP, published, then added to an agent or workflow |
| Dify | Tools → MCP → add an MCP server (HTTP), the key in a custom header |
| Cherry Studio | Settings → MCP Servers → Add Server |
| Trae | Settings → MCP → Add → Create Manually, with the JSON |
| DeepSeek Harness | an MCP client entry in its profile (developer preview) |
| Claude Code, Cursor, Codex | one command, `dataxapi setup --client <name>`, or their MCP config files |

## What can the AI do once connected?

The AI finds the endpoint for a need with `find`, then fetches with `call`. Content, comments and accounts come back in one shape on every platform, so comparing platforms needs no field learned twice; what the platform's raw JSON carries beyond the data is left out, so an answer takes few tokens.

## What if the agent only supports HTTP requests?

Use the [three-platform REST example](../integrations/workbuddy.md) for the first page without installing MCP. Have the agent write the script and read the key locally at runtime. If MCP repeatedly asks for sign-in, compare [four options](../compare/social-media-data-mcp-servers.md) to distinguish platform login from API authorization.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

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

For example:

> use DataXAPI to find the most-liked Xiaohongshu notes on camping, then see what the comments on the top 5 complain about

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- WorkBuddy: MCP guide
- [WorkBuddy configuration locations (Chinese, checked 2026-12-31)](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide)
- DeepSeek Harness: the MCP client

## Read next

- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](is-dataxapi-reliable.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/answers/social-media-data-mcp-for-ai-agents/
