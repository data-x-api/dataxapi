# How do I watch dozens of WeChat Official Accounts and push updates to Feishu?

On a schedule, read one page of each account's article list, keep the ones you have not seen, and post them to a Feishu group's custom bot. 50 accounts checked twice a day come to $14 a week at $0.02 a call; once a day, $7. No WeChat account or scan to log in. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Four steps

1. Make the list. Find each account's original ID with `wechat.accounts.search`, once, and keep it in a file: 50 accounts at $0.02 each is $1.

2. Make the bot. In the Feishu group: Settings, group bots, Add Bot, Custom Bot; copy the webhook address and keep it private, since anyone holding it can post.

3. Check on a schedule. Call `wechat_mp.accounts.articles.list` for each account, and compare each item's `id` with what you stored. New ones are the updates.

4. Post. Send a POST to the webhook with `{"msg_type":"text","content":{"text":"…"}}`. Feishu allows 100 requests a minute and 5 a second per bot, and a body of up to 20 KB, and it advises against sending exactly on the hour or half hour.

## With your AI client, or with a script

With an AI client that runs scheduled tasks and has DataXAPI connected: put the list and the webhook in a file, and ask it to do steps 3 and 4 and summarise each article. It writes less code and can summarise, and you also pay for the model. With a script on cron or any scheduler: it costs only the calls, and you write about a screen of code. Either way, give that key a daily limit.

## What a week comes to

Each account check is one call at $0.02. Whole text is $0.02 an article if you want it: 100 new articles add $2. A failed call is not charged.

| Accounts | Checks | Calls a week | A week |
| --- | --- | --- | --- |
| 30 | Once a day | 210 | $4.20 |
| 50 | Once a day | 350 | $7 |
| 50 | Twice a day | 700 | $14 |

## Rather not build it? Use a ready-made tool

Our open-source [social-media-monitor](https://github.com/data-x-api/social-media-monitor) does the four steps above. Send the text below to an AI assistant on your computer, such as Claude Code or Codex: it installs the tool and writes the list. You put your own key and the Feishu bot's address in the `.env` file. The first run records what each account has already published; from the second on, the report lists only what is new and is posted to Feishu, WeCom or DingTalk. The report is written in Chinese.

**Set the caps first.** By default a run stops at $0.50 and a month at $10. 50 accounts once a day are $1.00 a run and $30.00 over 30 days, so raise both; the first run also looks up each account's ID once, $0.02 each.

**Identify each account by a link to any of its articles.** On December 24, 2026 the name 喜茶 matched another account of exactly that name; the tea brand's own is called heytea喜茶. From a name alone, the tool lists the candidates with their company and description whenever it cannot be sure. For an account that matters most, add `[重点]` after its line: its new articles come first, and each gets its read count once, 24 hours after publishing, for $0.02.

The same list can hold WeChat keywords, and accounts and keywords on Xiaohongshu and Douyin.

Send this to your AI assistant: 

```text
Download https://github.com/data-x-api/social-media-monitor
to my home folder and read its README. Then write watchlist.txt for me:
under [公众号 账号], one line per account: [a link to any article of each account].
Raise 每次最多花 to 2.5 and 每月最多花 to 35 (US dollars, the caps per run and per month).
Run python3 monitor.py plan and tell me the most this run can cost.
Once I agree, run python3 monitor.py run.
It takes a few minutes. If it is cut off, run it again exactly as it was; do not add --again.
Afterwards, read me the accounts it recognised so that I can check them.
```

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

- [Feishu: custom bots](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)

## Read next

- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)
- [How do I connect WeChat Official Account data to Dify? (MCP)](wechat-official-account-dify.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/monitor-wechat-accounts-feishu/
