# How do I sync WeChat Official Account article data to a Feishu Base?

With 1 “Send HTTP request” step in a Base automation you can call DataXAPI: when a row with an article link is added, read its title, reads and likes and write them back to that row, at $0.02 for the article and $0.02 for its numbers. Feishu says this step is meant for developers, and an article list cannot be split into rows there. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three steps

1. Make a table with an article link field, plus fields for the title, reads and likes. Use the long link, with `__biz`, `mid`, `idx` and `sn` in it: the numbers endpoint takes only that.

2. Add an automation that runs on a new row. Add “Send HTTP request”: method GET, URL `https://api.dataxapi.com/v1/wechat_mp/articles/metrics`, query parameter `url` set to the link field, header `Authorization` set to `Bearer` and your key. Set the response to be read as JSON.

3. Add a step that changes the record, and write `data.item.metrics.views` and `data.item.metrics.likes` to their fields. A second request to `https://api.dataxapi.com/v1/wechat_mp/articles/get` gives `data.item.title` and `data.item.text`. Very high reads may be a lower bound: `approximate` in the answer says so.

## Limits on Feishu's side

As its help centre says on the date below.

| Limit | What it means here |
| --- | --- |
| The URL cannot carry query parameters | Enter `url` as a query parameter, not in the address |
| An array can only be referred to as a whole | An account's article list cannot be split into rows here. Read it in n8n or a script and write it through Feishu's open platform |
| A scheduled automation cannot refer to earlier steps' data | Write-back suits a trigger on a record, not a timer |
| 60 seconds for an answer | After that the result does not come back to the Base; look the call up in the console |
| Monthly runs, counted across the company | They differ by plan, so count your rows first |

## What it comes to

50 articles, each with its title and numbers, are 100 calls at $0.02, $2. A failed call is not charged, and the key is in the automation, so give it a daily limit. These steps follow Feishu's documents as read on the date below; names on its screens may differ.

If your company has aily (豆包工作伙伴) switched on, you can also add `https://api.dataxapi.com/mcp` to an agent as a custom MCP service and ask in words. No Base step is needed.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.articles.metrics` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Likes | 2,235 |
| Comments | 6 |
| Shares | 9,041 |
| Favorites | 97 |
| Recommendations (full) | 605 |
| Reads | ≥ 100,001 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Feishu help: sending an HTTP request from a Base automation](https://www.feishu.cn/hc/zh-CN/articles/410063847664)
- [Feishu help: referring to earlier steps in an automation](https://www.feishu.cn/hc/zh-CN/articles/658874173365)
- [Feishu help: Base automations and their monthly runs](https://www.feishu.cn/hc/zh-CN/articles/665088655709)

## Read next

- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [An Official Account's history is read: how do I then fetch only new articles each day?](wechat-backfill-then-new-articles.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-feishu-base/
