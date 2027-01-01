# Use DataXAPI in WorkBuddy

Give WorkBuddy public data from 94 platforms. Fill in 4 fields once: 5 tools, 546 endpoints, from $0.0003 a call, and a failed call is never charged. Can WorkBuddy read Xiaohongshu and Douyin? Yes: once connected it reads their public data itself, in three steps.

Updated 2026-12-29

## Connect WorkBuddy with one command

Install Node.js 20 or later, open WorkBuddy once and quit it, then run this in a terminal (on Windows, press Win + R and type cmd):

```bash
npx -y dataxapi connect
```

Check the code in your browser and approve. There is no key to copy, and you can sign up at that step with a free trial. It backs up your config and adds only the DataXAPI entry. Open WorkBuddy again and ask.

To undo, run `npx -y dataxapi connect --undo`

The address WorkBuddy connects to: `https://api.dataxapi.com/mcp`. One address and one header: your API key as a bearer token.

## Call the REST API from Python without MCP

Ask the assistant to save this as search.py. Set DATAXAPI_API_KEY locally and keep your key out of chat. To verify the script’s key for free, send GET /v1/account with the same Bearer token. Check only the HTTP status code (200 means success) and do not print the response body. Running python3 search.py uses the standard library to fetch one page each of WeChat articles, Douyin videos and Xiaohongshu notes in sequence. The three calls cost $0.0600.

```python
import json, os
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

key = os.environ["DATAXAPI_API_KEY"]
paths = ["/v1/wechat/posts/search",
         "/v1/douyin/videos/search",
         "/v1/xiaohongshu/notes/search"]
for path in paths:
    params = {"query": "露营装备"}
    if path == paths[0]:
        params["type"] = "article"
    url = "https://api.dataxapi.com" + path + "?" + urlencode(params)
    try:
        with urlopen(Request(url, headers={"Authorization": "Bearer " + key}), timeout=60) as response:
            items = json.load(response)["data"]["items"]
        print(path, [(p.get("title") or p.get("text"), p.get("url")) for p in items[:1]])
    except HTTPError as error:
        print(path, error.code)
```

Print the first title or caption and link per platform. An empty page prints [] and HTTP errors print a status code. Public content only, with no access to inboxes or private analytics. Extra pages and details are billed separately.

[Check prices.json](https://dataxapi.com/prices.json)

## Set it up

Three steps inside WorkBuddy. Written from the client's own documentation.

1. Open the place MCP servers are added: WorkBuddy: Plugins → MCP servers → Configure MCP, or edit ~/.workbuddy/mcp.json, under mcpServers

2. Fill in the fields: Each as written here. The key is typed into the client and kept by it.

| Field | Value |
| --- | --- |
| Name | dataxapi |
| type | streamableHttp |
| url | https://api.dataxapi.com/mcp |
| headers | Authorization: Bearer, a space, then your API key |

3. Save, then ask it to list the tools: You should get the five below.

- WorkBuddy reads ~/.workbuddy/mcp.json for the user and .workbuddy/mcp.json inside a project. Keep keyed entries in the private user file. Put type, url and headers side by side under mcpServers.dataxapi. Put Authorization inside headers.
- A red indicator calls for checking the URL and header nesting. Verify the active project’s settings too. List tools, then verify access on that connection. For a 401 check the space between Bearer and the key.
- Remove dataxapi from mcpServers in the active file. Leave other projects’ entries intact. Disable the dedicated key in the console if it is no longer needed.

[WorkBuddy configuration locations (Chinese, checked 2026-12-31)](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide)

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

## Tips for WorkBuddy

- **Use a dedicated key.** Create a key named “WorkBuddy” with a daily budget in the console. When the budget is used up, calls stop; nothing else on your account is touched.
- **Let the free tools run without asking.** If WorkBuddy asks before it runs a tool, allow `find`, `describe`, `read_more` and `account`. Leave `call` on “ask” if you want to approve every charge.
- **Answers fit the context.** A DataXAPI answer stops at about 20 KB on an item boundary and says how to read on; `read_more` gets the rest at no charge.
- **Cap what a call may cost.** Ask it to pass `max_price` with every call. A call that could cost more is refused before anything is charged.

## What to know about WorkBuddy

- After saving, the mark beside the server shows whether it connected. If it stays red, try `"type": "http"`.
- Do not commit a file with your key in it to a repository.

### The first call

Ask: “Use DataXAPI to list the latest articles of this WeChat Official Account.” A 401 means the key or its Bearer prefix is wrong.

From WorkBuddy's own documentation, read on 2026-11-04. Menus move: if a step differs, the client's page is right.

- https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide

## If something is off

| What you see | Why | Fix |
| --- | --- | --- |
| WorkBuddy does not list the DataXAPI tools | WorkBuddy was started before the entry was added, or the address is not the one above. | Check the entry, then quit WorkBuddy and start it again. |
| `find` works, `call` says `unauthorized` | The key did not reach the service from WorkBuddy. The two free tools need no key, so they still answer. | Check that the key is where the entry reads it from, and that it starts with `dx_`. Then restart. |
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

Generated from catalog revision 7dca118fb25c8e0c, price book 197. [Page](https://dataxapi.com/integrations/workbuddy/?ref=gh-answers)
