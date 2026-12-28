# How do I convert a Douyin sec_uid to a uid, and back?

1 call does it: give douyin.users.get the sec_uid as id and add view=full, and ext.uid in the answer is the numeric uid, at $0.002. A profile link works as url too. Going back from a uid takes 2 calls, and works where douyin.users.history has data for that account. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 a call |
| Get a Douyin creator's core figures from the platform's own index tool, by the account's numeric ID: new likes | [`douyin.index.creators.metrics`](../apis/douyin/index/creators/metrics.md) | $0.002 a call |
| Search Douyin accounts by terms, a page at a time: account ID, display name, avatar, follower count, post count, total likes | [`douyin.users.search`](../apis/douyin/users/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## From a sec_uid to a uid

Call `https://api.dataxapi.com/v1/douyin/users/get` with `id` set to the `sec_uid` and `view=full`. The uid is at `data.item.ext.uid`, which needs `view=full`: without it there is no `ext`. Do not take `username` for it: that is the Douyin handle (抖音号), and it is often digits too.

## From a uid back to a sec_uid

`douyin.users.history` with `id` set to the uid answers with `url`, the account's profile link. Pass that link to `douyin.users.get` as `url`, and `data.item.id` is the `sec_uid`. That is $0.002 and $0.002, $0.004 in all. When tried, accounts over thirty thousand followers worked.

## Which endpoint wants which

They are two IDs of one account, and an endpoint refuses the other kind.

| ID | Looks like | Taken by |
| --- | --- | --- |
| `sec_uid` | A long string starting with `MS4w` | `douyin.users.get` and `douyin.users.videos.list`, as `id`. `douyin.users.search` gives it from a name |
| `uid` | A string of digits | `douyin.users.history` and `douyin.index.creators.metrics`, as `id` |

## What a batch comes to

The uid for 200 accounts is 200 calls at $0.002, $0.40. Their 7-day history adds 200 at $0.002, $0.40, so $0.80. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin creator engagement and follower trends, $0.002 a call
npx dataxapi call douyin.users.history 'id=66598046050'

# Douyin trend-index creator core metrics, $0.002 a call
npx dataxapi call douyin.index.creators.metrics 'id=66598046050'
```

## What comes back

What `douyin.users.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Name | 衡… |
| Followers | 4,022 |
| Posts | 1,094 |
| Following | 115 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I use AI to audit and review an account?](ai-account-audit-and-review.md)
- [Does a Douyin account have a shop showcase, sell live, or carry a business badge?](douyin-account-showcase-live-selling.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](douyin-comment-ip-location-stats.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-sec-uid-to-uid/
