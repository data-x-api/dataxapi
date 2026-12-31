# WeChat Official Accounts data in your AI

Ask your AI about WeChat Official Accounts and it answers with live data: 11 endpoints through 5 MCP tools or one skill package, from $0.0120 a call. Paste one prompt with your key to connect; a failed call is never charged.

Updated 2026-12-29

- Endpoints: 11 (on WeChat Official Accounts, one response shape)
- Price: from $0.0120 (each endpoint at its own price; a failed call is free)
- MCP tools: `find`, `describe`, `call`, `read_more`, `account` (4 of them free, without a key)
- Skill package: [dataxapi-wechat-mp](https://dataxapi.com/skills/dataxapi-wechat-mp.zip)

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Paste it into your agent. It reads the page the prompt points to and connects itself.

Ask about WeChat Official Accounts:

- List the latest articles of this WeChat Official Account.
- How many reads and likes did this Official Account article get?
- Get the full text of this Official Account article.

## What to ask about WeChat Official Accounts, and the endpoint that answers

Your AI picks the endpoint itself, looking it up with `find` when it is not sure. These are the ones it lands on, with what each call costs.

| You ask | Endpoint | Price |
| --- | --- | --- |
| List the latest articles of this WeChat Official Account. | [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list` | $0.0200 |
| How many reads and likes did this Official Account article get? | [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics` | $0.0200 |
| Get the full text of this Official Account article. | [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/) `wechat_mp.articles.get` | $0.0200 |

## One question, two tool calls

What happens when you ask about WeChat Official Accounts: your AI looks the endpoint up for free, then pays for one call. When the endpoint is plain from the list, it skips the lookup.

> List the latest articles of this WeChat Official Account.

|  |  |  |
| --- | --- | --- |
| `find({ query: "List the latest articles of this WeChat Official Account.", platform: "wechat_mp" })` | Found wechat_mp.accounts.articles.list · $0.0200 a call | Free |
| `call({ capability: "wechat_mp.accounts.articles.list", id: "gh_13c97ab93ce8", max_price: "0.02" })` | Up to 10 post objects · compact view | $0.0200 |

2 tool calls · 1 charged · $0.0200. Up to 10 post objects came back in the standard shape. Your AI answers from it and says what the call cost.

## The WeChat Official Accounts skill package

For agents that read skills (Claude Code, Codex, Cursor): one SKILL.md that lists the 11 WeChat Official Accounts endpoints with their prices, how to call them by MCP, command line or REST, how paging works and which endpoint answers which question.

Tell your AI: Install the DataXAPI skill dataxapi-wechat-mp from https://dataxapi.com/skills/dataxapi-wechat-mp.zip.

## All 11 WeChat Official Accounts endpoints your AI can call

Each one is a capability ID your AI passes to `call`. The name leads to the endpoint's page: its parameters, fields and a recorded response.

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/) | `wechat_mp.accounts.articles.list` | $0.0200 |
| [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get/) | `wechat_mp.accounts.get` | $0.0200 |
| [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list/) | `wechat_mp.articles.comments.list` | $0.0200 |
| [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/) | `wechat_mp.articles.get` | $0.0200 |
| [WeChat Official Account article with its stats](https://dataxapi.com/apis/wechat_mp/articles/full/get/) | `wechat_mp.articles.full.get` | $0.0400 |
| [WeChat Official Account low-follower viral articles](https://dataxapi.com/apis/wechat_mp/articles/trending/) | `wechat_mp.articles.trending` | $0.0600 |
| [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics/) | `wechat_mp.articles.metrics` | $0.0200 |
| [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list/) | `wechat_mp.comments.replies.list` | $0.0200 |
| [WeChat Official Account name search](https://dataxapi.com/apis/wechat_mp/accounts/search/) | `wechat_mp.accounts.search` | $0.05635 per item, at least $0.0600 a call |
| [WeChat Official Account owner](https://dataxapi.com/apis/wechat_mp/accounts/owner/get/) | `wechat_mp.accounts.owner.get` | $0.1 |
| [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/) | `wechat_mp.articles.top_reads.list` | $0.0120 |

[Every WeChat Official Accounts price, and what is charged →](https://dataxapi.com/pricing/wechat_mp/) · [WeChat Official Accounts API](https://dataxapi.com/apis/wechat_mp/) · [MCP](https://dataxapi.com/mcp/)

## Questions

### What does it cost to ask about WeChat Official Accounts?

Finding endpoints, reading their parameters and reading on in a result are free. A call costs from $0.0120, each WeChat Official Accounts endpoint at its own price. A call that fails is never charged.

### Do I need a WeChat Official Accounts account?

No. There is no WeChat Official Accounts login and no cookie to hand over: your AI uses your DataXAPI key and nothing else.

### Which AI clients work?

Any client that speaks MCP. Pasting the prompt sets up Claude Code, Cursor, Codex by itself; it holds your key, so send it only to your own AI. Connectors on the web sign in through the browser, and other clients take the server's address and your key by hand.

### Do I need the skill package as well as MCP?

No, either is enough. MCP gives your AI the tools; the skill tells an agent that reads skills which endpoint to use and what it costs, before it calls anything.

### Can my AI spend more than I want?

Every key can carry a daily or monthly budget, and every call a `max_price`. When the balance runs out, calls stop; nothing is charged on credit.

## The same in your AI for other platforms

[Douyin](https://dataxapi.com/mcp/douyin/) · [Bilibili](https://dataxapi.com/mcp/bilibili/) · [Kuaishou](https://dataxapi.com/mcp/kuaishou/) · [Telegram](https://dataxapi.com/mcp/telegram/) · [X (Twitter)](https://dataxapi.com/mcp/x/) · [Facebook](https://dataxapi.com/mcp/facebook/) · [Google Ads](https://dataxapi.com/mcp/google/) · [LinkedIn](https://dataxapi.com/mcp/linkedin/) · [Meta Ad Library](https://dataxapi.com/mcp/meta/) · [Threads](https://dataxapi.com/mcp/threads/) · [Instagram](https://dataxapi.com/mcp/instagram/) · [TikTok](https://dataxapi.com/mcp/tiktok/) · [Weibo](https://dataxapi.com/mcp/weibo/) · [Xiaohongshu (RedNote)](https://dataxapi.com/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/mcp/youtube/) · [WeChat Channels](https://dataxapi.com/mcp/wechat_channels/) · [WeChat Search](https://dataxapi.com/mcp/wechat/) · [Reddit](https://dataxapi.com/mcp/reddit/) · [Zhihu](https://dataxapi.com/mcp/zhihu/) · [Pinterest](https://dataxapi.com/mcp/pinterest/) · [Pinduoduo](https://dataxapi.com/mcp/pinduoduo/)

---

Generated from catalog revision d47997e3f68b38b0, price book 197. [Page](https://dataxapi.com/mcp/wechat_mp/)
