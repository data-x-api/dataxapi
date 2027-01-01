# WeChat Official Account data APIs: how to choose

Scraping WeChat yourself means keeping WeChat accounts signed in, getting past bans and fixing the parser after each change; a data API takes one key. DataXAPI reads at call time, so today's articles and their reads are there now. RedFox's public endpoints update the next day (T+1), and WeChat's official API covers only your own account. DataXAPI's endpoints here are from $0.02 a call, and a failed call is not charged; what others do was checked on 2026-10-29, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three questions and four routes

Before choosing, ask three things: can it read accounts you do not run; does it give reads; how fresh is the data. The table goes by these three.

| Route | Accounts you do not run | Reads | Freshness |
| --- | --- | --- | --- |
| WeChat's official API | No: only with your own or an authorised account's credentials | Yes, article read data up to yesterday | `end_date` cannot be later than yesterday |
| Your own scraper (Sogou WeChat search, packet capture) | Yes | By packet capture, signed in to your own WeChat | Parameters expire in about 4 hours; the project says it cannot be real time |
| RedFox (红狐) | Yes | Yes | Marked T+1: not real time, today's update holds yesterday's data; articles go back only to 2026-04-01 |
| DataXAPI | Yes | Yes, as it stands at the call | Read at call time; each response has `meta.fetched_at` |

## How DataXAPI differs

Calls by link, ID or keyword are fetched at call time, and every response carries `meta.fetched_at`, the moment it was fetched. Above 100,000 reads WeChat shows only “10万+”; the count then comes as 100001, marked a lower bound in `approximate`.

No WeChat account or cookie of yours is used. The key goes in the `Authorization: Bearer` header.

Official Accounts, Channels and WeChat Search share one key and one JSON shape with Douyin, Xiaohongshu and the rest. The remote MCP server is `https://api.dataxapi.com/mcp`; ChatGPT and Claude connectors sign in with OAuth, with no key typed. `llms.txt`, `openapi.json`, `prices.json` and a `.md` version of each page are public.

## When to use DataXAPI

To read accounts you do not run, to get the figures as they stand now, to have Douyin, Xiaohongshu or overseas platforms with one key, or to use it in an AI client through MCP: DataXAPI.

## How to switch to DataXAPI

**An account's article list**: wechat_mp.accounts.articles.list, with the original ID starting `gh_` as `id`. Knowing only the name, look the account up by name with wechat.accounts.search and take the `id` it returns, mostly starting `gh_`. For the next page pass `page.next_cursor` back as `cursor`, within the hour.

**Reads, likes, wows**: wechat_mp.articles.metrics, with the long link (`__biz`, `mid`, `idx`, `sn`) as `url`; the article list gives long links. `metrics.views` is reads, `metrics.likes` is likes, and with `view=full`, `ext.recommends` is recommends (once 在看, “wow”).

**Text, comments, search**: the text from wechat_mp.articles.get, which takes the long link or the short `/s/` one; featured comments from wechat_mp.articles.comments.list; WeChat Search from wechat.posts.search, with the terms as `query` and optionally `sort` and `published_within`.

## Questions

**Can I get reads for an account I do not run?** Not from the official API: it takes only your own or an authorised account's credentials. DataXAPI can, by article link.

**An article was deleted: does looking it up cost anything?** Technical failures are not charged. If the article is not found, check its link and public visibility. Check the receipt to see whether you were charged.

**Do I have to bind my own WeChat?** Only for packet capture. The official API wants the account's AppID and AppSecret; DataXAPI wants only its key.

**And Channels, WeChat Search and other platforms?** DataXAPI has 10+ Channels endpoints and 7 for WeChat Search, on the same key as Douyin and Xiaohongshu; eight services across the platforms: [Best Chinese social media data APIs](best-chinese-social-media-data-apis.md).

## Can you replace a dashboard just to track 10 Official Accounts?

List what you actually use in Chanmama, Qiangua or Newrank. For an update log, save the 10 account IDs and call `wechat_mp.accounts.articles.list` once per account each workday. Over 22 workdays that is 10 × 22 = 220 calls at $0.02 each, or $4.40. Account lookup, extra pages, article text and read counts are separate.

Deduplicate by article URL. If Monday’s first page does not reach a saved article, follow `page.next_cursor` until a known entry or the end. This replaces the update log alone. It does not reproduce rankings or estimates. See [DataXAPI prices](https://dataxapi.com/prices.json).

| Approach | Use case | Check first |
| --- | --- | --- |
| Official platform API | Audit your own posts | Check each grant. It does not open a competitor’s admin panel. |
| Self-hosted scraper or login-based MCP | Keep an existing internal export | Who fills weekend gaps if a session expires? |
| Annual dashboard plan | Share historical rankings and analysis | Does the plan export individual article links? |
| DataXAPI pay per call (no platform login) | Save public titles, dates and links in your sheet | Schedule it yourself. Lists omit read counts. |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [WeChat docs: getting the access token](https://developers.weixin.qq.com/doc/service/api/base/api_getaccesstoken.html)
- [WeChat docs: the list of published articles](https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.html)
- [WeChat docs: article read data](https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticlesummary.html)
- WechatSogou on GitHub (Sogou WeChat search)
- wechat_articles_spider on GitHub (packet capture)
- RedFox pricing
- RedFox enterprise
- RedFox Official Account endpoints
- RedFox Official Account article list endpoint

## Read next

- [Is there an API for WeChat Official Account articles?](../answers/is-there-an-api-for-wechat-official-account-articles.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](../answers/how-to-collect-wechat-official-account-data.md)
- [Every figure on a WeChat Official Account article and profile: can an API get it? Field by field](../answers/wechat-official-account-page-fields.md)
- [How do I export a WeChat Official Account's past articles in bulk?](../answers/export-wechat-history-articles.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](../answers/let-your-ai-read-wechat.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/compare/wechat-official-account-data-apis/
