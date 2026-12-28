# How do I use AI to audit and review an account?

1 Douyin account comes to about $0.026 a review: douyin.users.get for its profile, douyin.users.videos.list for its latest 20 or so videos, douyin.users.history for how its numbers moved over 7 or 30 days, and douyin.videos.metrics for the plays of 10 videos. On Xiaohongshu, xiaohongshu.users.notes.list is $0.02 a page. The endpoints give the figures; your AI reads them and you check its reasoning. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each one gives

Links can be pasted as they are where an endpoint takes `url`: the Douyin and Xiaohongshu ones below do, except `douyin.users.history`.

| Endpoint | What it gives | Each |
| --- | --- | --- |
| `douyin.users.get` | Followers, following, posts. `view=full` adds `ext.likes` and `ext.uid` | $0.002 |
| `douyin.users.videos.list` | About 20 videos a page, newest first: caption, time, likes, comments, shares, saves. No plays | $0.002 |
| `douyin.videos.metrics` | One video's plays and likes as of now | $0.002 |
| `douyin.users.history` | Over 7 or 30 days (`window`): `gained`, the change against the period before (`change`), and `totals`. One period's sum, not day by day | $0.002 |
| `xiaohongshu.users.get` | Followers, following, notes. `view=full` adds `ext.likes` and `ext.favorites` | $0.02 |
| `xiaohongshu.users.notes.list` | About 20 notes a page: title, first 100 characters, likes, saves, comments, shares, whether pinned. No reads | $0.02 |

## What to watch in an account's history

It takes the account's numeric ID, which is `ext.uid` from `douyin.users.get` with `view=full`. It is not the Douyin handle, though a handle is often digits too. When we tried, accounts over 30,000 followers worked.

`ids` takes up to 5 accounts for $0.002 a call, which suits your account beside 4 peers. If a batch fails, asking one at a time shows which account it was.

## What to say to your AI

With DataXAPI connected: “Review this Douyin account. Get its profile, its history over 30 days, its latest page of videos, and the plays of the latest 10. Make a table of date, caption, plays, likes, comments, shares and saves. Then say which videos beat the account's median and what they share, and whether posting and follower gain rose or fell against the period before. Use the figures, and say where a figure is missing.”

Without an AI writing the calls: `dataxapi run account-audit platform=douyin account=ACCOUNT_ID --out audit.csv` writes one table, a row for each video with the account's own figures beside it. It is 2 calls, $0.004, and `account` is the ID starting with `MS4w`. On Xiaohongshu it is the 24-character user ID, and 2 calls are $0.04.

| You see | It may mean (our suggestion, not a rule) |
| --- | --- |
| `change.followers` down and `change.posts` down | Fewer posts may be the first thing to look at |
| `change.posts` up and `change.likes` down | More posts, each doing less |
| A few videos far above the median | Compare what they have in common with the rest |

## What it comes to, and what to know

Numbers are as they stand when read, so read again next week and compare. The endpoints read public data.

| Job | Calls | Comes to |
| --- | --- | --- |
| One Douyin account, once a week for a month | 52 × $0.002 | $0.104 |
| Your Douyin account beside 4 peers | 5 × $0.002 + 5 × $0.002 + 1 × $0.002 | $0.022 |
| One Xiaohongshu account, 5 pages of notes: about 100 | 1 × $0.02 + 5 × $0.02 | $0.12 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin creator engagement and follower trends, $0.002 a call
npx dataxapi call douyin.users.history 'id=66598046050'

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

## Read next

- [How can my AI watch competitors each week without an annual plan?](track-competitors-with-ai-pay-per-lookup.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- [How do I export all of a Douyin creator's video data?](export-douyin-creator-videos.md)
- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](mediacrawler-alternative.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/ai-account-audit-and-review/
