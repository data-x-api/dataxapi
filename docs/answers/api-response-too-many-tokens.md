# Social media API responses fill the AI's context and burn tokens: what to do

Use an API whose answers are clean, then ask only for the fields you need. What an AI reads through DataXAPI takes 95% fewer tokens than the platform's raw JSON; with view: "compact", a page of 20 Douyin comments is 2,996 tokens. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why does it fill up?

Many data APIs pass the platform's raw JSON on as it is. That is the shape the platform uses for its own screens, with dozens of unused fields on every item. A page of 30 TikTok search results is 919k tokens raw, more than most models' context window: the AI cannot read it all, and cuts it or fails.

## Four things to do

Biggest effect first.

| What | How | Effect |
| --- | --- | --- |
| A clean answer | Read it through DataXAPI's MCP server | That TikTok page comes to 5,767 tokens |
| Core fields only, on a direct call | `view: "compact"` | The JSON comes to 5,963 tokens |
| Name the fields | `fields: ["text", "metrics.likes"]` | Only those come back |
| Fewer items, page by page | `limit` where a list endpoint takes it, `page.next_cursor` for the next | One page in context at a time |

## What is clean about DataXAPI's answers?

Only the fields defined: each endpoint's page lists them one by one, and what the platform sends for its own screens (styling, tracking, the same image in several sizes) is left out.

One set of names on every platform: the author in `author`, likes, comments and plays in `metrics`, the time in `published_at` as ISO 8601 UTC, the next page in `page.next_cursor`. From Douyin to Xiaohongshu, the AI has no new structure to work out.

What the platform does not give is said: `meta.unavailable` lists the fields missing and why, so the AI does not read a missing value as 0.

## How does it work through MCP?

Once connected, the AI can pass `view` and `fields` with `call` itself. An answer too long is cut, and the AI is told; `read_more` reads the rest for free. A result is kept for 24 hours and can be read again by its request ID, in another view, at no charge.

## Where do these figures come from?

How it was counted: one recorded real response a endpoint (the one on its page). The raw JSON is the platform's answer as it came; DataXAPI's JSON is the default answer of a direct API call, `meta` and billing included; what an AI reads is the text the MCP server gives the model (the compact view, its first line included). Counted with GPT-4o's o200k tokenizer on 2026-11-06. A few endpoints that answer with a handful of numbers (read counts, transcripts) come out tens to hundreds of tokens larger, with the common envelope added.

| One call | Items | Platform's raw JSON | DataXAPI JSON | What an AI reads (MCP) | AI reads fewer |
| --- | --- | --- | --- | --- | --- |
| Douyin video search | 7 | 187k | 2,329 | 1,622 | 99% |
| TikTok video search | 30 | 919k | 11k | 5,767 | 99% |
| Weibo search | 9 | 145k | 2,715 | 1,530 | 99% |
| Kuaishou video search | 10 | 100k | 2,248 | 1,521 | 98% |
| Xiaohongshu note search | 15 | 51k | 10k | 3,600 | 93% |
| Douyin video comments | 20 | 23k | 4,403 | 2,978 | 87% |
| Xiaohongshu note details | 1 | 9,619 | 1,442 | 417 | 96% |
| WeChat article text | 1 | 7,198 | 949 | 686 | 90% |
| WeChat Channels video search | 10 | 8,252 | 2,668 | 1,476 | 82% |
| Bilibili video search | 20 | 10k | 4,576 | 3,325 | 67% |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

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

- [How many tokens does a social media API response take in an AI? Every endpoint measured](social-media-api-token-benchmark.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?](bettafish-data-source.md)
- [Product reviews and comments from Chinese social media in bulk](product-reviews-chinese-social-media.md)
- [How do I add a Xiaohongshu or Douyin Skill to my AI?](xiaohongshu-douyin-skill.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/api-response-too-many-tokens/
