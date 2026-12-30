# What do Xiaohongshu error codes 300011, 300012 and 300013 mean?

300011, 300012 and 300013 are codes in the answer when Xiaohongshu's web requests are refused: their messages speak of an abnormal account, a network problem and abnormal access frequency. We found no public explanation from Xiaohongshu beyond those messages. With a data API no account or network of yours is in the request, and a failed call is not charged. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each one says

These are messages as users and open-source code report them, not a list from Xiaohongshu. Names such as `IP_BLOCK` are how those projects read a code, not what Xiaohongshu calls it.

| Code | Message | Where it was reported |
| --- | --- | --- |
| `300011` | 检测到账号异常，请稍后重启试试 (abnormal account detected) | MediaCrawler issue 757, along with status 461. Its client treats the code as a security limit on the account |
| `300012` | 网络连接异常，请检查网络设置或重启试试 (network connection problem) | The xhs library calls it `IP_BLOCK`; MediaCrawler calls it `IP_ERROR_CODE` |
| `300013` | 访问频次异常，请勿频繁操作或重启试试 (abnormal access frequency) | MediaCrawler issue 522, on an author's page; DouyinLiveRecorder issue 887, on a live-stream address |
| `300015` | 浏览器异常，请尝试关闭/卸载风险插件或重启试试！ (browser problem) | The xhs library calls it `SIGN_FAULT` |
| `300017` | 访问链接异常 (abnormal access link) | OpenCLI issue 557: a note's page redirected to an error page carrying this code |

## Why you run into them

They show up when your own program or tool reads Xiaohongshu with a logged-in account or a browser of yours. The word “restart” in a message does not tell you what to change, and the reports differ in what was being read. How to get past them is not something we cover.

## If you would rather not deal with them

Call `xiaohongshu.notes.search` with a keyword, or `xiaohongshu.notes.get` with a link, at $0.02. You send your key; no account, cookie or proxy of yours. 100 notes read by link come to $2. If a call fails you get an error and pay nothing, and you decide when to try again.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" \
  --data-urlencode "query=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

- MediaCrawler issue 757: status 461 and code 300011
- MediaCrawler issue 522: code 300013
- DouyinLiveRecorder issue 887: code 300013
- OpenCLI issue 557: code 300017
- MediaCrawler: Xiaohongshu client
- The xhs library (open-source project): its errors

## Read next

- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [How do I export Xiaohongshu (RedNote) data?](export-xiaohongshu-data.md)
- [How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs](how-to-collect-xiaohongshu-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-300011-300013-error-codes/
