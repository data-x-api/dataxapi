# Use DataXAPI in Feishu (Lark)

Give Feishu (Lark) public data from 94 platforms. Fill in 3 fields once: 5 tools, 544 endpoints, from $0.0003 a call, and a failed call is never charged. Can Feishu (Lark) read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

The address Feishu (Lark) connects to: `https://api.dataxapi.com/mcp`. One address and one header: your API key as a bearer token.

## Set it up

Three steps inside Feishu (Lark). Written from the client's own documentation.

1. Open the place MCP servers are added: Feishu aily (Doubao work partner): an agent's settings → MCP services → Add custom MCP service

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| Request URL | https://api.dataxapi.com/mcp |
| Endpoint type | Streamable HTTP |
| Header | Authorization, set to be typed by each user: Bearer, a space, and their own API key |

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

## Tips for Feishu (Lark)

- **Use a dedicated key.** Create a key named “Feishu (Lark)” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If Feishu (Lark) asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about Feishu (Lark)

- aily is a Feishu product for companies: the company has to have it switched on. Feishu's help centre now calls it 豆包工作伙伴.
- Without aily, a Feishu Base (多维表格) automation can call the HTTP API on a schedule: its “Send HTTP request” step takes the endpoint's address, its query parameters and an `Authorization` header, and writes the answer back to a field. There is no AI in that: you pick the endpoint yourself.

### The first call

Switch the DataXAPI service on in the chat and first ask it to list the tools; then ask: “Use DataXAPI to find popular Xiaohongshu notes about sunscreen.” A 401 means the key or the `Bearer ` before it is wrong.

From Feishu (Lark)'s own documentation, read on 2026-10-29. Menus move: if a step differs, the client's page is right.

- https://aily.feishu.cn/hc/1u7kleqg_fiogabrc
- https://www.feishu.cn/hc/zh-CN/articles/410063847664

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| Feishu (Lark) does not list the DataXAPI tools | Feishu (Lark) was started before the entry was added, or the address is not the one above. | Check the entry, then quit Feishu (Lark) and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from Feishu (Lark). The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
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
- [MCP](https://dataxapi.com/mcp/?ref=gh-answers)
- [What an agent reads to set itself up](https://dataxapi.com/agents/?ref=gh-answers)

---

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/integrations/feishu/?ref=gh-answers)
