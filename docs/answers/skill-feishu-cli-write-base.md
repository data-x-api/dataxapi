# How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?

Up to 200 rows go into a Feishu Base in one write. Give your agent two Skills: DataXAPI's to read the articles, at $0.02 an account each time, and the official Feishu CLI's to write them with lark-cli base +record-batch-create. It needs no server, and no WeChat account or scan. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Set it up once

1. Connect DataXAPI: paste “Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.”

2. Install the WeChat Skill: “Install the DataXAPI skill dataxapi-wechat-mp from https://dataxapi.com/skills/dataxapi-wechat-mp.zip.”

3. Install the Feishu CLI and its Skills, then sign in: `npx @larksuite/cli@latest install`, `npx skills add larksuite/cli -y -g`, `lark-cli config init`, `lark-cli auth login --recommend`.

## What to say to it

“Use DataXAPI to list the latest articles of this WeChat Official Account, then use lark-cli to write the title, link and publish time of each into this Base: <the Base's link>. Skip links already in the table.”

It turns the link into a `base_token` and `table_id` with `lark-cli base +url-resolve`, then writes with `--json '{"create_records":[{"标题":"…","链接":"…"}]}' --as user`. The field names must match your table's columns.

The Feishu CLI's own notes: up to 200 rows a batch; write to one table one batch at a time, since parallel writes can fail with `1254291`; large rows can go in a file with `--json @file.json`.

## What it comes to

10 accounts once a day are 300 calls at $0.02, $6 a month. A failed call is not charged. The Feishu CLI is open source; what your agent's model costs is apart.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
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

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- Feishu CLI (larksuite/cli)
- Feishu CLI: its Base Skill

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/skill-feishu-cli-write-base/
