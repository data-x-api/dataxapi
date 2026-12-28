# Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels

Give a video's link or ID and get what is said in it: DataXAPI has 13 such endpoints on 13 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to break down scripts that worked, put videos into a knowledge base, and take notes in bulk.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Bilibili | [Bilibili video transcript (video to text)](../apis/bilibili/videos/transcript/get.md) | `bilibili.videos.transcript.get` | $0.004 a call, plus $0.0038 a minute |
| Douyin | [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md) | `douyin.videos.transcript.get` | $0.002 a call, plus $0.0038 a minute |
| Kuaishou | [Kuaishou video transcript (video to text)](../apis/kuaishou/videos/transcript/get.md) | `kuaishou.videos.transcript.get` | $0.002 a call, plus $0.0038 a minute |
| Meta Ad Library | [Meta ad video transcript](../apis/meta/ads/transcript/get.md) | `meta.ads.transcript.get` | $0.002 a call |
| Instagram | [Instagram video transcript](../apis/instagram/posts/transcript/get.md) | `instagram.posts.transcript.get` | $0.002 a call |
| TikTok | [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) | `tiktok.videos.transcript.get` | $0.002 a call |
| Weibo | [Weibo video transcript (video to text)](../apis/weibo/posts/transcript/get.md) | `weibo.posts.transcript.get` | $0.002 a call, plus $0.0038 a minute |
| YouTube | [YouTube video transcript](../apis/youtube/videos/transcript/get.md) | `youtube.videos.transcript.get` | $0.002 a call |
| LinkedIn | [LinkedIn video transcript](../apis/linkedin/posts/transcript/get.md) | `linkedin.posts.transcript.get` | $0.002 a call |
| Reddit | [Reddit video transcript](../apis/reddit/posts/transcript/get.md) | `reddit.posts.transcript.get` | $0.002 a call |
| X (Twitter) | [X video transcript](../apis/x/posts/transcript/get.md) | `x.posts.transcript.get` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu video transcript (video to text)](../apis/xiaohongshu/videos/transcript/get.md) | `xiaohongshu.videos.transcript.get` | $0.02 a call, plus $0.0038 a minute |
| WeChat Channels | [WeChat Channels video transcript](../apis/wechat_channels/videos/transcript/get.md) | `wechat_channels.videos.transcript.get` | $0.02 a call, plus $0.0038 a minute |

## What each one returns

- **Bilibili video transcript (video to text)**: Give a Bilibili video's link or BV number and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, uploader and length.
- **Douyin video transcript (video to text)**: Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, author and length.
- **Kuaishou video transcript (video to text)**: Give a Kuaishou video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the caption, author and length.
- **Meta ad video transcript**: Get what is said in the video of a Meta Ad Library ad by its library ID or link, as one text.
- **Instagram video transcript**: Get what is said in an Instagram reel or video post by shortcode or link, as one text.
- **TikTok video transcript**: Get what is said in a TikTok video by ID or link: the whole text and timed segments.
- **Weibo video transcript (video to text)**: Give a Weibo video post's link, share text or ID and get what is said in its video: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the post's text, author and length.
- **YouTube video transcript**: Get the transcript of a YouTube video by ID or link: the whole text and timed segments.
- **LinkedIn video transcript**: Get what is said in the video of a LinkedIn post by its activity ID or link, as one text.
- **Reddit video transcript**: Get what is said in the video of a Reddit post by ID or link: the captions Reddit makes for a video it hosts, as the whole text and timed segments.
- **X video transcript**: Get what is said in the video of an X post by ID or link, as one text.
- **Xiaohongshu video transcript (video to text)**: Give a Xiaohongshu video note's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, author and length.
- **WeChat Channels video transcript**: Give a WeChat Channels video's share link, ID or a search result's export/ ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the caption, author and length.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# YouTube video transcript, $0.002 a call
npx dataxapi call youtube.videos.transcript.get 'id=dQw4w9WgXcQ'

# TikTok video transcript, $0.002 a call
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# X video transcript, $0.002 a call
npx dataxapi call x.posts.transcript.get 'id=2109760407824961716'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
