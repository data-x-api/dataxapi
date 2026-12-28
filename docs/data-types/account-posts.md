# Everything an account posted: account post list APIs for each platform

Give an account and page through what it posted, newest first: DataXAPI has 19 such endpoints on 17 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to export all the work of an account and follow competitors every day.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Zhihu | [Zhihu user answers](../apis/zhihu/users/answers/list.md) | `zhihu.users.answers.list` | $0.002 a call |
| Zhihu | [Zhihu user articles](../apis/zhihu/users/articles/list.md) | `zhihu.users.articles.list` | $0.002 a call |
| Zhihu | [Zhihu user pins](../apis/zhihu/users/pins/list.md) | `zhihu.users.pins.list` | $0.002 a call |
| Bilibili | [Bilibili user videos](../apis/bilibili/users/videos/list.md) | `bilibili.users.videos.list` | $0.002 a call |
| Douyin | [Douyin user videos](../apis/douyin/users/videos/list.md) | `douyin.users.videos.list` | $0.002 a call |
| Kuaishou | [Kuaishou user videos](../apis/kuaishou/users/videos/list.md) | `kuaishou.users.videos.list` | $0.02 a call; $0.002 with sort=popular |
| Telegram | [Telegram channel messages](../apis/telegram/channels/messages/list.md) | `telegram.channels.messages.list` | $0.002 a call |
| Facebook | [Facebook page posts](../apis/facebook/pages/posts/list.md) | `facebook.pages.posts.list` | $0.002 a call |
| LinkedIn | [LinkedIn company posts](../apis/linkedin/companies/posts/list.md) | `linkedin.companies.posts.list` | $0.002 a call |
| Threads | [Threads user posts](../apis/threads/users/posts/list.md) | `threads.users.posts.list` | $0.002 a call |
| Instagram | [Instagram user posts](../apis/instagram/users/posts/list.md) | `instagram.users.posts.list` | $0.002 a call |
| TikTok | [TikTok user videos](../apis/tiktok/users/videos/list.md) | `tiktok.users.videos.list` | $0.002 a call |
| Weibo | [Weibo user posts](../apis/weibo/users/posts/list.md) | `weibo.users.posts.list` | $0.002 a call |
| X (Twitter) | [X user posts](../apis/x/users/posts/list.md) | `x.users.posts.list` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md) | `xiaohongshu.users.notes.list` | $0.02 a call |
| YouTube | [YouTube channel videos](../apis/youtube/channels/videos/list.md) | `youtube.channels.videos.list` | $0.002 a call |
| WeChat Channels | [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) | `wechat_channels.users.videos.list` | $0.02 a call |
| WeChat Official Accounts | [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) | `wechat_mp.accounts.articles.list` | $0.02 a call |
| Reddit | [Reddit user posts](../apis/reddit/users/posts/list.md) | `reddit.users.posts.list` | $0.002 a call |

## What each one returns

- **Bilibili user videos**: Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published.
- **Douyin user videos**: Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted.
- **Kuaishou user videos**: Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted.
- **Telegram channel messages**: Get a page of a public Telegram channel's messages by its handle, newest first: text, time posted, views, images.
- **Facebook page posts**: Get a page of the posts a Facebook page published, by page ID, handle or link: text, time, reaction count, comment count, images.
- **LinkedIn company posts**: Get the latest posts a LinkedIn company page shows publicly (up to 10), by handle or link: ID, link, text, time.
- **Threads user posts**: Get a Threads user's latest posts by handle: text, time, likes, replies, reposts, images.
- **Instagram user posts**: Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted, image and video addresses, and the other authors of a collab post.
- **TikTok user videos**: Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address.
- **Weibo user posts**: Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first: text (a long post is cut short here), likes, comments, reposts, video plays, pictures, topics, IP location, whether pinned.
- **X user posts**: Get a page of the posts on an X user's profile by handle, newest first.
- **Xiaohongshu user notes**: Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned.
- **YouTube channel videos**: Get a page of a YouTube channel's videos or Shorts by channel ID or handle, newest or most viewed first: title, description, time published, views, likes, length.
- **WeChat Channels account videos**: Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes, comments, forwards, saves, length.
- **WeChat Official Account articles**: Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published.
- **Reddit user posts**: Get a page of the posts a Reddit user has made, newest first.
- **Zhihu user answers**: Get a page of the answers a Zhihu user has written, newest first.
- **Zhihu user articles**: Get a page of the column articles a Zhihu user has written, newest first.
- **Zhihu user pins**: Get a page of the pins (short posts) a Zhihu user has posted, newest first: text, pictures, time posted, likes, comments, saves, reposts.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# YouTube channel videos, $0.002 a call
npx dataxapi call youtube.channels.videos.list 'id=UC_x5XG1OV2P6uZZ5FSM9Ttw'

# TikTok user videos, $0.002 a call
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# X user posts, $0.002 a call
npx dataxapi call x.users.posts.list 'username=NASA'

# YouTube channel videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call youtube.channels.videos.list 'id=UC_x5XG1OV2P6uZZ5FSM9Ttw' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `youtube.channels.videos.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Views | Posted (UTC) |
| --- | --- | --- | --- | --- |
| NASA's SpaceX Crew-13 Mission (O… | N… | 1,229 | 101,185 | 2026-09-30 18:48 |
| NASA Moon Base: The First Six Mo… | N… | 8,998 | 520,048 | 2026-09-08 18:33 |
| What It Tak… | N… | 8,233 | 324,611 | 2026-09-04 18:01 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
