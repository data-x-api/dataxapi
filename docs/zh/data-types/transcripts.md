# 视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕

给一条视频的链接或编号，拿它说的话：DataXAPI 有 13 个这样的接口，覆盖 13 个平台，一次 $0.002 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来拆解爆款文案、把视频存进知识库、批量做笔记。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| B站 | [B站视频转文字（文案提取、逐字稿）](../apis/bilibili/videos/transcript/get.md) | `bilibili.videos.transcript.get` | $0.004 / 次，另加 $0.0038 / 分钟 |
| 抖音 | [抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md) | `douyin.videos.transcript.get` | $0.002 / 次，另加 $0.0038 / 分钟 |
| 快手 | [快手视频转文字（文案提取、逐字稿）](../apis/kuaishou/videos/transcript/get.md) | `kuaishou.videos.transcript.get` | $0.002 / 次，另加 $0.0038 / 分钟 |
| Meta 广告库 | [Meta 广告视频字幕](../apis/meta/ads/transcript/get.md) | `meta.ads.transcript.get` | $0.002 / 次 |
| Instagram | [Instagram 视频字幕](../apis/instagram/posts/transcript/get.md) | `instagram.posts.transcript.get` | $0.002 / 次 |
| TikTok | [TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) | `tiktok.videos.transcript.get` | $0.002 / 次 |
| 微博 | [微博视频转文字（文案提取、逐字稿）](../apis/weibo/posts/transcript/get.md) | `weibo.posts.transcript.get` | $0.002 / 次，另加 $0.0038 / 分钟 |
| YouTube | [YouTube 视频字幕](../apis/youtube/videos/transcript/get.md) | `youtube.videos.transcript.get` | $0.002 / 次 |
| LinkedIn | [LinkedIn 视频字幕](../apis/linkedin/posts/transcript/get.md) | `linkedin.posts.transcript.get` | $0.002 / 次 |
| Reddit | [Reddit 视频字幕](../apis/reddit/posts/transcript/get.md) | `reddit.posts.transcript.get` | $0.002 / 次 |
| X（推特） | [X 视频字幕](../apis/x/posts/transcript/get.md) | `x.posts.transcript.get` | $0.002 / 次 |
| 小红书 | [小红书视频转文字（文案提取、逐字稿）](../apis/xiaohongshu/videos/transcript/get.md) | `xiaohongshu.videos.transcript.get` | $0.02 / 次，另加 $0.0038 / 分钟 |
| 微信视频号 | [视频号视频转文字（逐字稿）](../apis/wechat_channels/videos/transcript/get.md) | `wechat_channels.videos.transcript.get` | $0.02 / 次，另加 $0.0038 / 分钟 |

## 每个接口给什么

- **B站视频转文字（文案提取、逐字稿）**：给一个 B 站视频的链接或 BV 号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题、UP 主和时长。
- **抖音视频转文字（文案提取、逐字稿）**：给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题、作者和时长。
- **快手视频转文字（文案提取、逐字稿）**：给一条快手视频的链接、分享文案或作品编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同文案、作者和时长。
- **Meta 广告视频字幕**：按广告库编号或链接取 Meta 广告库里一条视频广告说的话，全文。
- **Instagram 视频字幕**：按帖子短码或链接取 Instagram Reel 或视频帖里说的话，全文。
- **TikTok 视频字幕**：按视频编号或链接取 TikTok 视频里说的话：全文和带时间的分段，可用 lang 指定字幕语言。
- **微博视频转文字（文案提取、逐字稿）**：给一条带视频的微博的链接、分享文字或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同正文、作者和时长。
- **YouTube 视频字幕**：按视频编号或链接取 YouTube 视频的字幕全文和带时间的分段，可用 lang 指定字幕语言。
- **LinkedIn 视频字幕**：按帖子编号或链接取 LinkedIn 帖子里的视频说的话，全文。
- **Reddit 视频字幕**：按帖子编号或链接取 Reddit 帖子里的视频说的话：平台为它自己托管的视频生成的字幕，全文和带时间的分段。
- **X 视频字幕**：按帖子编号或链接取 X 帖子里的视频说的话，全文。
- **小红书视频转文字（文案提取、逐字稿）**：给一篇小红书视频笔记的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题、作者和时长。
- **视频号视频转文字（逐字稿）**：给一条视频号作品的分享链接、编号或搜索结果的 export/ 编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同文案、作者和时长。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频转文字（文案提取、逐字稿），$0.002 / 次，另加 $0.0038 / 分钟
npx dataxapi call douyin.videos.transcript.get 'id=7694940173372575014'

# 小红书视频转文字（文案提取、逐字稿），$0.02 / 次，另加 $0.0038 / 分钟
npx dataxapi call xiaohongshu.videos.transcript.get 'id=6ac7701f000000001800508c'

# B站视频转文字（文案提取、逐字稿），$0.004 / 次，另加 $0.0038 / 分钟
npx dataxapi call bilibili.videos.transcript.get 'id=BV1ECeJ65EZS'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
