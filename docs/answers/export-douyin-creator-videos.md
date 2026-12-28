# How do I export all of a Douyin creator's video data?

Page through douyin.users.videos.list with the account's link, then turn the result into a table. At about 20 videos a page and $0.002 a page, 1,000 videos come to $0.10, with captions, likes, comments, shares, saves and time. Plays are not in that list: reading them for all 1,000 adds $2. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes | [`douyin.xingtu.creators.videos.list`](../apis/douyin/xingtu/creators/videos/list.md) | $0.004 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How to do it

On the command line: `dataxapi call douyin.users.videos.list url=ACCOUNT_LINK --pages 50 --max-spend 0.1 --out videos.json`. Web links, phone share links and v.douyin.com short links all work. Or tell your AI: “Get all this account's videos as a spreadsheet, one video a row.” In code, pass `page.next_cursor` back as `cursor` until `page.has_more` is false, within the hour a cursor is good for.

## What 1,000 videos come to

A failed call is not charged.

| You want | Calls | Comes to |
| --- | --- | --- |
| Captions, likes, comments, shares, saves, time | 50 pages × $0.002 | $0.10 |
| Plays too | + 1,000 × $0.002 | $2.10 |
| Plays, completion and engagement rates, if the creator is on Xingtu | 50 pages × $0.004 | $0.20 on its own |

## Good to know

Xingtu's list takes the Xingtu creator ID, not the Douyin account's: find it with `douyin.xingtu.creators.search`, at $0.004. The numbers are as they stand when read, so to see growth, read them again later and compare.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Douyin user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.users.videos.list` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁能拒绝深夜失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 9,137 | 822 | 2,501 | 2026-10-28 13:00 |
| 在如此极寒的天气下，居住在这样的庇护所中生存一晚，你愿意… | 荒… | 21,391 | 3,387 | 3,403 | 2026-10-26 13:30 |
| 谁能拒绝晚上失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 15,242 | 5,902 | 3,202 | 2026-10-25 13:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Douyin video completion rate and plays: Xingtu's video report by API](douyin-video-completion-rate.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [How do I use AI to audit and review an account?](ai-account-audit-and-review.md)
- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-douyin-creator-videos/
