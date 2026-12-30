# Which company is behind a WeChat Official Account? Owner, verification and registration date

1 call: wechat_mp.accounts.owner.get with the account's original ID, at $0.10, gives the owner's name and type (company, government, media, individual…), its registration number such as the unified social credit code, its country or region, the verification and its date, and when the account was registered. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get who a WeChat Official Account is registered to, by its original ID: the owner's name, type, registration number, country | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.10 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Only the owner's name?

Both endpoints that find accounts by name give the owner's name, `ext.owner_name`: `wechat.accounts.search`, at $0.02, shows in one search whose each of several like-named accounts is. For the registration number and the dates, use `wechat_mp.accounts.owner.get`.

## Which fields come back?

| Field | What it is |
| --- | --- |
| `name`, `type` | The owner's name; its type: company, government, media, individual, other |
| `registration_id` | The registration number (unified social credit code, business licence or organisation code); null where none is given |
| `country` | The owner's country or region |
| `verification`, `verification_type`, `verified_at` | Verified, unverified or expired; the kind; the date |
| `account_created_at` | When the account was registered |
| `authorized_services` | The third-party service providers the account has authorised (company names) |

## And a batch of accounts?

One call an account. With names, get the original IDs from `wechat.accounts.search`; with article links, the article's `author.id` from `wechat_mp.articles.get` is the original ID. 100 accounts are 100 calls of `wechat_mp.accounts.owner.get` at $0.10 each; a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account owner, $0.10 a call
npx dataxapi call wechat_mp.accounts.owner.get 'id=gh_3707d9541c3f'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.accounts.search` returned, recorded on 2026-11-02. The figures and dates are real; names and text are masked:

| Name | Original ID (id) | Original articles |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 30 Official Accounts (names), find each one's owner, verification and registration date, and mark the accounts with the same owner

## Read next

- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](wechat-articles-to-ima-knowledge-base.md)
- [How do I save WeChat Official Account articles to Obsidian automatically?](wechat-articles-to-obsidian.md)
- [How do I connect WeChat Official Account data to Coze (扣子)?](wechat-official-account-coze.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-owner/
