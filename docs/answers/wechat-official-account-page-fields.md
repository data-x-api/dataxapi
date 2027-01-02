# Every figure on a WeChat Official Account article and profile: can an API get it? Field by field

7 Official Account endpoints give the figures of an article page and an account's profile, most at $0.02 a call: title, text, lead or second, cover, digest, byline, the read-more link, the IP location, reads, likes, recommends, shares, saves, comments, featured comments and replies, and the account's IP location, original articles, linked Channels account, profile tabs and owner. The tables below name the field of each. Followers are not published. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 a call |
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get who a WeChat Official Account is registered to, by its original ID: the owner's name, type, registration number, country | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.10 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where are an article page's figures?

The article itself is `wechat_mp.articles.get`, by its link (long, /s/ short, or the whole shared text). Fields under `ext.` need `view=full`.

| On the page | Endpoint and field |
| --- | --- |
| Title, text, published time | `title`, `text`, `published_at` |
| The account's name and original ID | `author.name`, `author.id` |
| Lead or second (its place in the push) | `ext.position` |
| Content form (article, video, pictures…) | `ext.content_type` |
| Cover, digest | `ext.cover_url`, `ext.digest` |
| Byline | `ext.byline` |
| The read-more link | `ext.source_url` |
| Where it was posted from (IP location) | `ext.ip_location`: a province, or a country abroad |

## Where are reads, likes and recommends?

In `wechat_mp.articles.metrics`, by the article's long link, as of the call. Above 100,000 reads the platform shows only “100k+”, and the figure here is that floor.

| On the page | Endpoint and field |
| --- | --- |
| Reads | `metrics.views` |
| Likes | `metrics.likes` |
| Recommends (在看) | `ext.recommends` |
| Shares, saves, comments | `metrics.shares`, `metrics.favorites`, `metrics.comments` |

## Where are the comments?

The endpoint gives the featured comments shown under the article.

| On the page | Endpoint and field |
| --- | --- |
| Featured comments: text, commenter, likes, replies, time | `wechat_mp.articles.comments.list`: `text`, `author`, `metrics.likes`, `metrics.comments`, `published_at` |
| The commenter's IP location, whether pinned | `ext.ip_location`, `ext.is_pinned` |
| The replies to a comment | `wechat_mp.comments.replies.list`: the comment's `id` and the article's link; the first batch only, no next page |

## Where are the profile's figures?

| On the page | Endpoint and field |
| --- | --- |
| Name, IP location, original articles | `wechat_mp.accounts.get`: `name`, `ext.ip_location`, `ext.original_articles` |
| The linked Channels account | `ext.channels_id`, which the Channels endpoints take as it is |
| Whether it is banned | `ext.banned` |
| The Articles, Videos and Pictures tabs | `wechat_mp.accounts.articles.list`: `tab` `articles`, `videos` or `images`, newest first |
| The owner (the company behind it) | `wechat_mp.accounts.owner.get` |

## What cannot be had?

An account's followers are shown only to its owner, and no endpoint gives them; for an estimate, see the answer on Official Account followers. Tips on an article and the comments the author has not featured cannot be had either.

## One article, two calls and a read count with a lower bound

On October 29, 2026, we passed the same long WeChat link to both endpoints. Keep `__biz`, `mid`, `idx` and `sn` intact and request `view=full`. Both responses returned the same article ID. Match on `id` before joining the two rows. The current cost is $0.02 + $0.02 = $0.04 per pair.

For a later engagement check, reuse the long link and call only `wechat_mp.articles.metrics`. A not-found response may carry a charge. Check the published price and the response's `charged` and `amount` fields before retrying.

| Endpoint (UTC) | Fields | What the same article returned |
| --- | --- | --- |
| `wechat_mp.articles.get` 09:45:30 | `title`, `text`, `published_at` | Full text, published October 10 at 09:13:21 UTC |
| Article details | `author.name`, `author.id`, `ext.byline` | Account name and ID present, byline null. Keep the writer separate from the account. |
| Article details | `ext.cover_url`, `ext.markdown` | Cover URL and two inline image references in Markdown. No separate `images` array. |
| `wechat_mp.articles.metrics` 09:44:39 | `metrics.views`, `approximate` | 100001 marked `lower_bound`. Display 100k+ and avoid calculating exact growth above that threshold. |
| Engagement | `metrics.likes`, `ext.recommends`, `metrics.shares` | 2,235 likes, 605 recommends (在看), 9,041 shares |
| Engagement | `metrics.favorites`, `metrics.comments` | 97 saves and 6 comments. Saves may be missing. Leave an unavailable count blank, preserving a reported zero. |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article comments, $0.02 a call
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out result.json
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

For example:

> for these 20 Official Account articles (links), table each one's lead-or-second place, reads, likes, recommends and IP location

## Read next

- [Which APIs get WeChat Official Account data: past articles, full text, reads, comments?](wechat-official-account-data-apis.md)
- [Is there an API for WeChat Official Account articles?](is-there-an-api-for-wechat-official-account-articles.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/answers/wechat-official-account-page-fields/
