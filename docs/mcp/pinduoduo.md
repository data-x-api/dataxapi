# Pinduoduo data in your AI

Use MCP with 2 Pinduoduo endpoints to compare prices and check subsidies from $0.0120 per call, with no charge for failures.

Updated 2026-12-29

- Endpoints: 2 (on Pinduoduo, one response shape)
- Price: from $0.0120 (each endpoint at its own price; a failed call is free)
- MCP tools: `find`, `describe`, `call`, `read_more`, `account` (4 of them free, without a key)
- Skill package: [dataxapi-pinduoduo](https://dataxapi.com/skills/dataxapi-pinduoduo.zip)

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Paste it into your agent. It reads the page the prompt points to and connects itself.

Ask about Pinduoduo:

- Search Pinduoduo for 露营推车. Put group price, coupon display price and the original sales label side by side.
- Check 1028784850618 and 1014177893808 in one batch. Which is in the current Pinduoduo subsidy pool?

## What to ask about Pinduoduo, and the endpoint that answers

Your AI picks the endpoint itself, looking it up with `find` when it is not sure. These are the ones it lands on, with what each call costs.

| You ask | Endpoint | Price |
| --- | --- | --- |
| Search Pinduoduo for 露营推车. Put group price, coupon display price and the original sales label side by side. | [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search/) `pinduoduo.products.search` | $0.0120 |
| Check 1028784850618 and 1014177893808 in one batch. Which is in the current Pinduoduo subsidy pool? | [Pinduoduo subsidy batch check](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/) `pinduoduo.products.subsidy.list` | $0.0120 |

## One question, two tool calls

What happens when you ask about Pinduoduo: your AI looks the endpoint up for free, then pays for one call. When the endpoint is plain from the list, it skips the lookup.

> Search Pinduoduo for 露营推车. Put group price, coupon display price and the original sales label side by side.

|  |  |  |
| --- | --- | --- |
| `find({ query: "Search Pinduoduo for 露营推车. Put group price, coupon display price and the original sales label side by side.", platform: "pinduoduo" })` | Found pinduoduo.products.search · $0.0120 a call | Free |
| `call({ capability: "pinduoduo.products.search", query: "露营推车", max_price: "0.012" })` | Up to 50 group-buy offer objects · compact view | $0.0120 |

2 tool calls · 1 charged · $0.0120. Up to 50 group-buy offer objects came back in the standard shape. Your AI answers from it and says what the call cost.

## The Pinduoduo skill package

For agents that read skills (Claude Code, Codex, Cursor): one SKILL.md that lists the 2 Pinduoduo endpoints with their prices, how to call them by MCP, command line or REST, how paging works and which endpoint answers which question.

Tell your AI: Install the DataXAPI skill dataxapi-pinduoduo from https://dataxapi.com/skills/dataxapi-pinduoduo.zip.

## All 2 Pinduoduo endpoints your AI can call

Each one is a capability ID your AI passes to `call`. The name leads to the endpoint's page: its parameters, fields and a recorded response.

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search/) | `pinduoduo.products.search` | $0.0120 |
| [Pinduoduo subsidy batch check](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/) | `pinduoduo.products.subsidy.list` | $0.0120 |

[Every Pinduoduo price, and what is charged →](https://dataxapi.com/pricing/pinduoduo/) · [Pinduoduo API](https://dataxapi.com/apis/pinduoduo/) · [MCP](https://dataxapi.com/mcp/)

## Questions

### What does it cost to ask about Pinduoduo?

From $0.0120 per call, with no charge for failures. Search is priced per page. A subsidy check covers 1–50 IDs in one batch, with duplicate IDs counted once.

### Do I need a Pinduoduo account?

No. There is no Pinduoduo login and no cookie to hand over: your AI uses your DataXAPI key and nothing else.

### Which AI clients work?

Any client that speaks MCP. Pasting the prompt sets up Claude Code, Cursor, Codex by itself; it holds your key, so send it only to your own AI. Connectors on the web sign in through the browser, and other clients take the server's address and your key by hand.

### Do I need the skill package as well as MCP?

No, either is enough. MCP gives your AI the tools; the skill tells an agent that reads skills which endpoint to use and what it costs, before it calls anything.

### Can my AI spend more than I want?

Every key can carry a daily or monthly budget, and every call a `max_price`. When the balance runs out, calls stop; nothing is charged on credit.

## The same in your AI for other platforms

[Douyin](https://dataxapi.com/mcp/douyin/) · [Bilibili](https://dataxapi.com/mcp/bilibili/) · [Kuaishou](https://dataxapi.com/mcp/kuaishou/) · [Telegram](https://dataxapi.com/mcp/telegram/) · [X (Twitter)](https://dataxapi.com/mcp/x/) · [Facebook](https://dataxapi.com/mcp/facebook/) · [Google Ads](https://dataxapi.com/mcp/google/) · [LinkedIn](https://dataxapi.com/mcp/linkedin/) · [Meta Ad Library](https://dataxapi.com/mcp/meta/) · [Threads](https://dataxapi.com/mcp/threads/) · [Instagram](https://dataxapi.com/mcp/instagram/) · [TikTok](https://dataxapi.com/mcp/tiktok/) · [Weibo](https://dataxapi.com/mcp/weibo/) · [Xiaohongshu (RedNote)](https://dataxapi.com/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/mcp/youtube/) · [WeChat Channels](https://dataxapi.com/mcp/wechat_channels/) · [WeChat Search](https://dataxapi.com/mcp/wechat/) · [WeChat Official Accounts](https://dataxapi.com/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/mcp/reddit/) · [Zhihu](https://dataxapi.com/mcp/zhihu/) · [Pinterest](https://dataxapi.com/mcp/pinterest/)

---

Generated from catalog revision d47997e3f68b38b0, price book 197. [Page](https://dataxapi.com/mcp/pinduoduo/)
