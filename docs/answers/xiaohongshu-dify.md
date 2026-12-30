# How do I connect Xiaohongshu data to Dify? (MCP)

Add https://api.dataxapi.com/mcp under Tools, MCP in Dify with your key in a header, and an Agent can read Xiaohongshu; for a fixed flow, call the endpoint from a workflow's HTTP Request node. A page of search is $0.02. One keyword and the comments on 5 notes come to $0.12, and the model is paid for apart. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## With an Agent: MCP

Go to Integrations, Tools, MCP and add an MCP server (HTTP). URL is `https://api.dataxapi.com/mcp`, Name is `DataXAPI`, Server Identifier is `dataxapi`. Under Advanced Options, Custom Headers, set `Authorization` to `Bearer` and your key.

Make an Agent app, or an Agent node in a workflow, and pick the DataXAPI tools. Then ask: “Use DataXAPI to find popular Xiaohongshu notes on camping, and tell me what the comments complain about.”

Headers came in Dify 1.9.0; a self-hosted Dify older than that signs in with OAuth instead. The key in a header is shared by the whole workspace, so give it a daily limit.

## In a fixed workflow: HTTP Request node

Use a GET to `https://api.dataxapi.com/v1/xiaohongshu/notes/search` with the parameter `query`, and API Key, Bearer as its authorization, with your key. The notes are in `data.items`. You pick the endpoint and the model does not choose, which keeps the cost the same each run.

## What it comes to

One search at $0.02 and the first page of comments on 5 notes at $0.02 each come to $0.12. 100 such questions are $12. An Agent decides how many calls to make, so its bill can differ; a failed call is not charged. These steps follow Dify's documents as read on the date below; its screens may differ in your version.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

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

- [Dify: tools and MCP](https://docs.dify.ai/en/cloud/use-dify/workspace/tools)
- [Dify: HTTP Request node](https://docs.dify.ai/en/use-dify/nodes/http-request)

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- [How to find the Xiaohongshu notes of the last week with the most comments or saves, videos or image notes alone](xiaohongshu-search-most-comments-favorites.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-dify/
