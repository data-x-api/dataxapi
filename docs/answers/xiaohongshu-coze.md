# How do I connect Xiaohongshu data to Coze (扣子)?

In 3 steps on coze.cn's developer platform: make a plugin of the type MCP with the address https://api.dataxapi.com/mcp and your key in a header, test and publish it, then add it to an agent or a workflow. One keyword and the comments on 5 notes come to $0.12 at $0.02 a call, and the model is paid for apart. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Making the plugin

扣子 is now called TRAE 轻量版, and 扣子编程 is TRAE 编程轻量版. Sign in to TRAE 编程轻量版 and choose 回到旧版 at the top right of its home page, which leads to the low-code projects. Choose a workspace, then Library (资源库), +Resource (+资源), Plugin (插件). Give it a name and choose MCP as its type. Then fill these in.

| Field | Value |
| --- | --- |
| 插件 URL | `https://api.dataxapi.com/mcp` (it has to be an HTTPS address) |
| 授权方式 | Service, then Service token / API key |
| 位置 | Header |
| Parameter name | `Authorization` |
| Service token / API key | `Bearer`, a space, and your key |

## Using it

After saving, the plugin's tools are added by themselves. Run the `find` tool in the test run, which costs nothing, then publish: only a published plugin can be added to an agent or a workflow. Then ask in its chat: “Use DataXAPI to find popular Xiaohongshu notes on camping, and tell me what the comments complain about.”

The plugin has one key, used by everyone who uses the plugin. Keep it to yourself, do not list it in a store, and give the key a daily limit. This is for coze.cn.

## What it comes to

That question is one `xiaohongshu.notes.search` at $0.02 and the first page of comments on 5 notes at $0.02 each, $0.12. 100 such questions are $12. The agent decides how many calls to make, so its bill can differ; a failed call is not charged. These steps follow its documents as read on 2026-12-25; its screens may differ.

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

- [扣子: making a plugin from an MCP service](https://docs.coze.cn/guides_create_a_plugin_based_on_mcp)

## Read next

- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- [How to find the Xiaohongshu notes of the last week with the most comments or saves, videos or image notes alone](xiaohongshu-search-most-comments-favorites.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-coze/
