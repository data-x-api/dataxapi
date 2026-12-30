# wewe-rss has stopped working: what now?

First look at the account's state in wewe-rss: 失效 means the WeRead login lapsed and needs a new scan. But its repository was archived on 2026-05-11, so no fix is coming from it. To stop tending it, read the same accounts with a data API: no WeRead account and no scan, at $0.02 an account each time you check. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where it usually breaks

Three places, going by its README and its issues.

| What you see | What it means | What to do |
| --- | --- | --- |
| The account shows `失效` | The WeRead login lapsed. Users have reported it often in issue 458 | Scan to log in again |
| The account shows `今日小黑屋` | The README says the account is restricted for the day | Wait a day, and add accounts less often |
| Nothing updates and subscribing fails | Some requests go through the forwarding service at `PLATFORM_URL`, by default `weread.111965.xyz`. It answered 502 when we opened it on the date below, once | Check that address from your server first |

## Moving off it

wewe-rss itself is free; what it costs is a server and the upkeep. With DataXAPI, 30 accounts checked once a day are 30 × 30 = 900 calls at $0.02, $18 a month. Checked twice a day, which is wewe-rss's default schedule, $36.

You take the title, link, digest and time from each page and write them into your feed as before, so your reader does not change. wewe-rss's full-text output maps to `wechat_mp.articles.get`, at $0.02 an article.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

- wewe-rss's README
- wewe-rss issue 458: the login lapses often
- wewe-rss issue 463: is it still updated?

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wewe-rss-not-working/
