# Where are a Douyin video's commenters? Exporting and counting comment IP locations

1 page of 20 a call at $0.002: douyin.videos.comments.list with the video's ID or link and view=full gives each comment's ext.ip_location (a province, a country abroad). Page through and count by province for where the commenters are; replies, from douyin.comments.replies.list, carry it too. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 a call |
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How many calls?

A page holds at most 20, so 1,000 comments are about 50 pages and 50 calls at $0.002. A popular video's comments run long; the first few pages make a sample. Pass `page.next_cursor` back as `cursor`; a failed call is not charged.

## Is the IP location down to the city?

No: the platform shows provinces, and countries abroad; a comment without one has null, best counted apart. An account's own location is `ext.ip_location` of `douyin.users.get`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin comment replies, $0.002 a call
npx dataxapi call douyin.comments.replies.list 'id=7655660369926603557' 'post_id=7655283400210664719'

# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.comments.list` returned, recorded on 2026-10-16. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> take the first 500 comments of this Douyin video (link) with their replies, count commenters by province, and list the top 10 provinces with what each says most

## Read next

- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Does a Douyin account have a shop showcase, sell live, or carry a business badge?](douyin-account-showcase-live-selling.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-comment-ip-location-stats/
