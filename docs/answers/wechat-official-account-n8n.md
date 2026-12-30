# How do I collect WeChat Official Account articles in n8n?

Two ways. For a fixed schedule, an HTTP Request node calls DataXAPI's article list, at $0.02 an account each time. To let an AI decide what to read, an MCP Client Tool node connects to https://api.dataxapi.com/mcp. 10 accounts checked once a day come to $6 a month, with no WeChat account and no scan. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Fastest: import the template

Download [the workflow file](https://dataxapi.com/templates/n8n-wechat-articles.json), and in n8n choose Import from File on a new workflow. Replace the `id` in the HTTP Request node with the account's original ID, then create a Bearer Auth credential holding your key alone. It runs every day at 9 and gives one item per article.

## On a schedule: HTTP Request

1. Schedule Trigger: when to run.

2. HTTP Request: method GET, URL `https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list`. Turn on Send Query Parameters with `id` set to the account's original ID. Under Authentication choose the generic credential type, then Bearer Auth, and enter your key alone as the token.

3. Split Out: Field to Split Out is `data.items`. Each item then has `id`, `title`, `url` and `published_at`. Compare `id` with what you stored to keep the new ones.

4. For the full text, another HTTP Request: `https://api.dataxapi.com/v1/wechat_mp/articles/get` with `url` set to `{{ $json.url }}`, at $0.02 an article. Only know an account's name? `wechat.accounts.search` finds the original ID, once.

## Letting an AI choose: MCP Client Tool

Attach an MCP Client Tool node to an AI Agent node. Endpoint is `https://api.dataxapi.com/mcp`, Server Transport is HTTP Streamable, Authentication is Bearer Auth, and the token is your key alone. Then ask from a chat trigger: “Use DataXAPI to list this account's latest articles and summarise them.” You also pay for the model.

## What it comes to

10 accounts once a day are 300 calls at $0.02, $6. Full text for 60 new articles adds $1.20, so $7.20. A failed call is not charged. Give this key a daily limit in the console. These steps follow n8n's documents as read on the date below; its screens may differ in your version.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.accounts.articles.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Article link (masked) | Author | Posted (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [n8n: HTTP Request node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
- [n8n: HTTP Request credentials (Bearer auth)](https://docs.n8n.io/integrations/builtin/credentials/httprequest/)
- [n8n: Schedule Trigger node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/)
- [n8n: Split Out node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitout/)
- [n8n: MCP Client Tool node](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/)

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-n8n/
