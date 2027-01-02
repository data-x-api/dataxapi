# Use DataXAPI in ChatGPT

Yes: add one MCP address to ChatGPT and it reads public Xiaohongshu, Douyin, WeChat and TikTok data itself, in three steps. Sign in to DataXAPI and approve; no key to copy: 5 tools, 544 endpoints on 94 platforms, from $0.0003 a call, and a failed call is never charged.

Updated 2026-12-29

The address ChatGPT connects to: `https://api.dataxapi.com/mcp`. One address. You sign in to DataXAPI and approve; no key is copied anywhere.

## Connect it

Three steps inside ChatGPT: the address, then sign in to DataXAPI and approve. No key is typed anywhere. Written from the client's own documentation.

1. Open the place MCP servers are added: ChatGPT on the web: Plugins → + → Add custom MCP server; the name, the MCP address and OAuth as its authentication; tick the risk notice and choose Create as a plugin

2. Fill in the fields: One address. You sign in to DataXAPI and approve; no key is copied anywhere.

| Field | Value |
| --- | --- |
| Name | DataXAPI |
| URL | https://api.dataxapi.com/mcp |
| Authentication | OAuth: sign in to DataXAPI and approve |

3. Save, then ask it to list the tools: You should get the five below.

## Check access

Listing tools and checking prices with find are free. To verify authorization, use account with {"what":"balance"} on the same MCP connection. No paid call is needed.

> List the DataXAPI tools.

> List the DataXAPI tools and use account with {"what":"balance"} on the same MCP connection. Confirm access without showing the balance or making a paid call.

DataXAPI lists 5 tools: `find` finds the endpoint for a question, `describe` shows its parameters and price, `call` runs it (the only one that is charged), `read_more` re-reads a result for 24 hours, and `account` shows your balance. The catalog has 544 endpoints on 94 platforms.

## A first conversation

A question, the calls it made, and what each one cost.

> What has @nasa posted on TikTok lately?

|  |  |  |
| --- | --- | --- |
| `find({ query: "tiktok account recent videos" })` | Found tiktok.users.videos.list · TikTok user videos · $0.0020 a call | Free |
| `call({ capability: "tiktok.users.videos.list", username: "nasa", max_price: "0.01" })` | Up to 10 videos · compact view | $0.0020 |

2 tool calls · 1 charged · $0.0020

## Tips for ChatGPT

- **Sign in.** One address. You sign in to DataXAPI and approve; no key is copied anywhere.
- **Let the free tools run without asking.** If ChatGPT asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about ChatGPT

- ChatGPT's help centre gives custom MCP servers to ChatGPT Business and Enterprise/Edu, on the web only; on Business only admins and owners add one. On Pro only read and fetch tools can be used, so `call`, which is not marked read-only, may not run there.
- ChatGPT cannot send an API key: it connects by OAuth only. You sign in to DataXAPI and approve once; calls are charged to that account's balance.
- In a workspace, the tools are frozen when an admin approves the server; an admin chooses Refresh when they change.

### The first call

Open a new chat, type @ and pick DataXAPI, then ask: “@DataXAPI What are the top Xiaohongshu notes on camping this week?” Allow the call when ChatGPT asks.

From ChatGPT's own documentation, read on 2026-10-29. Menus move: if a step differs, the client's page is right.

- https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- https://developers.openai.com/plugins/deploy/connect-chatgpt
- https://developers.openai.com/plugins/build/auth.md

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| ChatGPT does not list the DataXAPI tools | ChatGPT was started before the entry was added, or the address is not the one above. | Check the entry, then quit ChatGPT and start it again. |
| unauthorized | Access is missing or has expired. | Reconnect, approve access in the browser, then check your balance. |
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
- [Use DataXAPI in Claude](claude.md)
- [Use DataXAPI in Feishu (Lark)](feishu.md)
- [MCP](https://dataxapi.com/mcp/?ref=gh-answers)
- [What an agent reads to set itself up](https://dataxapi.com/agents/?ref=gh-answers)

---

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/integrations/chatgpt/?ref=gh-answers)
