# Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more

Search public posts by a keyword, with author, engagement and time: DataXAPI has 15 such endpoints on 15 platforms, from $0.001 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to follow brand mentions, find topics and watch competitors.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Bilibili | [Bilibili video search](../apis/bilibili/videos/search.md) | `bilibili.videos.search` | $0.002 a call |
| Douyin | [Douyin video search](../apis/douyin/videos/search.md) | `douyin.videos.search` | $0.02 a call |
| Kuaishou | [Kuaishou video search](../apis/kuaishou/videos/search.md) | `kuaishou.videos.search` | $0.02 a call |
| LinkedIn | [LinkedIn post search](../apis/linkedin/posts/search.md) | `linkedin.posts.search` | $0.002 a call |
| Threads | [Threads post search](../apis/threads/posts/search.md) | `threads.posts.search` | $0.002 a call |
| TikTok | [TikTok video search](../apis/tiktok/videos/search.md) | `tiktok.videos.search` | $0.002 a call |
| Weibo | [Weibo realtime search](../apis/weibo/posts/search.md) | `weibo.posts.search` | $0.002 a call |
| X (Twitter) | [X post search](../apis/x/posts/search.md) | `x.posts.search` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu note search](../apis/xiaohongshu/notes/search.md) | `xiaohongshu.notes.search` | $0.02 a call |
| YouTube | [YouTube video search](../apis/youtube/videos/search.md) | `youtube.videos.search` | $0.001 a call |
| WeChat Channels | [WeChat Channels video search](../apis/wechat_channels/videos/search.md) | `wechat_channels.videos.search` | $0.02 a call |
| WeChat Search | [WeChat Search articles and videos](../apis/wechat/posts/search.md) | `wechat.posts.search` | $0.02 a call |
| Reddit | [Reddit post search](../apis/reddit/posts/search.md) | `reddit.posts.search` | $0.002 a call |
| Zhihu | [Zhihu content search](../apis/zhihu/posts/search.md) | `zhihu.posts.search` | $0.002 a call |
| Pinterest | [Pinterest pin search](../apis/pinterest/pins/search.md) | `pinterest.pins.search` | $0.002 a call |

## What each one returns

- **Bilibili video search**: Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length.
- **Douyin video search**: Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption, author with follower count, engagement counts.
- **Kuaishou video search**: Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption, author, play and engagement counts, time posted, whether it is a video or a photo set, and a video's length.
- **LinkedIn post search**: Find public LinkedIn posts by search terms: text, author, time, reaction count, comment count.
- **Threads post search**: Find Threads posts by search terms: text, author, time, likes, replies, reposts.
- **TikTok video search**: Search TikTok videos by keyword, 30 a page.
- **Weibo realtime search**: Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments, reposts, video plays, pictures, topics.
- **X post search**: Find X posts by search terms, most popular or newest first.
- **Xiaohongshu note search**: Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens.
- **YouTube video search**: Find YouTube videos by search terms, by relevance or by views, within a time window: title, channel, views, length.
- **WeChat Channels video search**: Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted: description, the account's name and avatar, time published, likes and saves, length, cover.
- **WeChat Search articles and videos**: Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed, each saying in type whether it is an article or a video.
- **Reddit post search**: Get a page of Reddit posts matching a search, by relevance, newest or top score, optionally within a period.
- **Zhihu content search**: Get a page of Zhihu answers and articles matching a search.
- **Pinterest pin search**: Find Pinterest pins by search terms: title, description, picture, who pinned it and when, the page it points to.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# YouTube video search, $0.001 a call
npx dataxapi call youtube.videos.search 'query=meteor shower'

# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# X post search, $0.002 a call
npx dataxapi call x.posts.search 'query=weather forecast'

# YouTube video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call youtube.videos.search 'query=meteor shower' --pages 5 --max-spend 0.005 --out result.json
```

## What comes back

What `youtube.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Views |
| --- | --- | --- |
| Fall Asleep To The ENTIRE Story… | M… | 1,840 |
| To the Moon and Back: The Journe… | L… | 2,187,512 |
| … - Artemis (Lyric Vide… | A… | 2,400,497 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
