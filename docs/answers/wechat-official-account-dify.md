# How do I connect WeChat Official Account data to Dify? (MCP)

2 ways: add https://api.dataxapi.com/mcp under Integrations, Tools, MCP in Dify with your key in a header, so an Agent can read accounts, or call the article list from a workflow's HTTP Request node at $0.02 an account. Finding an account, listing its articles and reading 3 of them comes to $0.10, and the model is paid for apart. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## With an Agent: MCP

1. Go to Integrations, Tools, MCP and add an MCP server. Dify takes servers with HTTP transport, which this is. URL is `https://api.dataxapi.com/mcp`, Name is `DataXAPI`, Server Identifier is `dataxapi`. Under Advanced Options, Custom Headers, set `Authorization` to `Bearer` and your key.

2. Make an Agent app, or an Agent node in a workflow, and pick the DataXAPI tools. Then ask: “Use DataXAPI to find this Official Account, list its latest articles and summarise 3 of them.”

Keep the identifier once it is set: Dify's apps refer to the server by it, and changing it stops the tools in those apps. Custom headers came in Dify 1.9.0, so a self-hosted Dify older than that lacks this field. Whoever in the workspace uses this server spends this key, so give it a daily limit.

## In a fixed workflow: HTTP Request node

1. Add an HTTP Request node: GET `https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list`, with the parameter `id` set to the account's original ID. For authorization choose API Key, then Bearer, and enter your key.

2. The articles are in `data.items` of the response body, each with `id`, `title`, `url` and `published_at`. Compare `id` with what you stored to keep the new ones.

3. For the full text, another node: GET `https://api.dataxapi.com/v1/wechat_mp/articles/get` with `url` set to the article's link, at $0.02 an article. Only know an account's name? `wechat.accounts.search` finds the original ID, once.

## What it comes to

That question is one `wechat.accounts.search` at $0.02, one `wechat_mp.accounts.articles.list` at $0.02 and three `wechat_mp.articles.get` at $0.02, $0.10. 100 such questions are $10. In the fixed workflow, 5 accounts once a day are 150 calls a month, $3. An Agent decides how many calls to make, so its bill can differ; a failed call is not charged. These steps follow Dify's documents as read on 2026-11-04; its screens may differ in your version.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.accounts.search` returned, recorded on 2026-11-02. The figures and dates are real; names and text are masked:

| Name | Original ID (id) | Original articles |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Dify: tools and MCP](https://docs.dify.ai/en/cloud/use-dify/workspace/tools)
- [Dify: HTTP Request node](https://docs.dify.ai/en/cloud/use-dify/nodes/http-request)
- Dify 1.9.0 release notes: MCP server headers

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-dify/
