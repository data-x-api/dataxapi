# What is sec_uid on Douyin, and how is it different from uid and the Douyin ID?

sec_uid is the long ID starting with MS4wLjABAAAA in a Douyin profile link, which DataXAPI's account endpoints take. uid is the account's numeric ID, which the trend-index (巨量算数) endpoints take. The Douyin ID (抖音号) is the handle the user picks and can change. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a Douyin creator's core figures from the platform's own index tool, by the account's numeric ID: new likes | [`douyin.index.creators.metrics`](../apis/douyin/index/creators/metrics.md) | $0.002 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three IDs of one account

A profile's web link is `https://www.douyin.com/user/<sec_uid>`. As public open-source tools describe it, `sec_uid` is the stable key of an author, and the Douyin ID, the field `unique_id`, is never used as a key because users can change it.

| ID | Looks like (made up) | In DataXAPI |
| --- | --- | --- |
| `sec_uid` | `MS4wLjABAAAAexampleexampleexample` | `id` of `douyin.users.get` and `douyin.users.videos.list`; returned as the account's `id` |
| `uid` | A string of digits | `id` of `douyin.index.creators.metrics` and `douyin.users.history`; `ext.uid` of a Xingtu creator |
| Douyin ID (抖音号) | Letters and digits the user picks | Returned as `username`; not taken as an input |

## How to go from one to another

With a profile link, give it to `douyin.users.get` as `url`: the answer's `id` is the `sec_uid`, and `username` is the Douyin ID. Where the user has picked none, `username` is the number Douyin assigned.

For a creator on Xingtu, `douyin.xingtu.creators.get` with one Xingtu creator ID returns all three: `account_id` is the `sec_uid`, `username` the Douyin ID, and `ext.uid` the numeric ID, in the full view. The Xingtu creator ID itself is a fourth number, not the Douyin account's.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin trend-index creator core metrics, $0.002 a call
npx dataxapi call douyin.index.creators.metrics 'id=66598046050'

# Douyin user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out result.json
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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- MediaCrawler (open-source project): reading a Douyin profile link
- Douyin_TikTok_Download_API (open-source project): FAQ and glossary

## Read next

- [How do I use AI to audit and review an account?](ai-account-audit-and-review.md)
- [Does a Douyin account have a shop showcase, sell live, or carry a business badge?](douyin-account-showcase-live-selling.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](douyin-comment-ip-location-stats.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-sec-uid/
