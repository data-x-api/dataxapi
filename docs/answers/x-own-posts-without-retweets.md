# How to get only an X account's own posts, without retweets

1 call a page: x.users.posts.list with the username, tab=posts by default, gives the profile's Posts tab at $0.002 a page; its retweets are marked by ext.is_retweet, and leaving them out leaves the account's own posts. tab=replies gives only the account's own replies, tab=media its posts with media. DataXAPI reads X (Twitter) with 20+ endpoints, from $0.0003 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the posts on an X user's profile by handle, newest first | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How is a retweet told?

`ext.is_retweet` true is a retweet, with the original's ID in `ext.retweeted_id` and its author's in `ext.retweeted_author_id`. A quote is not a retweet but the account's own post; quote counts are in `ext.quotes`.

## How is the Replies tab different?

`tab=replies` gives only the replies the account wrote; the posts of others they answer are not there, and each reply's `parent_id` names the one it answers. About 20 a page; pass `page.next_cursor` back as `cursor`. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X user posts, $0.002 a call
npx dataxapi call x.users.posts.list 'username=NASA'

# X user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call x.users.posts.list 'username=NASA' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `x.users.posts.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| RT… | B… | 0 | 0 | 4 | 2025-11-19 11:31 |
| RT… | B… | 0 | 0 | 11 | 2024-05-01 16:05 |
| RT… | B… | 0 | 0 | 10 | 2024-04-22 18:38 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get these 10 X accounts' (usernames) own posts of the last two weeks, without retweets, and list each one's 3 best by engagement

## Read next

- [Watching X (Twitter) accounts, and the official API costs too much: what now?](watch-x-accounts-official-api-too-expensive.md)
- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](x-twitter-api-alternatives-price-per-1000-tweets.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/x-own-posts-without-retweets/
