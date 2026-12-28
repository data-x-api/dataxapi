# What are aweme_id and modal_id on Douyin, and what is a v.douyin.com link?

aweme_id is a Douyin post's ID, a long string of digits. modal_id is the same ID in a web address when a video opens over a feed, a search or a profile. A v.douyin.com link is the app's short link. DataXAPI's video endpoints take the ID as id, or any of these links as url. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each one is

A post's own page is `https://www.douyin.com/video/<aweme_id>`, or `/note/<aweme_id>` for an image post. As public open-source tools describe it, the ID is 19 digits and is to be kept as text, since it is beyond the integers JavaScript holds exactly. Made up, it looks like `1234567890123456789`.

When the website opens a video over the feed, a search or an account's page, the address keeps that page and adds `?modal_id=<aweme_id>`, as public open-source tools describe it and as DataXAPI has recorded.

What the app's share button copies is a share text with `https://v.douyin.com/<code>/` in it. The code is not the ID; opening the link shows which video or profile it leads to.

## What DataXAPI takes

`douyin.videos.get`, `douyin.videos.comments.list` and `douyin.videos.metrics` take the ID as `id`. As `url` they take, pasted as it is: the `/video/` or `/note/` link, a link with `modal_id`, the page a share opens on a phone (m.douyin.com or iesdouyin.com), a v.douyin.com link, or a whole share text with one of these in it.

A v.douyin.com link is opened once to see which video it leads to. A link that names two different posts, a post's page with another opened over it, is not taken.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# Douyin video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 女孩平移灯光扫过模型，那些身影也似“活”了过来……网友：不知不觉… |
| Author | 央… |
| Likes | 171,024 |
| Comments | 111 |
| Shares | 6,934 |
| Posted (UTC) | 2026-10-10 07:37 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- Douyin_TikTok_Download_API (open-source project): FAQ and glossary
- MediaCrawler (open-source project): Douyin link forms

## Read next

- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [Douyin video completion rate and plays: Xingtu's video report by API](douyin-video-completion-rate.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- [How do I export all of a Douyin creator's video data?](export-douyin-creator-videos.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-aweme-id-modal-id/
