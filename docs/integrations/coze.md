# Use DataXAPI in Coze (扣子)

Give Coze (扣子) public data from 94 platforms. Fill in 5 fields once: 5 tools, 544 endpoints, from $0.0003 a call, and a failed call is never charged. Can Coze (扣子) read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

The address Coze (扣子) connects to: `https://api.dataxapi.com/mcp`. One address and one header: your API key as a bearer token.

## Set it up

Three steps inside Coze (扣子). Written from the client's own documentation.

1. Open the place MCP servers are added: Sign in to TRAE 编程轻量版 (formerly 扣子编程), choose 回到旧版 at the top right of its home page for the low-code projects → a workspace → Library (资源库) → +Resource (+资源) → Plugin (插件), of the type MCP; once it is made and published, add it to an agent or a workflow

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| Plugin URL | https://api.dataxapi.com/mcp |
| Authentication | Service → Service token / API key |
| Location | Header |
| Parameter name | Authorization |
| Service token / API key | Bearer, a space, and your API key |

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

## Tips for Coze (扣子)

- **Use a dedicated key.** Create a key named “Coze (扣子)” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If Coze (扣子) asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about Coze (扣子)

- coze.cn has a new name: 扣子 is now TRAE 轻量版 and 扣子编程 is TRAE 编程轻量版; the steps here are for the latter's low-code projects. In TRAE 轻量版 itself, on the web or the desktop, there is also 扩展 → MCP → 添加自定义 MCP, where the server is pasted as JSON with its `url`; its page does not say whether a header is read there. coze.com's documents list no MCP plugin type.
- The plugin has one key, used by everyone who uses the plugin: keep it to yourself, do not publish it to a store, and give the key a daily budget.
- After saving, run one tool in the plugin's test run (`find` costs nothing), then publish it; only a published plugin can be added to an agent.

### The first call

Add the plugin to an agent and ask in its chat: “Use DataXAPI to find popular Xiaohongshu notes about sunscreen.”

From Coze (扣子)'s own documentation, read on 2026-12-25. Menus move: if a step differs, the client's page is right.

- https://docs.coze.cn/guides_create_a_plugin_based_on_mcp
- https://docs.coze.cn/mcp
- https://www.coze.com/open/docs/guides/plugin

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| Coze (扣子) does not list the DataXAPI tools | Coze (扣子) was started before the entry was added, or the address is not the one above. | Check the entry, then quit Coze (扣子) and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from Coze (扣子). The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
| `call` says `insufficient_balance` or `key_budget_exceeded` | The balance, or this key's budget, does not cover the price of the call. Nothing was charged. | Ask it to run `account`, then top up or raise the key's budget. |

## All clients

- [Use DataXAPI in Claude Code](claude-code.md)
- [Use DataXAPI in Cursor](cursor.md)
- [Use DataXAPI in Codex](codex.md)
- [Use DataXAPI in n8n](n8n.md)
- [Use DataXAPI in Cherry Studio](cherry-studio.md)
- [Use DataXAPI in Trae](trae.md)
- [Use DataXAPI in Dify](dify.md)
- [Use DataXAPI in ChatGPT](chatgpt.md)
- [Use DataXAPI in Claude](claude.md)
- [Use DataXAPI in Feishu (Lark)](feishu.md)
- [MCP](https://dataxapi.com/mcp/?ref=gh-answers)
- [What an agent reads to set itself up](https://dataxapi.com/agents/?ref=gh-answers)

---

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/integrations/coze/?ref=gh-answers)
