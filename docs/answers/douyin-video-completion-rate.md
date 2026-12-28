# Douyin video completion rate and plays: Xingtu's video report by API

Call douyin.xingtu.videos.get with the video's ID or link, at $0.004 a call: it returns Xingtu's report on the video, with plays, completion rate, interaction rate, likes, comments, shares, saves and length. Only for videos Xingtu covers, mostly its creators'. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 a call |
| Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes | [`douyin.xingtu.creators.videos.list`](../apis/douyin/xingtu/creators/videos/list.md) | $0.004 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

The completion and interaction rates are in the full view: ask with `view: "full"`.

| Field | What it is |
| --- | --- |
| `metrics.views` | Plays |
| `ext.finish_rate` | Completion rate: the share of plays watched to the end, 0 to 1 |
| `ext.interaction_rate` | Interaction rate: interactions over plays, 0 to 1 |
| `metrics.likes` and the rest | Likes, comments, shares, saves |
| `author.followers` | The author's followers |

## Which videos does it cover?

Only videos Xingtu covers have a report, mostly those of its creators (the ones who take brand deals); a video it does not cover is answered as not found. For an ordinary video's likes and comments use `douyin.videos.get`, and for its plays `douyin.videos.metrics`.

## How does it help before a campaign?

When choosing a creator, list their recent videos with `douyin.xingtu.creators.videos.list`, then get each one's completion rate: it tells better than likes whether the content holds people. Once connected, say “get the completion and interaction rates of this creator's last 10 videos and average them”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu video report: plays and completion rate, $0.004 a call
npx dataxapi call douyin.xingtu.videos.get 'id=7667629259711844858'

# Douyin Xingtu creator video performance, $0.004 a call
npx dataxapi call douyin.xingtu.creators.videos.list 'id=6763236383382306828'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# Douyin Xingtu creator video performance: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.videos.list 'id=6763236383382306828' --pages 5 --max-spend 0.02 --out result.json
```

## What comes back

What `douyin.xingtu.videos.get` returned, recorded on 2026-11-06. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 植物园萌宠开心农场… |
| Author | 植… |
| Likes | 186 |
| Comments | 2 |
| Shares | 366 |
| Views | 45,902 |
| Posted (UTC) | 2026-07-28 17:17 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I export all of a Douyin creator's video data?](export-douyin-creator-videos.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [Every figure on a Douyin Xingtu creator page: can an API get it? Field by field](douyin-xingtu-creator-page-fields.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-video-completion-rate/
