# Can ChatGPT read TikTok?

It can once DataXAPI is connected: add DataXAPI's MCP server to ChatGPT as a connector, and ChatGPT can search TikTok, read a video's counts and transcript, and go through its comments. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 a call |
| Get what is said in a TikTok video by ID or link: the whole text and timed segments | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 a call |
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Connecting ChatGPT

In ChatGPT, open Settings → Apps & Connectors, turn on developer mode under Advanced, and create a connector with DataXAPI's MCP address and OAuth as its authentication. ChatGPT then sends you to DataXAPI to sign in: choose which key it gets and its spending limit, and approve. No key is typed into ChatGPT.

## Other AI clients

Claude takes the same address as a custom connector. For Claude Code, Cursor and Codex, `dataxapi setup` writes the entry for you; n8n and Cherry Studio take the address and your key by hand.

## What it can do with TikTok

The server has five tools: find an endpoint, describe it, call it, read the rest of a long answer, and check your account. Ask in plain words, such as “get the comments under this TikTok video and sum up the complaints”, and the AI picks the endpoint and calls it.

Each call is charged to your balance like any other, and only public data is read.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok video comments, $0.002 a call
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok video transcript, $0.002 a call
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# TikTok video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `tiktok.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I export TikTok comments to CSV?](export-tiktok-comments-csv.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to look up TikTok creators' followers and video stats in bulk: followers, likes and recent views](tiktok-creators-followers-video-stats-bulk.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/can-chatgpt-read-tiktok/
