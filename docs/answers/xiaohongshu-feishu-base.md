# How do I sync Xiaohongshu note data to a Feishu Base?

With 1 “Send HTTP request” step in a Base automation you can call DataXAPI: when a row with a note link is added, read its title, likes, comments and favorites and write them back to that row, at $0.02 a note. Feishu says this step is meant for developers, and a search result cannot be split into rows there. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three steps

1. Make a table with a note link field, plus fields for the title, likes, comments and favorites. The link can be pasted as it is, with its `xsec_token` or as a share link.

2. Add an automation that runs on a new row. Add “Send HTTP request”: method GET, URL `https://api.dataxapi.com/v1/xiaohongshu/notes/get`, query parameter `url` set to the link field, header `Authorization` set to `Bearer` and your key. Set the response to be read as JSON.

3. Add a step that changes the record, and write `data.item.title`, `data.item.metrics.likes`, `data.item.metrics.comments` and `data.item.metrics.favorites` to their fields. Note details carry no read count: that is in `xiaohongshu.pgy.creators.notes.list`.

## Limits on Feishu's side

As its help centre says on the date below.

| Limit | What it means here |
| --- | --- |
| The URL cannot carry query parameters | Enter `url` or `query` as a query parameter, not in the address |
| An array can only be referred to as a whole | A search's notes cannot be split into rows here. Read them in n8n or a script and write them through Feishu's open platform |
| A scheduled automation cannot refer to earlier steps' data | To refresh numbers after a campaign, trigger on a record, or run a script on a schedule |
| 60 seconds for an answer | After that the result does not come back to the Base; look the call up in the console |
| Monthly runs, counted across the company | They differ by plan, so count your rows first |

## What it comes to

100 notes read once are 100 calls at $0.02, $2. A failed call is not charged, and the key is in the automation, so give it a daily limit. These steps follow Feishu's documents as read on the date below; names on its screens may differ.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.get` returned, recorded on 2026-10-10. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 这画风，很 J-Hope… |
| Author | N… |
| Likes | 927 |
| Comments | 122 |
| Shares | 256 |
| Favorites | 59 |
| Posted (UTC) | 2026-10-09 01:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Feishu help: sending an HTTP request from a Base automation](https://www.feishu.cn/hc/zh-CN/articles/410063847664)
- [Feishu help: referring to earlier steps in an automation](https://www.feishu.cn/hc/zh-CN/articles/658874173365)
- [Feishu help: Base automations and their monthly runs](https://www.feishu.cn/hc/zh-CN/articles/665088655709)

## Read next

- [How to tell a Xiaohongshu note reported as sponsored](xiaohongshu-sponsored-note-detection.md)
- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-feishu-base/
