# Use DataXAPI in Codex

Give Codex public data from 94 platforms. Paste one prompt and it sets itself up: 5 tools, 546 endpoints, from $0.0003 a call, and a failed call is never charged. Can Codex read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

## Connect Codex with one command

Install Node.js 20 or later, open Codex once and quit it, then run this in a terminal (on Windows, press Win + R and type cmd):

```bash
npx -y dataxapi connect
```

Check the code in your browser and approve. There is no key to copy, and you can sign up at that step with a free trial. It backs up your config and adds only the DataXAPI entry. Open Codex again and ask.

To undo, run `npx -y dataxapi connect --undo`

Paste this into Codex:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Codex reads that page, fetches what you ask for right away and saves the connection. Your key is in the prompt, so don’t post it anywhere public.

## Or set it up by hand

For manual setup, start Codex with DATAXAPI_API_KEY in its environment. Signing in to the CLI does not set it. Check existing entries before writing a new one.

1. Set the environment variable: Set it locally for the process that starts Codex. Keep the key out of repositories and public posts.

```bash
export DATAXAPI_API_KEY="dx_…"
```

2. Add the server: One command, or the same entry written into `~/.codex/config.toml`.

For the setup command, use Node.js 20 or later and run npm install -g dataxapi. Alternatively, replace dataxapi with npx dataxapi. The client process must have DATAXAPI_API_KEY set.

```bash
dataxapi setup --client codex
```

```toml
[mcp_servers.dataxapi]
url = "https://api.dataxapi.com/mcp"
bearer_token_env_var = "DATAXAPI_API_KEY"
```

3. Restart Codex: Then ask it to list the DataXAPI tools. You should get the five below.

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

## Tips for Codex

- **Use a dedicated key.** Create a key named “Codex” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If Codex asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about Codex

- Choose either browser approval or the manual key configuration. For browser approval, check for an existing entry first, then run `codex mcp add dataxapi --url https://api.dataxapi.com/mcp`. If authorization does not start, run `codex mcp login dataxapi`. Omit bearer_token_env_var on this route.

### The first call

Start Codex in a terminal and ask: “Use DataXAPI to get the comments on this Douyin video”, with a link. Approve the `call` tool when it asks.

From Codex's own documentation, read on 2026-10-29. Menus move: if a step differs, the client's page is right.

- https://learn.chatgpt.com/docs/extend/mcp?surface=cli

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| Codex does not list the DataXAPI tools | Codex was started before the entry was added, or the address is not the one above. | Check the entry, then quit Codex and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from Codex. The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
| `call` says `insufficient_balance` or `key_budget_exceeded` | The balance, or this key's budget, does not cover the price of the call. Nothing was charged. | Ask it to run `account`, then top up or raise the key's budget. |

## All clients

- [Use DataXAPI in Claude Code](claude-code.md)
- [Use DataXAPI in Cursor](cursor.md)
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

Generated from catalog revision 7dca118fb25c8e0c, price book 197. [Page](https://dataxapi.com/integrations/codex/?ref=gh-answers)
