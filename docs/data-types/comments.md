# Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more

Read the comments under a post, then the replies under a comment: DataXAPI has 25 such endpoints on 14 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to export comments for word-of-mouth analysis, find what users complain about, and see where commenters are.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Douyin | [Douyin comment replies](../apis/douyin/comments/replies/list.md) | `douyin.comments.replies.list` | $0.002 a call |
| Douyin | [Douyin video comments](../apis/douyin/videos/comments/list.md) | `douyin.videos.comments.list` | $0.002 a call |
| Bilibili | [Bilibili comment replies](../apis/bilibili/comments/replies/list.md) | `bilibili.comments.replies.list` | $0.002 a call |
| Bilibili | [Bilibili video comments](../apis/bilibili/videos/comments/list.md) | `bilibili.videos.comments.list` | $0.002 a call |
| Kuaishou | [Kuaishou comment replies](../apis/kuaishou/comments/replies/list.md) | `kuaishou.comments.replies.list` | $0.002 a call |
| Kuaishou | [Kuaishou video comments](../apis/kuaishou/videos/comments/list.md) | `kuaishou.videos.comments.list` | $0.002 a call |
| Instagram | [Instagram comment replies](../apis/instagram/comments/replies/list.md) | `instagram.comments.replies.list` | $0.002 a call |
| Instagram | [Instagram post comments](../apis/instagram/posts/comments/list.md) | `instagram.posts.comments.list` | $0.002 a call |
| TikTok | [TikTok comment replies](../apis/tiktok/comments/replies/list.md) | `tiktok.comments.replies.list` | $0.002 a call |
| TikTok | [TikTok video comments](../apis/tiktok/videos/comments/list.md) | `tiktok.videos.comments.list` | $0.002 a call |
| Weibo | [Weibo comment replies](../apis/weibo/comments/replies/list.md) | `weibo.comments.replies.list` | $0.002 a call |
| Weibo | [Weibo post comments](../apis/weibo/posts/comments/list.md) | `weibo.posts.comments.list` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu comment replies](../apis/xiaohongshu/comments/replies/list.md) | `xiaohongshu.comments.replies.list` | $0.02 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md) | `xiaohongshu.notes.comments.list` | $0.02 a call |
| YouTube | [YouTube comment replies](../apis/youtube/comments/replies/list.md) | `youtube.comments.replies.list` | $0.002 a call |
| YouTube | [YouTube video comments](../apis/youtube/videos/comments/list.md) | `youtube.videos.comments.list` | $0.002 a call |
| WeChat Channels | [WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md) | `wechat_channels.videos.comments.list` | $0.02 a call |
| WeChat Channels | [WeChat Channels comment replies](../apis/wechat_channels/comments/replies/list.md) | `wechat_channels.comments.replies.list` | $0.015 a call |
| WeChat Official Accounts | [WeChat Official Account article comments](../apis/wechat_mp/articles/comments/list.md) | `wechat_mp.articles.comments.list` | $0.02 a call |
| WeChat Official Accounts | [WeChat Official Account comment replies](../apis/wechat_mp/comments/replies/list.md) | `wechat_mp.comments.replies.list` | $0.02 a call |
| Zhihu | [Zhihu answer comments](../apis/zhihu/answers/comments/list.md) | `zhihu.answers.comments.list` | $0.002 a call |
| Zhihu | [Zhihu comment replies](../apis/zhihu/comments/replies/list.md) | `zhihu.comments.replies.list` | $0.002 a call |
| Facebook | [Facebook post comments](../apis/facebook/posts/comments/list.md) | `facebook.posts.comments.list` | $0.002 a call |
| X (Twitter) | [X post replies](../apis/x/posts/replies/list.md) | `x.posts.replies.list` | $0.002 a call |
| Reddit | [Reddit post comments](../apis/reddit/posts/comments/list.md) | `reddit.posts.comments.list` | $0.002 a call |

## What each one returns

- **Douyin comment replies**: Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted.
- **Bilibili comment replies**: Get a page of replies to a Bilibili comment, by the comment's ID and its video's BV number: text, replier, likes, what it answers, time posted.
- **Bilibili video comments**: Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count, time posted.
- **Douyin video comments**: Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted.
- **Kuaishou comment replies**: Get a page of the replies under a Kuaishou comment, by the comment's ID and its video's ID: text, replier, likes, time posted, IP location.
- **Kuaishou video comments**: Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location.
- **Facebook post comments**: Get a page of the comments on a Facebook post or reel by the post's ID: text, commenter, reactions, reply count, time posted.
- **Instagram comment replies**: Get a page of the replies to an Instagram comment, by the comment's ID and its post's shortcode: text, replier, time posted.
- **Instagram post comments**: Get a page of comments on an Instagram post or reel by shortcode or link, about 15 a page, newest first: text, commenter, likes, time posted.
- **TikTok comment replies**: Get a page of the replies to a TikTok comment, by the comment's ID and its video's ID, 20 a page: text, replier, likes, time posted, which reply it answers.
- **TikTok video comments**: Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted.
- **Weibo comment replies**: Get a page of replies to a Weibo comment by comment ID: text, replier, likes, what it answers, time posted, IP location.
- **Weibo post comments**: Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location.
- **X post replies**: Get a page of the replies under an X post by its ID, in the platform's order of relevance.
- **Xiaohongshu comment replies**: Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted, which comment it answers.
- **Xiaohongshu note comments**: Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count, time posted.
- **YouTube comment replies**: Get a page of the replies to a YouTube comment, by the replies token the comment list gives: text, replier, likes.
- **YouTube video comments**: Get a page of comments on a YouTube video by ID or link, top or newest first: text, commenter, likes, reply count, and the token that gets a comment's replies.
- **WeChat Channels video comments**: Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location.
- **WeChat Official Account article comments**: Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted, IP location, whether it is pinned.
- **WeChat Official Account comment replies**: Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes, time posted, IP location, which reply each answers.
- **WeChat Channels comment replies**: Get a page of the replies under a comment on a WeChat Channels video, by the comment's and the video's IDs: text, replier, likes, time posted, IP location, which reply each answers.
- **Reddit post comments**: Get a page of comments on a Reddit post by ID or link: text, commenter, score, reply count, time posted, with the first levels of replies.
- **Zhihu answer comments**: Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location.
- **Zhihu comment replies**: Get a page of the replies under a top-level Zhihu comment: text, replier, likes, which comment each answers.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# YouTube video comments, $0.002 a call
npx dataxapi call youtube.videos.comments.list 'id=dQw4w9WgXcQ'

# TikTok video comments, $0.002 a call
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# X post replies, $0.002 a call
npx dataxapi call x.posts.replies.list 'id=2108198226532708497'

# YouTube video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call youtube.videos.comments.list 'id=dQw4w9WgXcQ' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `youtube.videos.comments.list` returned, recorded on 2026-10-25. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies |
| --- | --- | --- | --- |
| Ok let’s be honest here Rick rol… | @… | 427,000 | 735 |
| I Rick rolled my entire French c… | @… | 105,000 | 638 |
| Let’s put the meme aside, this i… | @… | 220,000 | 597 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
