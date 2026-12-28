# Which countries are a TikTok account's followers from? Followers by country and language

1 call, 50 followers a page: tiktok.users.followers.list with the account's username, at $0.002 a page, gives each follower's country or region (ext.region) and language (ext.language), newest followers first; tens of pages counted by country give the followers' spread. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the accounts following a TikTok user, by handle, 50 a page, newest followers first: handle, name, bio, follower | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How many pages?

50 a page, so 2,000 followers are 40 pages and 40 calls at $0.002. A big account's followers cannot all be read; a few thousand of the newest make a sample of where recent followers come from. Pass `page.next_cursor` back as `cursor`; a failed call is not charged.

## What else comes with them?

Each follower also has a username, name, bio, followers, following, posts and likes, which show how many of them are creators with an audience of their own.

When comparing creators, look at where their followers are alongside follower counts, recent plays and engagement: [TikTok creators' followers and video stats in bulk](tiktok-creators-followers-video-stats-bulk.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok user followers, $0.002 a call
npx dataxapi call tiktok.users.followers.list 'username=nasa'

# TikTok user followers: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.users.followers.list 'username=nasa' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `tiktok.users.followers.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Name | Followers | Posts | Following |
| --- | --- | --- | --- |
| P… | 2 | 0 | 14 |
| A… | 33 | 0 | 167 |
| L… | 1,868 | 149 | 377 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> take the newest 2,000 followers of this TikTok account (username), count them by country and language, and list the top 10 countries

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-follower-countries/
