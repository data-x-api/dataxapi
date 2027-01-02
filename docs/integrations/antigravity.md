# Use DataXAPI in Antigravity

Give Antigravity public data from 94 platforms. Fill in 1 fields once: 5 tools, 544 endpoints, from $0.0003 a call, and a failed call is never charged. Can Antigravity read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

The address Antigravity connects to: `https://api.dataxapi.com/mcp?ch=antigravity`. One address and one header: your API key as a bearer token.

## Set it up

Three steps inside Antigravity. Written from the client's own documentation.

1. Open the place MCP servers are added: The Antigravity editor: … at the top of the agent panel → MCP Servers → Manage MCP Servers → View raw config, which opens mcp_config.json. If the file is empty, paste the whole JSON below; if it already has mcpServers, add only its dataxapi entry there and keep the other servers. Put your own key in place of “your API key”, keeping Bearer and the space before it, and save

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| JSON | {"mcpServers":{"dataxapi":{"serverUrl":"https://api.dataxapi.com/mcp?ch=antigravity","headers":{"Authorization":"Bearer your API key"}}}} |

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

## Tips for Antigravity

- **Use a dedicated key.** Create a key named “Antigravity” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If Antigravity asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about Antigravity

- No Douyin, TikTok or Xiaohongshu account is needed: Antigravity reads their public data through DataXAPI, and the calls need a DataXAPI key (or a DataXAPI sign-in, below).
- In the Antigravity CLI it is one command: `agy mcp add -H "Authorization: Bearer your API key" dataxapi "https://api.dataxapi.com/mcp?ch=antigravity"` (the flag goes before the name). `agy mcp list` then shows dataxapi as enabled, which means it is configured; whether the key works shows at the first `account` call.
- Signing in instead of a key: use the address `https://api.dataxapi.com/mcp` without `?ch=` (Antigravity checks that the address is the one the server names) and leave out `headers`. Then choose Authenticate beside the server in the app's MCP Servers (or from `/mcp` in the CLI), sign in to DataXAPI in the browser and approve, copy the authorization code, and paste it into Enter authorization code and Submit (in the CLI, paste it in the terminal). Calls are charged to that account's balance.
- ~/.gemini/config/mcp_config.json is for every project; a project's own `.agents/mcp_config.json` is for that project alone. The key sits in the file as it is: do not commit that file to a repository.
- Antigravity takes remote servers over Streamable HTTP only, as `serverUrl` (`url` works too); the old HTTP+SSE transport and the `httpUrl` and `sseUrl` fields are not supported.
- Run with the Antigravity CLI on 2026-12-10 with a key in the header: it listed five tools, `find`, `describe`, `call`, `read_more` and `account`, and `find` for “tiktok account recent videos” answered with `tiktok.users.videos.list` first.

### The first call

In an agent conversation first ask: “Use DataXAPI's account tool to show my balance.” It costs nothing; a balance back means the key (or the sign-in) works, and `unauthorized` or a 401 means the key or the `Bearer ` before it is wrong. Then ask: “Use DataXAPI to get the latest videos of this TikTok account”, with the account.

From Antigravity's own documentation, read on 2026-12-10. Menus move: if a step differs, the client's page is right.

- https://antigravity.google/docs/mcp

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| Antigravity does not list the DataXAPI tools | Antigravity was started before the entry was added, or the address is not the one above. | Check the entry, then quit Antigravity and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from Antigravity. The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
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

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/integrations/antigravity/?ref=gh-answers)
