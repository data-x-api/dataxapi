# Use DataXAPI in DeepSeek Harness

Give DeepSeek Harness public data from 94 platforms. Fill in 5 fields once: 5 tools, 544 endpoints, from $0.0003 a call, and a failed call is never charged. Can DeepSeek Harness read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

The address DeepSeek Harness connects to: `https://api.dataxapi.com/mcp`. One address and one header: your API key as a bearer token.

## Set it up

Three steps inside DeepSeek Harness. Written from the client's own documentation.

1. Open the place MCP servers are added: DeepSeek Harness: in $DSH_HOME/profiles/<name>/cordis.patch.yml add an entry for @deepseek-ai/dsh-mcp-client, then restart or reload the profile

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| serverName | dataxapi |
| transport | streamable-http |
| url | https://api.dataxapi.com/mcp |
| headers | Authorization: Bearer, a space, then your API key |
| toolCallTimeoutMs | 300000 |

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

## Tips for DeepSeek Harness

- **Use a dedicated key.** Create a key named “DeepSeek Harness” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If DeepSeek Harness asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about DeepSeek Harness

- DeepSeek Harness is in developer preview, so its settings may change. Its built-in client takes fixed headers, which is what a key needs.
- Its default timeout for a tool is about 60 seconds, so give a longer one.

### The first call

Ask: “Use DataXAPI to list the latest articles of this WeChat Official Account.” A 401 means the key or its Bearer prefix is wrong.

From DeepSeek Harness's own documentation, read on 2026-11-04. Menus move: if a step differs, the client's page is right.

- https://github.com/deepseek-ai/deepseek-harness/discussions/8202

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| DeepSeek Harness does not list the DataXAPI tools | DeepSeek Harness was started before the entry was added, or the address is not the one above. | Check the entry, then quit DeepSeek Harness and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from DeepSeek Harness. The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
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

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/integrations/deepseek-harness/?ref=gh-answers)
