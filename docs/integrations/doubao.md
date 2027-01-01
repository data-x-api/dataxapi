# Use DataXAPI in Doubao

Give Doubao public data from 94 platforms. Fill in 4 fields once: 5 tools, 546 endpoints, from $0.0003 a call, and a failed call is never charged. Can Doubao read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

The address Doubao connects to: `https://api.dataxapi.com/mcp`. One address and one header: your API key as a bearer token.

## Set it up

Three steps inside Doubao. Written from the client's own documentation.

1. Open the place MCP servers are added: The Doubao desktop app: 插件·技能·伙伴 on the left (技能·连接器·伙伴 in some versions) → + at the top right → new custom plugin

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| Server name | dataxapi |
| Transport | HTTP |
| Server URL | https://api.dataxapi.com/mcp |
| Custom headers | Header name Authorization, and for the secret: Bearer, a space, then your API key |

3. Save, then ask it to list the tools: You should get the five below.

## Check access

Listing tools and checking prices with find are free. To verify authorization, use account with {"what":"balance"} on the same MCP connection. No paid call is needed.

> List the DataXAPI tools.

> List the DataXAPI tools and use account with {"what":"balance"} on the same MCP connection. Confirm access without showing the balance or making a paid call.

DataXAPI lists 5 tools: `find` finds the endpoint for a question, `describe` shows its parameters and price, `call` runs it (the only one that is charged), `read_more` re-reads a result for 24 hours, and `account` shows your balance. The catalog has 546 endpoints on 94 platforms.

## A first conversation

A question, the calls it made, and what each one cost.

> What has @nasa posted on TikTok lately?

|  |  |  |
| --- | --- | --- |
| `find({ query: "tiktok account recent videos" })` | Found tiktok.users.videos.list · TikTok user videos · $0.0020 a call | Free |
| `call({ capability: "tiktok.users.videos.list", username: "nasa", max_price: "0.01" })` | Up to 10 videos · compact view | $0.0020 |

2 tool calls · 1 charged · $0.0020

## Tips for Doubao

- **Use a dedicated key.** Create a key named “Doubao” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If Doubao asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about Doubao

- This is for the Doubao desktop app. Doubao's help page describes custom plugins under its work mode.

### The first call

Save, then start a task and ask: “Use DataXAPI to list the latest articles of this WeChat Official Account.” A 401 means the key or its Bearer prefix is wrong.

From Doubao's own documentation, read on 2026-11-04. Menus move: if a step differs, the client's page is right.

- https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| Doubao does not list the DataXAPI tools | Doubao was started before the entry was added, or the address is not the one above. | Check the entry, then quit Doubao and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from Doubao. The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
| `call` says `insufficient_balance` or `key_budget_exceeded` | The balance, or this key's budget, does not cover the price of the call. Nothing was charged. | Ask it to run `account`, then top up or raise the key's budget. |

## All clients

- [Use DataXAPI in Claude Code](claude-code.md)
- [Use DataXAPI in Cursor](cursor.md)
- [Use DataXAPI in Codex](codex.md)
- [Use DataXAPI in n8n](n8n.md)
- [Use DataXAPI in Cherry Studio](cherry-studio.md)
- [Use DataXAPI in Trae](trae.md)
- [Use DataXAPI in Coze (扣子)](coze.md)
- [Use DataXAPI in Dify](dify.md)
- [Use DataXAPI in ChatGPT](chatgpt.md)
- [Use DataXAPI in Claude](claude.md)
- [Use DataXAPI in Feishu (Lark)](feishu.md)
- [MCP](https://dataxapi.com/mcp/?ref=gh-answers)
- [What an agent reads to set itself up](https://dataxapi.com/agents/?ref=gh-answers)

---

Generated from catalog revision 7dca118fb25c8e0c, price book 197. [Page](https://dataxapi.com/integrations/doubao/?ref=gh-answers)
