# How do I export TikTok comments to CSV?

Run dataxapi run comments platform=tiktok id=VIDEO_ID pages=10 --out comments.csv. It takes up to 500 comments at 50 a page, as a CSV of comment ID, text, commenter, likes, replies and time, and comes to $0.02 at $0.002 a page. No TikTok account of yours is used. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 a call |
| Get a page of the replies to a TikTok comment, by the comment's ID and its video's ID, 20 a page: text, replier, likes, time posted | [`tiktok.comments.replies.list`](../apis/tiktok/comments/replies/list.md) | $0.002 a call |
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## More than 500, or many videos

One Skill run takes up to 10 pages. Past that, `dataxapi call tiktok.videos.comments.list url=VIDEO_LINK --pages 20 --max-spend 0.04 --out comments.json` takes about 1,000 comments for $0.04, as JSON, which a few lines of code or your AI turn into CSV. For a seller's research, 20 videos × 2 pages are 40 calls: $0.08 for about 2,000 comments.

Replies are separate, through `tiktok.comments.replies.list`, at $0.002 for 20. To find the videos, use `tiktok.videos.search` or `tiktok.users.videos.list`. To go from the table to complaints, ask your AI to group them, with how many times each comes up. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video comments, $0.002 a call
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok comment replies, $0.002 a call
npx dataxapi call tiktok.comments.replies.list 'id=7666131725864813319' 'post_id=7665840565958872333'

# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `tiktok.videos.comments.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| Let's go to Andromeda lol.😅… | D… | 1,430 | 37 | 2026-10-08 14:20 |
| but sure lets say that space is… | l… | 297 | 13 | 2026-10-08 18:38 |
| Can’t believe this stuff is maki… | T… | 875 | 4 | 2026-10-08 13:28 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Can ChatGPT read TikTok?](can-chatgpt-read-tiktok.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to look up TikTok creators' followers and video stats in bulk: followers, likes and recent views](tiktok-creators-followers-video-stats-bulk.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-tiktok-comments-csv/
