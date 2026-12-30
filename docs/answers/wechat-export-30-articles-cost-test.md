# Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took

Measured on 2026-12-02: exporting the latest 30 articles of the Official Account "36氪" (36Kr) with titles, links, reads, likes and shares took 32 calls and was charged $0.64, one call at a time, in 3 min 15 s. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What was run

Three steps, one endpoint each. No QR code to scan, no cookie, and no Official Account of your own.

| Step | Endpoint | Calls | What came back |
| --- | --- | --- | --- |
| 1. Find the account by name | `wechat.accounts.search` | 1 | The account's ID, for the next step |
| 2. List its articles | `wechat_mp.accounts.articles.list` | 1 | One page gave 41 articles; the newest 30 were kept |
| 3. Reads, likes and shares of each | `wechat_mp.articles.metrics` | 30 | Reads, likes, shares, saves and comments |

## The bill

Titles and links alone are the first two steps: $0.04. For each article's full text, add one call of `wechat_mp.articles.get` per article, $0.02 each. A failed call is not charged, and every answer says what that call cost.

| Endpoint | Calls | Each | Charged |
| --- | --- | --- | --- |
| `wechat.accounts.search` | 1 | $0.02 | $0.02 |
| `wechat_mp.accounts.articles.list` | 1 | $0.02 | $0.02 |
| `wechat_mp.articles.metrics` | 30 | $0.02 | $0.60 |
| **Total** | **32** |  | **$0.64** |

## How long it took

One call at a time, 3 min 15 s from the first call to the last answer. Reading one article's figures took 5.5 s at the median, 3.5 s at the fastest and 9.7 s at the slowest.

## What came back

The newest article read as below. The figures are those of the moment it was read, not a history: this one was read about 24 minutes after it went out, and its reads kept rising. To see a trend, read it again later.

No code, one article: sign in and paste its long link into the [WeChat article read count lookup](https://dataxapi.com/tools/wechat-article-reads/?ref=gh-answers).

No code, an account's latest 10 articles with each one's reads: type its name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers), no sign-in.

| Article | Out (Beijing) | Reads | Likes | Shares | Saves | Comments |
| --- | --- | --- | --- | --- | --- | --- |
| 字节剪映系换帅：支颖出任负责人，张楠卸任丨36氪独家 | 2026-12-02 16:47 | 14631 | 22 | 380 | 24 | 7 |

## Every call

32 calls, $0.64 charged, the same as the account's balance before and after. The request is the first 8 characters of each answer's `request_id`.

| Time (Beijing) | Endpoint | Items | Charged | Took (s) | Request |
| --- | --- | --- | --- | --- | --- |
| 17:10:51 | `accounts.search` | 6 | $0.02 | 10.7 | `8138065d` |
| 17:11:04 | `accounts.articles.list` | 41 | $0.02 | 7.6 | `4336956a` |
| 17:11:11 | `articles.metrics` | 1 | $0.02 | 5.2 | `d47f38ab` |
| 17:11:16 | `articles.metrics` | 1 | $0.02 | 9.0 | `37fb66af` |
| 17:11:25 | `articles.metrics` | 1 | $0.02 | 3.5 | `cdd9dcdb` |
| 17:11:29 | `articles.metrics` | 1 | $0.02 | 4.2 | `c8962465` |
| 17:11:33 | `articles.metrics` | 1 | $0.02 | 4.4 | `a27f7560` |
| 17:11:37 | `articles.metrics` | 1 | $0.02 | 4.8 | `7f3cdf1a` |
| 17:11:42 | `articles.metrics` | 1 | $0.02 | 5.0 | `890d93ff` |
| 17:11:47 | `articles.metrics` | 1 | $0.02 | 5.8 | `d9ab0f8a` |
| 17:11:53 | `articles.metrics` | 1 | $0.02 | 8.7 | `78923413` |
| 17:12:02 | `articles.metrics` | 1 | $0.02 | 4.5 | `88262922` |
| 17:12:06 | `articles.metrics` | 1 | $0.02 | 6.7 | `4dcc245c` |
| 17:12:13 | `articles.metrics` | 1 | $0.02 | 6.5 | `84e5938d` |
| 17:12:19 | `articles.metrics` | 1 | $0.02 | 7.3 | `bbb72f2a` |
| 17:12:27 | `articles.metrics` | 1 | $0.02 | 6.3 | `ba4308f0` |
| 17:12:33 | `articles.metrics` | 1 | $0.02 | 4.3 | `eea2755c` |
| 17:12:37 | `articles.metrics` | 1 | $0.02 | 7.0 | `8cda3990` |
| 17:12:44 | `articles.metrics` | 1 | $0.02 | 5.4 | `f00336e3` |
| 17:12:50 | `articles.metrics` | 1 | $0.02 | 6.1 | `55f42e22` |
| 17:12:56 | `articles.metrics` | 1 | $0.02 | 4.6 | `4115acec` |
| 17:13:00 | `articles.metrics` | 1 | $0.02 | 5.5 | `a48bd4bd` |
| 17:13:06 | `articles.metrics` | 1 | $0.02 | 9.7 | `4b2ea7ce` |
| 17:13:16 | `articles.metrics` | 1 | $0.02 | 5.5 | `970b72e7` |
| 17:13:21 | `articles.metrics` | 1 | $0.02 | 5.6 | `5f63a4e4` |
| 17:13:27 | `articles.metrics` | 1 | $0.02 | 6.2 | `d54b1266` |
| 17:13:33 | `articles.metrics` | 1 | $0.02 | 4.5 | `ee924ed9` |
| 17:13:37 | `articles.metrics` | 1 | $0.02 | 7.4 | `9e8fdcc9` |
| 17:13:45 | `articles.metrics` | 1 | $0.02 | 7.2 | `42ca0528` |
| 17:13:52 | `articles.metrics` | 1 | $0.02 | 4.0 | `6f35cf8d` |
| 17:13:56 | `articles.metrics` | 1 | $0.02 | 4.0 | `e232dcdf` |
| 17:14:00 | `articles.metrics` | 1 | $0.02 | 6.4 | `5aaf77f9` |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/wechat_mp/articles/metrics" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

## Read next

- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-export-30-articles-cost-test/
