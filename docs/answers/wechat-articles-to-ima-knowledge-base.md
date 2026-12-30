# How do I send WeChat Official Account articles to an ima knowledge base automatically?

10 accounts checked once a day come to $6 a month: read each account's new article links with wechat_mp.accounts.articles.list, at $0.02 a check, and hand them to import_urls in ima's own Skill, which takes 1 to 10 links at a time. By hand, ima imports articles one by one from inside WeChat. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What ima offers

By hand: a guide in ima.copilot's channel says to open the article in WeChat, tap “…” at the top right, choose “更多打开方式”, then the “ima 知识库” mini program.

Automatically: ima's agent page gives a Client ID and an API Key and lists importing into a knowledge base among the Skill's functions. The knowledge-base part of the ima-skills package on Tencent's SkillHub (v1.1.10 when we read it) has `import_urls` for web pages and WeChat articles, with `knowledge_base_id`, `folder_id` (the knowledge base's ID for its top level) and `urls`, 1 to 10 of them. ima's limits and any charge of its own are as ima states them.

## Four steps

1. Make the list. Find each account's original ID with `wechat.accounts.search` and keep it in a file: 10 accounts at $0.02 each is $0.20, once.

2. Get ima's key from its agent page, and keep it out of anything you share.

3. Check on a schedule. Call `wechat_mp.accounts.articles.list` for each account and compare each item's `id` with what you stored. New ones are what to import.

4. Import. Send the new items' `url` to `import_urls`, 10 at a time. Its answer has a `ret_code` for each link: keep those that did not go through for the next round.

Try a few articles first. Or put both on one AI client: install ima's Skill, connect DataXAPI, and say “Every morning take the new articles of these accounts and import their links into my 行业研究 knowledge base.”

## Keeping the words yourself

`wechat_mp.articles.get` gives the title and the text without markup, at $0.02 an article. It suits you if you want to summarise or filter first, or keep a copy of your own. ima's Skill can also write a note (`import_doc`) and add it to a knowledge base (`add_knowledge` with `media_type=11`).

| A month, 10 accounts once a day | Calls | Comes to |
| --- | --- | --- |
| Links only | 300 × $0.02 | $6 |
| With the text of 60 new articles | + 60 × $0.02 | $7.20 |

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

- [ima: agent setup and API key](https://ima.qq.com/agent-interface)
- Tencent SkillHub: ima-skills
- [ima.copilot's channel: importing into a knowledge base](https://pd.qq.com/g/tengxunima/post/B_b0d7636899cb07001441152186774738700X60)

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- [How do I connect WeChat Official Account data to Dify? (MCP)](wechat-official-account-dify.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-articles-to-ima-knowledge-base/
