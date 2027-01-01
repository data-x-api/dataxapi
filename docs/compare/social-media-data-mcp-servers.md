# Social media data MCP servers: reading data, not posting

Writing your own scraper means looking after logins, blocks and parsing; a data-reading MCP lets an AI client call ready endpoints. First tell reading from posting, then see whether it needs your platform account, how it authenticates, which Chinese platforms it has and which clients it works with. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-10-29, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Reading and posting are two kinds

Social media MCP servers come in two kinds. Posting servers publish and schedule on your own account and need write access to it. Reading servers take public posts, accounts and comments.

If you only read data, you need not give write access.

Reading servers are of two sorts too: those that log in with your own platform account, as open-source projects mostly do, which puts the risk on your account; and those where the service does the reading and you hold only its key.

## Options side by side

The table ranks no one: open source first, then general services, then services for Chinese platforms. A cell saying not listed means the pages do not say, not that it is missing.

| Option | Signs in with your account | Auth | Chinese platforms | Clients its pages name |
| --- | --- | --- | --- | --- |
| xiaohongshu-mcp (open source) | Yes: signs in to Xiaohongshu and keeps the cookies | Local signed-in session | Xiaohongshu | Claude Code, Cursor, Cline, VSCode, Gemini CLI, OpenClaw, Cherry Studio and more |
| yzfly/douyin-mcp-server (open source, archived) | No | Transcripts need a SiliconFlow or Alibaba Bailian key | Douyin | Not checked for this page |
| Bright Data MCP | No | The hosted address takes the token in the URL, or local `npx`; OAuth not listed on its pages (2026-10-29) | Not listed on its pages (2026-10-29) | Claude Desktop, Claude Code, Cursor and more |
| SocialCrawl MCP | No | Local only, `npx socialcrawl-mcp`, with the key in an environment variable; OAuth not listed on its pages (2026-10-29) | Douyin, Xiaohongshu | Claude Code, Claude Desktop, Cursor, Windsurf, Codex, OpenClaw |
| RedFox MCP | No | One remote server per platform, with the `REDFOX_API_KEY` header; also a local npm package; OAuth not listed on its pages (2026-10-29) | Douyin, Xiaohongshu, Official Accounts, Channels, Kuaishou, Bilibili, Toutiao | Codex, Workbuddy, Claude |
| DataXAPI | No | One remote server, `Authorization: Bearer` with a key, or OAuth | Douyin, Xiaohongshu, Official Accounts, Channels, WeChat Search, Kuaishou, Bilibili, Weibo, Zhihu | Claude Code, Cursor, Codex, ChatGPT, Claude, Cherry Studio, n8n |

## How DataXAPI differs

**Xingtu and PGY**: 11 Xingtu endpoints, from finding creators to rates, audiences, conversion and metrics; 7 PGY endpoints, from finding creators to audiences, metrics and keyword indexes. Product reviews from Xiaohongshu and TikTok Shop too, all under one key.

**Against Qovia**: a new Qovia account gets 50 trial calls; DataXAPI gives $0.10 in credit, enough for 5 WeChat article calls at $0.02 each. Paying Qovia by card or Alipay adds a 4.4% + $0.30 fee, and USDT 2% + $0.30; at DataXAPI what you top up is what you get. Its WeChat endpoints are four: account search, article lists, reads and Channels search, with no Official Account text or comments, Channels videos or WeChat Search listed. Its MCP docs have Claude Desktop bridged through `mcp-remote` and Node.js, and list no OAuth connection for ChatGPT (2026-11-03).

It only reads, never posts, and uses no platform account or cookie of yours. One remote server, `https://api.dataxapi.com/mcp`, covers every platform; clients that take a header send `Authorization: Bearer <key>`, and ChatGPT and Claude connectors sign in with OAuth, with no key typed.

Calls by ID, keyword and account read at call time, and each response has `meta.fetched_at`. A call through MCP is the same as one to the API: the endpoint's price from your balance. A failed call or a timeout is not charged.

## When to use DataXAPI

If you do not want to touch your own account, want the figures as they stand now, want Official Accounts, Channels and WeChat Search among Chinese platforms, and want one address for ChatGPT, Claude and coding tools: DataXAPI.

## How to connect DataXAPI

For Claude Code, Cursor and Codex, `dataxapi setup` writes the entry; in Cherry Studio and n8n, type the address and the `Authorization` header into the client; in ChatGPT and Claude, add a connector with the address alone and sign in with OAuth when asked.

Coming from xiaohongshu-mcp, the reading part maps to these: note search is xiaohongshu.notes.search (`query`, `sort`), note details xiaohongshu.notes.get (`id` or `url`), comments xiaohongshu.notes.comments.list, and a creator's profile xiaohongshu.users.get.

## Questions

**Will a server signed in with my Xiaohongshu account get it banned?** There are no public figures. xiaohongshu-mcp's README says one account cannot be signed in on several web clients, or the server gets signed out. Whether your own account is used decides whose risk it is.

**Which work in ChatGPT?** DataXAPI does: ChatGPT and Claude connect by OAuth, with no key to enter. Most of the others' pages list no OAuth (2026-10-29).

**Can an MCP server get Douyin comments?** Only if the service has the endpoint. DataXAPI's douyin.videos.comments.list is $0.002 a page; the archived douyin-mcp-server parses links and transcribes, and its pages list no comments tool (2026-10-29).

## Four options when a Xiaohongshu MCP login expires

Identify the login first. If DataXAPI will not connect, check the MCP URL and authorization. List tools, then check access with `account` on that connection without displaying the balance. An API key cannot renew another tool’s Xiaohongshu QR session. For public notes, see [WorkBuddy setup](../integrations/workbuddy.md).

| Approach | Use case | Check first |
| --- | --- | --- |
| Official platform API | Manage an account you own | Check approved scopes and expiry. |
| Self-hosted scraper or login-based MCP | Maintain an authorized local workflow | Can someone sign in again during unattended runs? |
| Annual dashboard plan | Browse ready-made topic rankings | Web access does not imply MCP access. |
| DataXAPI pay per call (no platform login) | Look up public notes by keyword and read comments | Requires DataXAPI authorization. No access to private drafts. |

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

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- eden.so blog: social media MCP servers
- mysocial.io blog: social media MCP servers
- Sociona MCP README (scopes)
- xiaohongshu-mcp on GitHub
- yzfly/douyin-mcp-server on GitHub
- Bright Data MCP on GitHub
- Apify MCP on GitHub
- Apify pricing
- SocialCrawl MCP server
- SocialCrawl pricing
- SocialCrawl llms.txt
- AIsa llms.txt
- AIsa pricing
- AIsa social data
- RedFox MCP
- RedFox pricing
- RedFox platforms
- Qovia MCP docs

## Read next

- [My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?](../answers/xiaohongshu-scraper-blocked-cost.md)
- [BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?](../answers/bettafish-data-source.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](../answers/xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](../answers/xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](../answers/xiaohongshu-mcp-300011.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/compare/social-media-data-mcp-servers/
