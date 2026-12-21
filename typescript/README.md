# DataXAPI for TypeScript

[DataXAPI](https://dataxapi.com/?ref=gh-dataxapi) is market data infrastructure for developers and AI agents: public
data from social and content platforms (Douyin, Xiaohongshu (RedNote), TikTok, WeChat, X, YouTube and more) behind one
key and one response shape, paid per call from $0.0003, with failed calls free and $0.10 of free credit on sign-up.
Social media is the largest category; creator rate cards, ad libraries and shop products are the others. Every
endpoint is in the live catalog at [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-dataxapi), and the MCP
server's `find` tool looks one up from a need put in words.

`@dataxapi/sdk` is the TypeScript client: every endpoint is a typed method, generated from the catalog, with its price
in its comment.

## 中文说明

怎么用程序或 AI 读小红书、抖音、公众号、视频号的公开数据？DataXAPI 一把 Key 就能调各大社媒和内容平台的公开数据，
比如搜小红书笔记和导出评论、取公众号历史文章和阅读数、查视频号作品数据、看抖音指数（巨量算数）、把视频转成文字。
不用登录平台账号，不用 Cookie；按次付费，$0.0003 起，失败不扣费。免费试用最多 333 次，不用绑卡。

TypeScript SDK：每个接口都是一个带类型的方法，注释里写着价格。

```sh
npm install @dataxapi/sdk
```

[全部接口](https://dataxapi.com/zh/apis/?ref=gh-dataxapi) · [价格](https://dataxapi.com/zh/pricing/?ref=gh-dataxapi) ·
现成的小工具：[公众号历史文章批量导出](https://github.com/data-x-api/wechat-article-export)、
[公众号转 RSS](https://github.com/data-x-api/wechat-rss)、
[不用登录的小红书 MCP](https://github.com/data-x-api/xiaohongshu-mcp-no-login)、
[查抖音指数](https://github.com/data-x-api/douyin-index-api)

## Install

```sh
npm install @dataxapi/sdk
```

Node 20 or later; ES module only; no dependencies.

Version 1 is a new client for the new interface. Code written for `@dataxapi/sdk` 0.x does not carry over: see the
[guide](https://dataxapi.com/docs/sdk/?ref=gh-dataxapi).

## Quick start

Make a key in the [console](https://dataxapi.com/console/keys/?ref=gh-dataxapi) and put it in the environment variable
`DATAXAPI_API_KEY`.

```ts
import { DataXAPI } from "@dataxapi/sdk";
const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.videos.comments.list({ id: "7694940173372575014" });
```

`result.data.items` is the page of comments; `result.meta.billing.amount` is what the call was charged.

One call is one page, charged on its own. Every call goes out under an idempotency key the SDK makes, so its own
retries are never charged twice. `dx.call(id, params, { maxPrice })` calls by ID and is refused before it runs if it
could cost more. `dx.pages(…)` and `dx.items(…)` walk pages within limits on pages, items and money.

## Connect an AI agent

Keep the key in the client’s connection settings. For setup instructions, see [agents.md](https://dataxapi.com/agents.md?ref=gh-dataxapi).

Add the MCP server yourself: `https://api.dataxapi.com/mcp` (streamable HTTP), with the header
`Authorization: Bearer <your key>`; clients that sign in by OAuth (ChatGPT, Claude) need only the address. Five tools:
`find`, `describe`, `call`, `read_more`, `account`. `npx dataxapi setup` writes the MCP entry and the base skill for
Claude Code, Codex and Cursor. Setup guides: [dataxapi.com/mcp](https://dataxapi.com/mcp/?ref=gh-dataxapi).

## Platforms and example endpoints

| Platform | Example endpoints |
|---|---|
| Douyin API (抖音) | `douyin.videos.search`, `douyin.videos.comments.list`, `douyin.users.get`; 巨量算数 keyword index `douyin.index.keywords.history`; 星图 rate card `douyin.xingtu.creators.rates.get` |
| Xiaohongshu (RedNote) API (小红书) | `xiaohongshu.notes.search`, `xiaohongshu.notes.comments.list`, `xiaohongshu.users.get`; 蒲公英 creators `xiaohongshu.pgy.creators.get` |
| TikTok API | `tiktok.videos.search`, `tiktok.videos.transcript.get`, `tiktok.shop.products.reviews.list`, `tiktok.creative_center.ads.search` |
| WeChat (微信公众号, 视频号) | `wechat_mp.accounts.articles.list`, `wechat_mp.articles.metrics`, `wechat_channels.videos.comments.list` |
| Kuaishou, Bilibili, Weibo, Zhihu | `kuaishou.videos.search`, `bilibili.videos.get`, `weibo.trends.list`, `zhihu.questions.answers.list` |
| X, YouTube, Instagram, Reddit | `x.posts.search`, `youtube.videos.transcript.get`, `instagram.users.posts.list`, `reddit.posts.comments.list` |
| Facebook, Threads, LinkedIn, Telegram, Pinterest | `facebook.pages.posts.list`, `threads.posts.search`, `linkedin.companies.posts.list`, `telegram.channels.messages.list`, `pinterest.pins.search` |
| Ad libraries | `meta.ads.search`, `google.advertisers.ads.list`, `linkedin.ads.search`, `tiktok.ads.search` |

Every platform answers in the same shape: the same parameters, paging, errors and fields. A field a platform cannot
give is listed as missing, not silently dropped.

## Links

- Pricing: [dataxapi.com/pricing](https://dataxapi.com/pricing/?ref=gh-dataxapi) (every endpoint's price, as a file: [prices.json](https://dataxapi.com/prices.json))
- Docs: [dataxapi.com/docs](https://dataxapi.com/docs/?ref=gh-dataxapi); this SDK: [dataxapi.com/docs/sdk](https://dataxapi.com/docs/sdk/?ref=gh-dataxapi)
- All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-dataxapi); for agents: [llms.txt](https://dataxapi.com/llms.txt), [openapi.json](https://dataxapi.com/openapi.json)
- MCP server: [dataxapi.com/mcp](https://dataxapi.com/mcp/?ref=gh-dataxapi); Skills: [dataxapi.com/skills](https://dataxapi.com/skills/?ref=gh-dataxapi)
- The Python SDK is `dataxapi` on PyPI; the command line is `dataxapi` on npm (`npx dataxapi --help`).
- 中文：[dataxapi.com/zh](https://dataxapi.com/zh/?ref=gh-dataxapi)

## Licence

MIT
