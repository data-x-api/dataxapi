# How do I save WeChat Official Account articles to Obsidian automatically?

1 article is $0.02: read its title and text with wechat_mp.articles.get, write them to a .md file in your vault's folder, and Obsidian picks it up by itself. 10 accounts checked once a day, with 60 new articles a month, come to $7.20 a month. The text comes without images or headings. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why no plugin is needed

Obsidian's help says it stores notes as Markdown plain text files in a vault, that a vault is a folder on your local file system, and that it refreshes the vault automatically to keep up with changes made outside it. So any script or AI client that can write a file to that folder can add a note. Its sync, through Obsidian Sync, iCloud, Dropbox, Git and others, then carries it like any other note.

## Which field goes where

`text` is the article without its markup, so what lands in the file is plain words in a Markdown file, not the laid-out article: no images, no headings, no bold. Keep the link at the top, to get back to the original.

| In the note | From the answer |
| --- | --- |
| File name and first heading | `title`, without the characters file names cannot hold |
| The link at the top | `url` |
| Date and account | `published_at`, `author.name` |
| The body | `text` |

## Running it every day

Find each account's original ID once with `wechat.accounts.search`. Then, on a schedule, call `wechat_mp.accounts.articles.list` for each account, about 10 articles a page, and compare each item's `id` with those you stored. For each new one, pass its `url` to `wechat_mp.articles.get` and write the file. cron or launchd can run it, on a machine that can reach the vault's folder.

Or tell an AI client that has DataXAPI connected and can write files: “Every morning take the new articles of these accounts, and save each one as Markdown in ~/Notes/WeChat, named by date and title, with the original link at the top.” Keep it out of the `.obsidian` folder, which holds the vault's settings.

| A month, 10 accounts once a day | Calls | Comes to |
| --- | --- | --- |
| Checking for new articles | 300 × $0.02 | $6 |
| The text of 60 new articles | 60 × $0.02 | $1.20 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- [Obsidian Help: how Obsidian stores data](https://help.obsidian.md/data-storage)

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- [How do I connect WeChat Official Account data to Dify? (MCP)](wechat-official-account-dify.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-articles-to-obsidian/
