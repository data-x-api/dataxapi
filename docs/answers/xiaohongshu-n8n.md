# How do I get Xiaohongshu data into n8n?

Two ways. For a fixed schedule, an HTTP Request node calls DataXAPI's note search, at $0.02 a page. To let an AI decide what to read, an MCP Client Tool node connects to https://api.dataxapi.com/mcp. 5 keywords searched once a day come to $3 a month, with no Xiaohongshu account and no cookie. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Fastest: import the template

Download [the workflow file](https://dataxapi.com/templates/n8n-xiaohongshu-search.json), and in n8n choose Import from File on a new workflow. Replace `query` in the HTTP Request node with your keyword, then create a Bearer Auth credential holding your key alone. It runs every day at 9 and gives one item per note.

## On a schedule: HTTP Request

1. Schedule Trigger: when to run.

2. HTTP Request: method GET, URL `https://api.dataxapi.com/v1/xiaohongshu/notes/search`. Turn on Send Query Parameters with `query` set to the keyword, and `sort` to `latest` or `popular` if you like. Under Authentication choose the generic credential type, then Bearer Auth, and enter your key alone as the token.

3. Split Out: Field to Split Out is `data.items`. Each item has `id`, `url`, `title`, `text`, `published_at` and `metrics` with likes, comments, shares and favorites.

4. For comments, another HTTP Request: `https://api.dataxapi.com/v1/xiaohongshu/notes/comments/list` with `url` set to `{{ $json.url }}`, at $0.02 a page. To go on to a next page, send `page.next_cursor` as `cursor`; each page is one call, so set a limit on the pages.

## Letting an AI choose: MCP Client Tool

Attach an MCP Client Tool node to an AI Agent node. Endpoint is `https://api.dataxapi.com/mcp`, Server Transport is HTTP Streamable, Authentication is Bearer Auth, and the token is your key alone. Then ask from a chat trigger: “Use DataXAPI to find this week's top Xiaohongshu notes on camping.” You also pay for the model.

## What it comes to

5 keywords once a day are 150 calls at $0.02, $3. The first page of comments on 10 notes a day adds 300 calls at $0.02, $6, so $9. A failed call is not charged. Give this key a daily limit in the console. These steps follow n8n's documents as read on the date below; its screens may differ in your version.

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

- [n8n: HTTP Request node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
- [n8n: HTTP Request credentials (Bearer auth)](https://docs.n8n.io/integrations/builtin/credentials/httprequest/)
- [n8n: Schedule Trigger node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/)
- [n8n: Split Out node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitout/)
- [n8n: MCP Client Tool node](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/)

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- [How to find the Xiaohongshu notes of the last week with the most comments or saves, videos or image notes alone](xiaohongshu-search-most-comments-favorites.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-n8n/
