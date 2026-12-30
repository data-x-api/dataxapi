# What is a WeChat Official Account's original ID (gh_)?

The original ID is the fixed ID of a WeChat Official Account (公众号), starting with gh_, like gh_0123456789ab (made up). It is not the account's name; DataXAPI's account endpoints take it as id, and an article's author.id gives it. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where you see it

In WeChat's own developer documents, the messages an account's server receives name the account in `ToUserName`, described as the developer's WeChat ID, and the examples give it as a `gh_` value. Its owner sees it in the account's admin, under the registration details of the account settings, as a third-party setup guide describes it.

It is not the account's name, which can be the same for several accounts, nor the alias an account can set; an article's `author.username` carries the alias.

## Which endpoints take or return it

`wechat_mp.accounts.get` takes it as `id` and returns the account's name, IP location, number of original articles and its linked WeChat Channels account (`ext.channels_id`). `wechat_mp.accounts.articles.list` takes it as `id` and returns the account's articles, newest first.

Knowing only the name: search with `wechat.posts.search`, which gives no account ID but gives an article's link, then get the article with `wechat_mp.articles.get`; its `author.id` is the original ID.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account profile, $0.02 a call
npx dataxapi call wechat_mp.accounts.get 'id=gh_13c97ab93ce8'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- [WeChat developer documents: receiving messages (ToUserName)](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Receiving_standard_messages.html)
- [WeChat developer documents: mass send results](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Batch_Sends.html)
- Chatalog docs (third-party guide): WeChat setup

## Read next

- [How to have an AI collect one kind of WeChat article every week (offers, jobs, tenders)](wechat-weekly-keyword-collection.md)
- [Is there an API for WeChat Official Account articles?](is-there-an-api-for-wechat-official-account-articles.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](skill-feishu-cli-write-base.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-original-id/
