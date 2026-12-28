# How to find Kuaishou creators: by followers, verified or live now, by gender

1 call, 20 accounts a page: kuaishou.users.search with a keyword, sort=most_followers, filter=verified for verified accounts or filter=live for those live now, and gender, at $0.02 a page; kuaishou.users.get then gives the IP location and whether the profile has a Kuaishou shop. DataXAPI reads Kuaishou with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Kuaishou accounts by terms, a page at a time, with only verified accounts or only those live now, by gender, or ordered by followers | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 a call |
| Get a Kuaishou user's profile by user ID: name, handle, bio, follower, following and post counts, total likes, verification | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 a call |
| Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 a call; $0.002 with sort=popular |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which values do the parameters take?

Each account has its user ID, name, Kuaishou ID, bio, followers and whether verified.

| Parameter | Values |
| --- | --- |
| `sort` | `relevance`, `most_followers`, `fewest_followers` |
| `filter` | `verified`, `live`; none for any |
| `gender` | `female`, `male` (as the profile says) |

## What to check after?

`kuaishou.users.get` (full view) gives the verification label, IP location, gender, whether the profile has a Kuaishou shop (`ext.has_shop`) and total likes, at $0.02; `kuaishou.users.videos.list` with `sort=popular` shows their most popular videos with plays and interactions.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou user search, $0.02 a call
npx dataxapi call kuaishou.users.search 'query=人民日报'

# Kuaishou user profile, $0.02 a call
npx dataxapi call kuaishou.users.get 'id=917792206'

# Kuaishou user videos, $0.02 a call; $0.002 with sort=popular
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# Kuaishou user search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.users.search 'query=人民日报' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `kuaishou.users.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Name | Followers |
| --- | --- |
| 人… | 69,664,016 |
| 人… | 45,145,098 |
| 中… | 8,177,363 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search Kuaishou for 农产品 accounts, verified only, 40 by most followers; mark which have a shop and list each one's 3 most popular videos' plays

## Read next

- [Kuaishou data API: videos, users and comments](kuaishou-data-apis.md)
- [How to find Kuaishou video and user ids](kuaishou-video-user-id.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](kuaishou-photo-set-vs-video.md)
- [Kuaishou MCP server for Claude and Cursor](kuaishou-mcp.md)
- [How to read the IP location of accounts and comments in bulk: 28 endpoints on 8 platforms](ip-location-by-platform.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kuaishou-find-creators/
