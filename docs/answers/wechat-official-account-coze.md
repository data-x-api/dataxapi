# How do I connect WeChat Official Account data to Coze (扣子)?

On coze.cn's developer platform, make a plugin of the type MCP with the address https://api.dataxapi.com/mcp and your key in a header, publish it, and add it to an agent or a workflow. Finding an account, listing its articles and reading 3 of them comes to $0.10 at $0.02 a call, and the model is paid for apart. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Making the plugin

扣子 is now called TRAE 轻量版, and 扣子编程 is TRAE 编程轻量版. Sign in to TRAE 编程轻量版, choose 回到旧版 at the top right of its home page, then a workspace: Library (资源库), +Resource (+资源), Plugin (插件), and choose MCP as its type. Then fill these in.

| Field | Value |
| --- | --- |
| 插件 URL | `https://api.dataxapi.com/mcp` |
| 授权方式 | Service, then Service token / API key |
| 位置 | Header |
| Parameter name | `Authorization` |
| Service token / API key | `Bearer`, a space, and your key |

## Using it

After saving, run the `find` tool in the plugin's test run, which costs nothing, then publish. Only a published plugin can be added to an agent or a workflow. Then ask in its chat: “Use DataXAPI to find this Official Account, list its latest articles and summarise 3 of them.”

The plugin has one key, used by everyone who uses the plugin. Keep it to yourself, do not publish it to a store, and give the key a daily limit. coze.com's documents list no MCP plugin type; this is for coze.cn.

## What it comes to

That question is one `wechat.accounts.search` at $0.02, one `wechat_mp.accounts.articles.list` at $0.02 and three `wechat_mp.articles.get` at $0.02, $0.10. 100 such questions are $10. The agent decides how many calls to make, so its bill can differ; a failed call is not charged. These steps follow 扣子's documents as read on the date below; its screens may differ.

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

- [扣子: making a plugin from an MCP service](https://docs.coze.cn/guides_create_a_plugin_based_on_mcp)

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Dify? (MCP)](wechat-official-account-dify.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-coze/
