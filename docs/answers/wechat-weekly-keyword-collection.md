# How to have an AI collect one kind of WeChat article every week (offers, jobs, tenders)

From 1 call a keyword a week: wechat.posts.search with the keyword, type=article, published_within=week and sort=latest gives a page of the week's Official Account articles, at $0.02, with title, digest, account name, time and link; wechat_mp.articles.get reads each one in full. DataXAPI reads WeChat Search with 7 endpoints, from $0.02 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which parameters?

`published_within` takes `day`, `week` or `half_year` only: `week` for a weekly run, `day` for a daily one. `type=article` keeps Official Account articles and leaves out Channels videos. `sort=latest` puts the newest first; a page holds about 20, and `page.next_cursor`, passed back as `cursor`, gives the next, each page charged on its own.

Write the keywords as articles would put them, and search a few near ones apart and merge: it finds more than one long sentence, for example 信用卡 满减, 信用卡 立减 and 刷卡 优惠.

## How many calls a week?

5 keywords at 2 pages each are 10 calls of `wechat.posts.search` at $0.02; 30 articles read in full add 30 calls of `wechat_mp.articles.get` at $0.02. A failed call is not charged.

## What does WeChat Search not give?

Search results carry the account's name, not its original ID; to watch a few fixed accounts, `wechat_mp.accounts.articles.list` by original ID is steadier.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Search articles and videos, $0.02 a call
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Search articles and videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.posts.search` returned, recorded on 2026-10-17. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> every Monday, search the week's WeChat articles about 信用卡 满减 and 信用卡 立减, merge them, and list the bank, the offer, its end date and the link

## Read next

- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](skill-feishu-cli-write-base.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-weekly-keyword-collection/
